"""Measure frequency, duty cycle and jitter from digital edge timestamps."""
import argparse
import json
import math
from pathlib import Path


def positive(*values):
    if any(x <= 0 for x in values):
        raise ValueError("positive values required")


def analyze(rising_us, falling_us):
    if len(rising_us) != len(falling_us)+1 or not falling_us:
        raise ValueError("supply complete cycles")
    periods, highs = [], []
    for a, b, c in zip(rising_us, falling_us, rising_us[1:]):
        if not a < b < c:
            raise ValueError("invalid edge ordering")
        periods.append(c-a)
        highs.append(b-a)
    return dict(hz=1e6*len(periods)/sum(periods),
                duty_pct=100*sum(highs)/sum(periods),
                jitter_pp_us=max(periods)-min(periods))


EXAMPLE = {"rising_us":[0,100,202,300],"falling_us":[50,151,251]}


def self_test():
    result = analyze(**EXAMPLE)
    if result["jitter_pp_us"] != 4:
        raise AssertionError(result)
    try:
        analyze(**{**EXAMPLE, **{"falling_us":[]}})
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
