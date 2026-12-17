# SectionWeaver

Enumerate clash-free university timetables and rank them by idle time.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Map courses to sections and meetings. Each meeting is a day, start minute and end minute. The search is exhaustive, so keep section lists small.

## Example input

```json
{
  "courses": {
    "OOP": {
      "A": [
        [
          "Mon",
          540,
          630
        ]
      ],
      "B": [
        [
          "Wed",
          630,
          720
        ]
      ]
    },
    "COAL": {
      "C": [
        [
          "Mon",
          600,
          690
        ]
      ]
    }
  }
}
```

## Example result

```json
[
  {
    "sections": {
      "OOP": "B",
      "COAL": "C"
    },
    "idle": 0,
    "meetings": [
      [
        "Mon",
        600,
        690
      ],
      [
        "Wed",
        630,
        720
      ]
    ]
  }
]
```

## Reference check

The built-in test evaluates `len(output) == 1 and output[0]["sections"]["OOP"] == "B"` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.
