# adventofcode

My solutions to [Advent of Code](https://adventofcode.com/) puzzles, one Python script per day, organised by year.

## Layout

```
<year>/
├── results.txt          # expected answers, one line per day: "part1,part2"
└── day_NN/
    ├── day_NN.py        # solution (subclass of BaseDay)
    ├── input.txt        # personal puzzle input
    └── README.md        # puzzle text
utils/
├── aoc_base.py         # BaseDay: input loading, timing, shared --debug CLI
└── ...                 # small helper scripts
run_all.py              # runs one day, or a whole year, and checks against results.txt
```

Years 2015, 2023, 2024, 2025 and 2026 are present. Only some of them are complete.

## Running a solution

Each day script is runnable on its own. Run it from anywhere:

```bash
python3 2026/day_01/day_01.py           # prints the two answers
python3 2026/day_01/day_01.py --debug   # adds debug output and a timing line
```

To run one day or a whole year with checking against `results.txt`, use `run_all.py` from the repo root:

```bash
python3 run_all.py -y 2026 -d 1    # one day
python3 run_all.py -y 2026 -a      # every day in the year
```

## Writing a new day

Copy an existing day folder and adjust the class. The base class handles input loading and the command line:

```python
from aoc_base import BaseDay

class Day01(BaseDay):
    def __init__(self, **kwargs):
        super().__init__(year=2026, day=1, **kwargs)

    def part1(self, data):
        ...

    def part2(self, data):
        ...

if __name__ == '__main__':
    Day01.main("AoC 2026 day 1")
```

`BaseDay` finds `input.txt` next to the script, and `main()` provides the `--debug` flag. Use `self.debug` inside the solution to print extra diagnostics.
