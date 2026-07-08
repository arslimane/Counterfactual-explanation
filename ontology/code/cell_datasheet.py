"""
Cell datasheet loader for the battery-XAI ontology.

Loads manufacturer datasheet limits from a YAML file and attaches them to
an `owlready2` ontology as a `BatteryCellSpecification` individual. The
ontology's SWRL Family-B rules consult these limits via
`referencesCellSpecification(?qi, ?spec)` to classify a CF as
`NotConformToDatasheet` when any aggregate violates a stated limit.

The dataclass carries a *core* block (fields consumed by SWRL) plus a set
of informational fields from the physical datasheet (pulse ratings,
mechanical dimensions, part number, etc.) that are stored on the object
but not attached to the ontology — they're there so downstream code can
report what cell a refinement run was configured against.
"""
from __future__ import annotations

from dataclasses import dataclass, field, fields
from pathlib import Path
from typing import List, Optional, Tuple

import yaml


# Fields that SWRL Family-B rules actually read from the spec individual.
# Each entry: dataclass-field-name -> ontology data-property name.
_PROP_MAP = {
    "charge_cutoff_v":            "hasChargeCutoffVoltage",
    "discharge_cutoff_v":         "hasDischargeCutoffVoltage",
    "nominal_v":                  "hasNominalVoltageValue",
    "nominal_capacity_ah":        "hasNominalCapacityValue",
    "max_operating_temp":         "hasMaxOperatingTemperature",
    "min_operating_temp":         "hasMinOperatingTemperature",
    "max_continuous_current":     "hasMaxContinuousCurrent",
    "max_peak_discharge_current": "hasMaxPeakDischargeCurrent",
    "max_charge_current":         "hasMaxChargeCurrent",
}


@dataclass
class CellDatasheet:
    """Manufacturer limits used by SWRL Family-B rules, plus informational
    datasheet fields kept alongside for reporting."""

    # --- Identity ------------------------------------------------------
    name: str

    # --- Core electrochemistry (consumed by SWRL) ---------------------
    charge_cutoff_v: float            # V — recommended upper charge limit
    discharge_cutoff_v: float         # V — minimum cell voltage
    nominal_v: float                  # V
    nominal_capacity_ah: float        # Ah
    max_operating_temp: float         # degC — widest discharge range upper
    min_operating_temp: float         # degC — widest discharge range lower
    max_continuous_current: float     # A — continuous discharge
    max_peak_discharge_current: float # A — pulse discharge (≤10s)
    max_charge_current: float         # A — continuous charge

    # --- Informational (YAML-only, not sent to the ontology) ----------
    energy_wh: Optional[float] = None
    impedance_mohm: Optional[float] = None
    min_pulse_voltage: Optional[float] = None          # V, HPPC low-end
    hppc_pulse_voltage: Optional[float] = None         # V, HPPC high-end
    float_voltage: Optional[float] = None              # V
    recommended_charge_voltage: Optional[float] = None # V
    recommended_charge_current: Optional[float] = None # A
    max_pulse_charge_current: Optional[float] = None   # A, pulse ≤10s
    terminate_charge_current_ma: Optional[float] = None# mA

    charge_temp_min: Optional[float] = None            # degC
    charge_temp_max: Optional[float] = None            # degC
    storage_temp_min: Optional[float] = None           # degC
    storage_temp_max: Optional[float] = None           # degC

    diameter_mm: Optional[float] = None
    length_mm: Optional[float] = None
    mass_g: Optional[float] = None

    part_number: Optional[str] = None
    certifications: List[str] = field(default_factory=list)

    # ------------------------------------------------------------------

    @classmethod
    def from_yaml(cls, path: Path) -> "CellDatasheet":
        with open(path, "r", encoding="utf-8") as fh:
            raw = yaml.safe_load(fh) or {}

        # Required keys — SWRL rules would misbehave if any were missing.
        required = [
            "charge_cutoff_v", "discharge_cutoff_v", "nominal_v",
            "nominal_capacity_ah",
            "max_operating_temp", "min_operating_temp",
            "max_continuous_current", "max_peak_discharge_current",
            "max_charge_current",
        ]
        missing = [k for k in required if k not in raw]
        if missing:
            raise ValueError(
                f"cell datasheet {path} is missing required keys: {missing}"
            )

        kwargs = {"name": str(raw.get("name", path.stem))}
        for k in required:
            kwargs[k] = float(raw[k])

        # Optional numeric fields — cast to float if present.
        for k in (
            "energy_wh", "impedance_mohm",
            "min_pulse_voltage", "hppc_pulse_voltage", "float_voltage",
            "recommended_charge_voltage", "recommended_charge_current",
            "max_pulse_charge_current", "terminate_charge_current_ma",
            "charge_temp_min", "charge_temp_max",
            "storage_temp_min", "storage_temp_max",
            "diameter_mm", "length_mm", "mass_g",
        ):
            if raw.get(k) is not None:
                kwargs[k] = float(raw[k])

        if raw.get("part_number") is not None:
            kwargs["part_number"] = str(raw["part_number"])
        if raw.get("certifications") is not None:
            kwargs["certifications"] = [str(c) for c in raw["certifications"]]

        return cls(**kwargs)

    # ------------------------------------------------------------------

    def attach_to_ontology(self, onto, ind_name: str) -> Tuple[object, str]:
        """Create a `BatteryCellSpecification` individual in *onto*.

        Only fields listed in `_PROP_MAP` are attached — these are the
        ones SWRL Family-B rules consult. Informational fields stay on
        the dataclass so callers can log them, but don't bloat the ABox.
        """
        spec_cls = onto.BatteryCellSpecification
        spec = spec_cls(ind_name)
        for field_name, prop_name in _PROP_MAP.items():
            setattr(spec, prop_name, [float(getattr(self, field_name))])
        return spec, spec.iri
