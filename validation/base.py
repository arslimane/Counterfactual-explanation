"""
Abstract base class for ontology-based counterfactual validators.

New domain validators only need to subclass ``OntologyValidator`` and
implement ``validate()`` and ``save()``.

The validator is called inside the generation loop (not after it) so that
ontology-selected CFs can be reused as seed parents for subsequent rounds.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List

import numpy as np

from core.counterfactual import Counterfactual


class OntologyValidator(ABC):
    """
    Interface for OWL-based counterfactual validation.

    Implementations must:
    1. Accept a batch of :class:`Counterfactual` candidates.
    2. Inject them into the ontology as instances.
    3. Run the OWL reasoner (Pellet / HermiT).
    4. Return only those classified as ``SelectedCounterfactual``.
    5. Clean up ``RejectedCounterfactual`` instances to keep the ontology lean.

    The returned list is used **both** as the accepted output *and* as parents
    for the next generation iteration inside the generator loop.
    """

    @abstractmethod
    def validate(
        self,
        candidates: List[Counterfactual],
        query_instance: np.ndarray,
        **kwargs,
    ) -> List[Counterfactual]:
        """
        Validate *candidates* against the ontology.

        Parameters
        ----------
        candidates : list[Counterfactual]
            A batch of candidate CFs from the current generation step.
        query_instance : np.ndarray
            The original instance being explained (used to create the
            ``QueryInstance`` entity in the ontology if it does not yet exist).
        **kwargs
            Implementation-specific arguments (e.g. measurement timestamps).

        Returns
        -------
        list[Counterfactual]
            Only the ontology-selected candidates.
        """
        ...

    @abstractmethod
    def save(self, path: str) -> None:
        """Serialise the current ontology state to *path*."""
        ...
