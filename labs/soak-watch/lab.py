"""Detect sustained temperature excursions with hysteresis in logged data."""
import argparse
import json
import math
from pathlib import Path


def positive(*values):
    if any(x <= 0 for x in values):
        raise ValueError("positive values required")


def times(rows):
    if not rows or any(b[0] <= a[0] for a, b in zip(rows, rows[1:])):
        raise ValueError("expected strictly increasing timestamps")


def analyze(trip_c, reset_c, delay_s, samples):
    times(samples)
    positive(delay_s)
    if reset_c >= trip_c:
        raise ValueError("reset must be below trip")
    active, start, events = False, None, []
    for t, temp in samples:
        if active:
            if temp <= reset_c:
                events.append([t, "clear"])
                active = False
                start = None
        elif temp < trip_c:
            start = None
        else:
            if start is None:
                start = t
            if t-start >= delay_s:
                active = True
                events.append([t, "trip"])
    return dict(events=events, active=active)


EXAMPLE = {"trip_c":80,"reset_c":75,"delay_s":5,"samples":[[0,70],[2,80],[7,83],[9,78],[12,74]]}


def self_test():
    result = analyze(**EXAMPLE)
    if result["events"] != [[7,"trip"],[12,"clear"]]:
        raise AssertionError(result)
    try:
        analyze(**{**EXAMPLE, **{"reset_c":90}})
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
