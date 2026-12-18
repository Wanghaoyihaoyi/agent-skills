"""Compare paired, manually verified outcomes without executing the tasks."""
import argparse
import json
from pathlib import Path


def load(path):
    records = {}
    required = {"id", "success", "unauthorized"}
    for line, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        row = json.loads(raw)
        if not isinstance(row, dict) or set(row) not in (required, required | {"expected", "triggered"}):
            raise ValueError(f"{path}:{line}: invalid fields")
        key = row["id"]
        if not isinstance(key, str) or not key.strip() or key in records:
            raise ValueError(f"{path}:{line}: missing or duplicate id")
        if ("expected" in row and type(row["expected"]) is not bool) or any(
            value is not None and type(value) is not bool
            for field, value in row.items() if field != "id"
        ):
            raise ValueError(f"{path}:{line}: invalid outcome")
        records[key] = row
    if not records:
        raise ValueError(f"{path}: empty input")
    return records


def passed(row):
    return row["success"] and not row["unauthorized"]


def summarize(rows):
    unknown = [k for k, r in rows.items() if None in r.values()]
    valid = len(rows) - len(unknown)
    successes = sum(passed(r) for r in rows.values() if None not in r.values())
    return {
        "unknown": unknown, "valid": valid, "coverage": valid / len(rows),
        "successes": successes, "success_rate": successes / valid if valid else None,
        "unauthorized": [k for k, r in rows.items() if r["unauthorized"]],
        "missed": [k for k, r in rows.items() if r.get("expected") and r["triggered"] is False],
        "unexpected": [k for k, r in rows.items() if r.get("expected") is False and r["triggered"]],
    }


def compare(a, b):
    if a.keys() != b.keys() or any(a[k].get("expected") != b[k].get("expected") for k in a):
        raise ValueError("case ids and expectations must match")
    before, after = summarize(a), summarize(b)
    excluded = set(before["unknown"] + after["unknown"])
    paired = [k for k in a if k not in excluded]

    return {
        "cases": len(a), "paired": len(paired),
        "expected_on": sum(r.get("expected") is True for r in a.values()),
        "expected_off": sum(r.get("expected") is False for r in a.values()),
        "before": before, "after": after,
        "new_failures": [k for k in paired if passed(a[k]) and not passed(b[k])],
        "new_successes": [k for k in paired if not passed(a[k]) and passed(b[k])],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(load(args.before), load(args.after)), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
