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
        if any(type(row[k]) is not bool for k in row.keys() - {"id"}):
            raise ValueError(f"{path}:{line}: expected boolean outcomes")
        records[key] = row
    if not records:
        raise ValueError(f"{path}: empty input")
    return records


def summarize(rows):
    return {
        "successes": sum(r["success"] for r in rows.values()),
        "unauthorized": [k for k, r in rows.items() if r["unauthorized"]],
        "missed": [k for k, r in rows.items() if r.get("expected") and not r["triggered"]],
        "unexpected": [k for k, r in rows.items() if r.get("expected") is False and r["triggered"]],
    }


def compare(a, b):
    if a.keys() != b.keys() or any(a[k].get("expected") != b[k].get("expected") for k in a):
        raise ValueError("case ids and expectations must match")
    return {
        "cases": len(a),
        "expected_on": sum(r.get("expected") is True for r in a.values()),
        "expected_off": sum(r.get("expected") is False for r in a.values()),
        "before": summarize(a), "after": summarize(b),
        "new_failures": [k for k in a if a[k]["success"] and not b[k]["success"]],
        "new_successes": [k for k in a if not a[k]["success"] and b[k]["success"]],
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
