"""Enumerate clash-free university timetables and rank them by idle time."""
import argparse
import json
from pathlib import Path
from itertools import product


def analyze(courses):
    valid = []
    for choices in product(*(courses[c] for c in courses)):
        sections = dict(zip(courses, choices))
        events = sorted(e for c, s in sections.items() for e in courses[c][s])
        gaps = [b[1] - a[2] for a, b in zip(events, events[1:]) if a[0] == b[0]]
        if all(g >= 0 for g in gaps):
            valid.append(dict(sections=sections, idle=sum(gaps), meetings=events))
    return sorted(valid, key=lambda x: x["idle"])


EXAMPLE = {'courses': {'OOP': {'A': [['Mon', 540, 630]], 'B': [['Wed', 630, 720]]}, 'COAL': {'C': [['Mon', 600, 690]]}}}


def self_test():
    output = analyze(**EXAMPLE)
    if not (len(output) == 1 and output[0]["sections"]["OOP"] == "B"):
        raise AssertionError(output)
    print("Reference case passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, help="Input JSON file")
    parser.add_argument("--test", action="store_true", help="Check reference case")
    parser.add_argument("--example", action="store_true", help="Print example input")
    args = parser.parse_args()
    if args.test:
        return self_test()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8")) if args.file else EXAMPLE
        value = data if args.example else analyze(**data)
        print(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, TypeError, KeyError, IndexError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
