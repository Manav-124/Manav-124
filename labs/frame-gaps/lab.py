"""Detect drops, duplicates and reordering in wrapping sequence counters."""
import argparse
import json
import math
from pathlib import Path


def positive(*values):
    if any(x <= 0 for x in values):
        raise ValueError("positive values required")


def analyze(modulus, sequence):
    if type(modulus) != int or modulus < 3 or not sequence:
        raise ValueError("bad counter or empty trace")
    head = sequence[0]
    gaps = duplicates = late = 0
    for i, n in enumerate(sequence):
        if type(n) != int or not 0 <= n < modulus:
            raise ValueError("invalid counter")
        if not i:
            continue
        step = (n-head) % modulus
        if step == 0:
            duplicates += 1
        elif step * 2 >= modulus:
            late += 1
        else:
            gaps += step - 1
            head = n
    return dict(gap_slots=gaps, duplicates=duplicates, late_or_ambiguous=late)


EXAMPLE = {"modulus":256,"sequence":[254,255,0,3,3,2,4]}


def self_test():
    result = analyze(**EXAMPLE)
    if result["gap_slots"] != 2:
        raise AssertionError(result)
    try:
        analyze(**{**EXAMPLE, **{"modulus":0}})
    except ValueError:
        print("PASS: reference case and invalid input")
        return
    raise AssertionError("invalid input accepted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", nargs="?", type=Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        self_test()
    else:
        try:
            data = json.loads(args.capture.read_text()) if args.capture else EXAMPLE
            print(json.dumps(analyze(**data), indent=2, allow_nan=False))
        except (ValueError, TypeError, OSError, ArithmeticError, IndexError, KeyError) as error:
            parser.error(str(error))
