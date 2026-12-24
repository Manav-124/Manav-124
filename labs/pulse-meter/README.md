# pulse-meter

Measure frequency, duty cycle and jitter from digital edge timestamps.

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
  "rising_us": [
    0,
    100,
    202,
    300
  ],
  "falling_us": [
    50,
    151,
    251
  ]
}
```

## Reference output

```json
{
  "hz": 10000.0,
  "duty_pct": 50.0,
  "jitter_pp_us": 4
}
```

Use microseconds with one closing rising edge. Duty is time-weighted. Jitter is the peak-to-peak spread of periods.

[Read the implementation and checks](lab.py) · [Portfolio](https://github.com/Manav-124)

AI-assisted software demo with synthetic inputs. No hardware measurements were used.
