import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../utils'))

from aoc_base import BaseDay
import math

class Day02(BaseDay):
    def __init__(self, year: int = None, day: int = None, **kwargs):
        super().__init__(year=2026, day=2, **kwargs)

        self.code = 'roygbv'

    def part1(self, data, reverse=True):

        if self.debug:
            for idx, char in enumerate(data[0]):
                print(f'idx: {idx}, char: {char}')
        return 0

    def part2(self, data):
        return 0


if __name__ == '__main__':
    Day02.main('AoC 2026 day 2')
