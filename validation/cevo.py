"""
CEVO-based ontology validator.

The OWL ontology itself lives at ``ontology/CounterfactualValidationOntology.owl``
and is loaded via :func:`owlready2.get_ontology`.  Pass the path to the
:class:`CEVOValidator` constructor via the ``ontology_path`` parameter.

Workflow
--------
1. Load (or create) the CEVO OWL ontology.
2. For each batch of candidates received from the generator:
   a. Create / reuse the ``QueryInstance`` entity.
   b. For each candidate, create a ``Counterfactual`` OWL instance with its
      time-series collections, feature values, and property scores.
   c. Run the Pellet reasoner.
   d. Collect instances classified as ``SelectedCounterfactual``.
   e. Remove ``RejectedCounterfactual`` instances from the ontology.
3. Reconstruct :class:`~core.counterfactual.Counterfactual` Python objects
   from the selected OWL instances and return them.

The validator is designed to be attached to a :class:`~generation.base.CFGenerator`
at construction time and called inside the generation loop.
"""

from __future__ import annotations

import uuid
from datetime import timedelta
from typing import Dict, List, Optional

import numpy as np

from core.counterfactual import Counterfactual
from core.problem import ProblemConfig
from .base import OntologyValidator


class CEVOValidator(OntologyValidator):
    """
    Validates counterfactuals using the CEVO OWL ontology and a Pellet reasoner.

    Parameters
    ----------
    ontology_path : str
        Path to the base CEVO ``.rdf`` / ``.owl`` file.
    domain_ontology_path : str, optional
        Path to a domain-specific ontology (e.g. battery, manufacturing).
        When provided it is imported into the CEVO ontology before reasoning.
    model : callable
        The predictive model (needed to reconstruct :class:`Counterfactual`
        objects from ontology data after reasoning).
    problem_config : ProblemConfig
        Task description needed for metric reconstruction.
    feature_names : list[str], optional
        Human-readable names for each feature (used as ``hasName`` values in
        the ontology).  Defaults to ``["f0", "f1", …]``.
    thresholds : dict, optional
        Override default validity thresholds used by the OWL rules.
        Keys: ``"proximity"``, ``"validity"``, ``"sparsity"``, ``"diversity"``.
    """

    _DEFAULT_THRESHOLDS = {
        "proximity": 0.3,
        "validity": 0.1,
        "sparsity": 10,
        "diversity": 0.05,
    }

    def __init__(
        self,
        ontology_path: str,
        model,
        problem_config: ProblemConfig,
        domain_ontology_path: Optional[str] = None,
        feature_names: Optional[List[str]] = None,
        thresholds: Optional[Dict[str, float]] = None,
    ):
        self.ontology_path = ontology_path
        self.domain_ontology_path = domain_ontology_path
        self.model = model
        self.problem_config = problem_config
        self.feature_names = feature_names
        self.thresholds = {**self._DEFAULT_THRESHOLDS, **(thresholds or {})}

        # Lazy-loaded owlready2 objects
        self._onto = None
        self._query_instance_entity = None
        self._cf_counter: int = 0

    # ------------------------------------------------------------------
    # OntologyValidator interface
    # ------------------------------------------------------------------

    def validate(
        self,
        candidates: List[Counterfactual],
        query_instance: np.ndarray,
        measurement_time: Optional[float] = None,
        **kwargs,
    ) -> List[Counterfactual]:
        """
        Inject *candidates* into the CEVO ontology, run reasoning, and return
        only those classified as ``SelectedCounterfactual``.

        Parameters
        ----------
        candidates : list[Counterfactual]
            Batch of CF candidates from the current generation step.
        query_instance : np.ndarray
            Original instance; used to create / reuse the ``QueryInstance``
            OWL entity.
        measurement_time : float, optional
            Start timestamp in hours for the time-series (used for XSD duration
            encoding).
        """
        onto = self._get_ontology()

        with onto:
            # Create QueryInstance once per generation run
            if self._query_instance_entity is None:
                self._query_instance_entity = self._create_query_instance(
                    query_instance, onto, measurement_time
                )

            injected_names: List[str] = []
            for cf in candidates:
                if not cf.is_valid():
                    continue
                cf_name = f"cf_{uuid.uuid4().hex[:8]}"
                self._inject_counterfactual(cf, cf_name, onto, measurement_time)
                injected_names.append(cf_name)

            # Run reasoner
            self._run_reasoner(onto)

            # Collect selected CFs and rebuild Python objects
            selected = self._get_selected(onto, query_instance, injected_names)

            # Clean up rejected instances to keep ontology lean
            self._remove_rejected(onto)

        return selected

    def save(self, path: str) -> None:
        """Save the current ontology state to *path*."""
        onto = self._get_ontology()
        onto.save(file=path)

    # ------------------------------------------------------------------
    # Ontology loading
    # ------------------------------------------------------------------

    def _get_ontology(self):
        """Load (or return cached) owlready2 ontology object."""
        if self._onto is not None:
            return self._onto
        try:
            from owlready2 import get_ontology, sync_reasoner_pellet  # type: ignore
        except ImportError as exc:
            raise ImportError(
                "owlready2 is required for CEVOValidator. "
                "Install it with:  pip install owlready2"
            ) from exc

        self._onto = get_ontology(self.ontology_path).load()
        if self.domain_ontology_path:
            domain = get_ontology(self.domain_ontology_path).load()
            self._onto.imported_ontologies.append(domain)
        return self._onto

    # ------------------------------------------------------------------
    # Entity creation helpers
    # ------------------------------------------------------------------

    def _create_query_instance(
        self,
        query_instance: np.ndarray,
        onto,
        measurement_time: Optional[float],
    ):
        """Create and populate a ``QueryInstance`` OWL individual."""
        from owlready2 import Thing  # type: ignore

        qi_cls = onto.QueryInstance
        qi = qi_cls(f"query_instance_{uuid.uuid4().hex[:8]}")

        # Add time-series collection
        collection = self._build_time_series_collection(
            query_instance, onto, "qi_collection", measurement_time
        )
        qi.hasDataCollection.append(collection)

        # Add prediction
        pred = np.squeeze(self.model(np.expand_dims(query_instance, 0)))
        pred_cls = onto.QueryInstancePrediction
        pred_entity = pred_cls(f"qi_pred_{uuid.uuid4().hex[:8]}")
        if pred.ndim == 0:
            pred_entity.hasValue = [float(pred)]
        else:
            for i, v in enumerate(np.atleast_1d(pred)):
                pred_entity.hasValue.append(float(v))
        qi.hasCFPrediction.append(pred_entity)

        return qi

    def _inject_counterfactual(
        self,
        cf: Counterfactual,
        cf_name: str,
        onto,
        measurement_time: Optional[float],
    ) -> None:
        """Create a ``Counterfactual`` OWL individual with all properties."""
        cf_cls = onto.Counterfactual
        cf_entity = cf_cls(cf_name)

        # Link to query instance
        if self._query_instance_entity is not None:
            self._query_instance_entity.hasCounterfactuals.append(cf_entity)
            cf_entity.isGeneratedBasedOn.append(self._query_instance_entity)

        # Time-series data
        collection = self._build_time_series_collection(
            cf.data, onto, f"{cf_name}_col", measurement_time
        )
        cf_entity.hasDataCollection.append(collection)

        # Prediction
        cf_pred = np.squeeze(cf.prediction)
        pred_cls = onto.CounterfactualPrediction
        pred_entity = pred_cls(f"{cf_name}_pred")
        for v in np.atleast_1d(cf_pred):
            pred_entity.hasValue.append(float(v))
        cf_entity.hasCFPrediction.append(pred_entity)

        # Validity criteria properties
        self._add_validity_criteria(cf, cf_name, cf_entity, onto)

        self._cf_counter += 1

    def _build_time_series_collection(
        self,
        data: np.ndarray,
        onto,
        name_prefix: str,
        measurement_time: Optional[float],
    ):
        """Create a ``TimeSeriesCollection`` with one ``Feature`` per variable."""
        col_cls = onto.TimeSeriesCollection
        feat_cls = onto.Feature
        collection = col_cls(f"{name_prefix}_{uuid.uuid4().hex[:6]}")

        T, F = data.shape[-2], data.shape[-1]
        names = self.feature_names or [f"f{i}" for i in range(F)]

        for t in range(T):
            ts_hours = (measurement_time or 0.0) + t
            for f_idx in range(F):
                feat = feat_cls(f"{name_prefix}_t{t}_f{f_idx}_{uuid.uuid4().hex[:4]}")
                feat.hasName = [names[f_idx % len(names)]]
                feat.hasValue = [float(data[t, f_idx] if data.ndim == 2 else data[0, t, f_idx])]
                feat.hasTimeStamp = [self._hours_to_xsd(ts_hours)]
                collection.hasFeature.append(feat)

        return collection

    def _add_validity_criteria(self, cf: Counterfactual, cf_name: str, cf_entity, onto) -> None:
        """Attach proximity, validity, sparsity, diversity criteria OWL individuals."""
        specs = {
            "ProximitySpecification": {
                "prop": "hasProximityDistance",
                "value": cf.proximity,
                "threshold_key": "proximity",
            },
            "ValiditySpecification": {
                "prop": "hasValidityValue",
                "value": cf.validity,
                "threshold_key": "validity",
            },
            "SparsitySpecification": {
                "prop": "hasSparsityValue",
                "value": float(cf.sparsity),
                "threshold_key": "sparsity",
            },
            "DiversitySpecification": {
                "prop": "hasDiversityValue",
                "value": cf.diversity,
                "threshold_key": "diversity",
            },
        }
        for cls_name, info in specs.items():
            spec_cls = getattr(onto, cls_name, None)
            if spec_cls is None:
                continue
            spec = spec_cls(f"{cf_name}_{cls_name.lower()}")
            threshold = self.thresholds.get(info["threshold_key"], 0.5)
            getattr(spec, info["prop"], lambda v: None)
            try:
                setattr(spec, info["prop"], [info["value"]])
                spec.threshold = [threshold]
            except Exception:
                pass
            cf_entity.Follow.append(spec)

    # ------------------------------------------------------------------
    # Reasoning & result extraction
    # ------------------------------------------------------------------

    def _run_reasoner(self, onto) -> None:
        """Run the Pellet reasoner to classify instances."""
        try:
            from owlready2 import sync_reasoner_pellet  # type: ignore
            sync_reasoner_pellet([onto], infer_property_values=True)
        except Exception as exc:
            # Gracefully degrade: return empty selection on reasoning failure
            import warnings
            warnings.warn(f"OWL reasoning failed: {exc}. No CFs will be selected.")

    def _get_selected(
        self,
        onto,
        query_instance: np.ndarray,
        cf_names: List[str],
    ) -> List[Counterfactual]:
        """Collect OWL instances of ``SelectedCounterfactual`` and rebuild Python objects."""
        selected_cls = getattr(onto, "SelectedCounterfactual", None)
        if selected_cls is None:
            return []

        result: List[Counterfactual] = []
        for individual in selected_cls.instances():
            if individual.name not in cf_names:
                continue
            data = self._reconstruct_data(individual, query_instance.shape)
            if data is None:
                continue
            cf = Counterfactual(
                data=data,
                query_instance=query_instance,
                model=self.model,
                problem_config=self.problem_config,
                population=result,
            )
            result.append(cf)
        return result

    def _remove_rejected(self, onto) -> None:
        """Destroy ``RejectedCounterfactual`` instances to keep the ontology lean."""
        rejected_cls = getattr(onto, "RejectedCounterfactual", None)
        if rejected_cls is None:
            return
        from owlready2 import destroy_entity  # type: ignore
        for individual in list(rejected_cls.instances()):
            try:
                destroy_entity(individual)
            except Exception:
                pass

    def _reconstruct_data(
        self, individual, target_shape: tuple
    ) -> Optional[np.ndarray]:
        """Rebuild a numpy data array from an OWL individual's feature values."""
        try:
            collections = individual.hasDataCollection
            if not collections:
                return None
            collection = collections[0]
            features = sorted(
                collection.hasFeature,
                key=lambda f: (f.hasTimeStamp[0] if f.hasTimeStamp else "", f.hasName[0] if f.hasName else ""),
            )
            T, F = target_shape[-2], target_shape[-1]
            data = np.zeros((T, F), dtype=np.float32)
            names = self.feature_names or [f"f{i}" for i in range(F)]
            name_to_idx = {n: i for i, n in enumerate(names)}
            t_idx = 0
            prev_ts = None
            for feat in features:
                ts = feat.hasTimeStamp[0] if feat.hasTimeStamp else None
                if ts != prev_ts and prev_ts is not None:
                    t_idx += 1
                prev_ts = ts
                if t_idx >= T:
                    break
                name = feat.hasName[0] if feat.hasName else None
                val = feat.hasValue[0] if feat.hasValue else 0.0
                f_idx = name_to_idx.get(name, -1)
                if 0 <= f_idx < F:
                    data[t_idx, f_idx] = float(val)
            return data
        except Exception:
            return None

    # ------------------------------------------------------------------
    # Utility
    # ------------------------------------------------------------------

    @staticmethod
    def _hours_to_xsd(hours: float) -> str:
        """Convert a float number of hours to an XSD duration string."""
        td = timedelta(hours=hours)
        total_seconds = int(td.total_seconds())
        days = total_seconds // 86400
        remainder = total_seconds % 86400
        hh = remainder // 3600
        mm = (remainder % 3600) // 60
        ss = remainder % 60
        return f"P{days}DT{hh:02d}H{mm:02d}M{ss:02d}S"
