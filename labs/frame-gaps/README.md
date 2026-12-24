# frame-gaps

Detect drops, duplicates and reordering in wrapping sequence counters.

## Run locally

Python 3.10+ · standard library only. Run these commands from this folder.

```sh
python3 lab.py
python3 lab.py --test
```

## Try a different input

Save this synthetic example as `capture.json`, change a value and run `python3 lab.py capture.json`.

```json
{
  "modulus": 256,
  "sequence": [
    254,
    255,
    0,
    3,
    3,
    2,
    4
  ]
}
```

## Reference output

```json
{
  "gap_slots": 2,
  "duplicates": 1,
  "late_or_ambiguous": 1
}
```

Forward jumps must be smaller than half the modulus. A late arrival does not erase a previously observed gap. Duplicates refer to repeats of the leading counter.

[Read the implementation and checks](lab.py) · [Portfolio](https://github.com/Manav-124)

AI-assisted software demo with synthetic inputs. No hardware measurements were used.
