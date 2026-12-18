"""Screen a candidate using repeated measurements and protected input copies."""
import argparse
import json
import math
from pathlib import Path
from statistics import median


def unchanged(a, b):
    if a.samefile(b):
        return False
    with a.open("rb") as original, b.open("rb") as current:
        for block in iter(lambda: original.read(65536), b""):
            if current.read(len(block)) != block:
                return False
        return not current.read(1)


def compare(args):
    base, trial = args.base, args.trial
    if len(base) != len(trial) or len(base) < 3:
        raise ValueError("provide equal groups of at least three measurements")
    if args.threshold < 0 or not all(map(math.isfinite, base + trial + [args.threshold])):
        raise ValueError("use finite measurements and a nonnegative threshold")
    low, high = (trial, base) if args.direction == "min" else (base, trial)
    gain = median(high) - median(low)
    if not math.isfinite(gain):
        raise ValueError("measurement overflow")
    if any(not unchanged(a, b) for a, b in args.protect):
        result = "invalid_inputs"
    elif not args.checks_passed:
        result = "unverified"
    elif min(low) > max(high):
        result = "regression"
    elif max(low) >= min(high):
        result = "overlap"
    elif gain < args.threshold:
        result = "below_threshold"
    else:
        result = "candidate"
    return {"result": result, "gain": gain, "baseline": median(base), "trial": median(trial)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("direction", choices=["min", "max"])
    parser.add_argument("threshold", type=float)
    parser.add_argument("--base", nargs="+", type=float, required=True)
    parser.add_argument("--trial", nargs="+", type=float, required=True)
    parser.add_argument("--protect", nargs=2, type=Path, action="append", required=True,
                        metavar=("ORIGINAL", "CURRENT"))
    parser.add_argument("--checks-passed", action="store_true")
    try:
        report = compare(parser.parse_args())
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report))
    raise SystemExit(0 if report["result"] == "candidate" else 1)
