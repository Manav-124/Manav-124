# soak-watch

Detect sustained temperature excursions with hysteresis in logged data.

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
  "trip_c": 80,
  "reset_c": 75,
  "delay_s": 5,
  "samples": [
    [
      0,
      70
    ],
    [
      2,
      80
    ],
    [
      7,
      83
    ],
    [
      9,
      78
    ],
    [
      12,
      74
    ]
  ]
}
```

## Reference output

```json
{
  "events": [
    [
      7,
      "trip"
    ],
    [
      12,
      "clear"
    ]
  ],
  "active": false
}
```

Pairs are [seconds, Celsius]. Detection occurs at sample times. Missing observations cannot prove continuous overheating. For offline log analysis only.

[Read the implementation and checks](lab.py) · [Portfolio](https://github.com/Manav-124)

AI-assisted software demo with synthetic inputs. No hardware measurements were used.
