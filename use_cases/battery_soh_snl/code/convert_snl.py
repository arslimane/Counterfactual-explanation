"""
Convert BatteryLife-processed SNL cells (Zenodo 10.5281/zenodo.18646655,
CC BY 4.0; original data Preger et al., J. Electrochem. Soc. 167 (2020)
120532) to plain .npz files.

The .pkl files contain only builtin containers (verified with pickletools:
no GLOBAL opcodes), so they are read with an Unpickler that refuses every
class lookup; nothing in the file can execute code.

Per cell we keep, for each cycle: current [A], voltage [V], temperature [C],
time [s], and the cycle's discharge capacity [Ah].
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

SRC = Path("D:/SOCEG_revision/data/raw/snl_batterylife/SNL")
DST = Path("D:/SOCEG_revision/data/snl_npz")


class _NoGlobals(pickle.Unpickler):
    def find_class(self, module, name):  # pragma: no cover - defensive
        raise pickle.UnpicklingError(f"blocked global {module}.{name}")


def _load(path: Path) -> dict:
    with open(path, "rb") as f:
        return _NoGlobals(f).load()


def main(pattern: str = "SNL_18650_NMC_*.pkl") -> None:
    DST.mkdir(parents=True, exist_ok=True)
    index = {}
    for p in sorted(SRC.glob(pattern)):
        d = _load(p)
        cyc = d["cycle_data"]
        arrays = {}
        qd = []
        for k, c in enumerate(cyc):
            I = np.asarray(c["current_in_A"], dtype=np.float32)
            V = np.asarray(c["voltage_in_V"], dtype=np.float32)
            T = np.asarray(c["temperature_in_C"], dtype=np.float32)
            t = np.asarray(c["time_in_s"], dtype=np.float64)
            dq = np.asarray(c["discharge_capacity_in_Ah"], dtype=np.float64)
            arrays[f"c{k}_IVT"] = np.stack([I, V, T], axis=1)
            arrays[f"c{k}_t"] = t
            qd.append(float(np.nanmax(dq)) if dq.size else np.nan)
        meta = {k: d.get(k) for k in (
            "cell_id", "cathode_material", "anode_material", "nominal_capacity_in_Ah",
            "max_voltage_limit_in_V", "min_voltage_limit_in_V",
            "max_current_limit_in_A", "min_current_limit_in_A",
            "depth_of_charge", "depth_of_discharge", "reference", "description")}
        np.savez_compressed(DST / f"{p.stem}.npz", qd=np.asarray(qd), n=len(cyc), **arrays)
        index[p.stem] = {**meta, "n_cycles": len(cyc),
                         "qd_first": qd[0] if qd else None,
                         "qd_last": qd[-1] if qd else None}
        print(p.stem, len(cyc), "cycles", f"Qd {qd[0]:.3f}->{qd[-1]:.3f} Ah")
    (DST / "index.json").write_text(json.dumps(index, indent=2, default=str))


if __name__ == "__main__":
    main(*sys.argv[1:])
