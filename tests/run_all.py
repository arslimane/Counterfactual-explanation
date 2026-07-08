"""
Run all use-case tests in sequence.

Usage
-----
    python tests/run_all.py                    # all tests
    python tests/run_all.py adult drilling     # specific tests
    python tests/run_all.py --list             # list available tests
    python tests/run_all.py --method genetic   # pass method to all tests

Each test saves results (plots + .npz) to use_cases/<name>/results/<method>/.
"""

import sys
import subprocess
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

TESTS = {
    "adult": (
        ROOT / "use_cases" / "adult" / "code" / "test.py",
        "Adult Income (tabular, binary classification)",
    ),
    "drilling": (
        ROOT / "use_cases" / "drilling" / "code" / "test.py",
        "XAI Drilling (tabular, binary classification)",
    ),
    "power": (
        ROOT / "use_cases" / "power_consumption" / "code" / "test.py",
        "Power Consumption (time series, regression)",
    ),
    "battery_soc": (
        ROOT / "use_cases" / "battery_soc" / "code" / "test.py",
        "Battery SOC (time series, regression)",
    ),
    "battery_soh": (
        ROOT / "use_cases" / "battery_soh" / "code" / "test.py",
        "Battery SOH fixed window (time series, regression)",
    ),
    "xquality": (
        ROOT / "use_cases" / "xquality" / "code" / "test.py",
        "Xquality CNC anomaly (LSTM-VAE autoencoder)",
    ),
}


def run_test(name: str, script: Path, description: str, extra_args: list) -> bool:
    print(f"\n{'='*65}")
    print(f"  Running: {description}")
    print(f"{'='*65}")
    cmd = [sys.executable, str(script)] + extra_args
    result = subprocess.run(cmd, text=True)
    passed = result.returncode == 0
    status = "[OK]" if passed else "[FAIL]"
    print(f"\n  {status}  {name}")
    return passed


def main():
    args = sys.argv[1:]

    if "--list" in args:
        print("Available tests:")
        for key, (_, desc) in TESTS.items():
            print(f"  {key:14s} -- {desc}")
        return

    # Extract --method flag if present
    extra_args = []
    method_idx = None
    for i, a in enumerate(args):
        if a == "--method" and i + 1 < len(args):
            extra_args = ["--method", args[i + 1]]
            method_idx = i
            break
    # Remove --method and its value from the test-name args
    test_args = [a for a in args if a != "--method" and
                 (method_idx is None or a != args[method_idx + 1] or a in TESTS)]

    if test_args and test_args[0] not in TESTS:
        test_args = []  # fallback: run all

    if test_args:
        selected = {k: v for k, v in TESTS.items() if k in test_args}
        unknown = [a for a in test_args if a not in TESTS and not a.startswith("--")]
        if unknown:
            print(f"Unknown tests: {unknown}.  Use --list to see available tests.")
    else:
        selected = TESTS

    results = {}
    for name, (script, description) in selected.items():
        results[name] = run_test(name, script, description, extra_args)

    print(f"\n{'='*65}")
    print("  SUMMARY")
    print(f"{'='*65}")
    for name, passed in results.items():
        status = "[OK]  PASS" if passed else "[FAIL] FAIL"
        print(f"  {status}  {name:14s} -- {TESTS[name][1]}")

    n_passed = sum(results.values())
    print(f"\n  {n_passed}/{len(results)} tests passed.")


if __name__ == "__main__":
    main()
