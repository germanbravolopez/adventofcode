import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../utils"))

from aoc_base import BaseDay
import math

class Day01(BaseDay):
    def __init__(self, year: int = None, day: int = None,
                 script_file: str = None, **kwargs):
        self.debug = kwargs.pop("debug", False)
        super().__init__(year=year, day=day, script_file=script_file, **kwargs)

    def count(self, lst):
        cnt = {}
        for x in lst:
            if x not in cnt:
                cnt[x] = 0
            cnt[x] += 1
        return cnt

    def part1(self, data, reverse=True):
        ids = self.count(sorted(data))
        top_three = sorted(ids.items(), key=lambda item: item[1], reverse=reverse)[:3]

        if self.debug:
            print(ids)
            for place, (key, count) in enumerate(top_three, start=1):
                print(f"Top {place}: {key}, count: {count}")

        return int(top_three[0][0]) * int(top_three[1][0]) * int(top_three[2][0])

    def part2(self, data):
        return self.part1(data, reverse=False)


if __name__ == '__main__':
    Day01(year=2025, day=1, script_file=__file__, debug=False).run(suppress_timings = True)
