import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../utils'))

from aoc_base import BaseDay
import math

class Day02(BaseDay):
    def __init__(self, year: int = None, day: int = None, **kwargs):
        super().__init__(year=2026, day=2, **kwargs)

        self.code = 'roygbv'
        self.current_index = 0

    def part1(self, data, reverse=True):
        distance = 0
        for _, char in enumerate(data[0]):
            if self.debug:
                print(f'current_index: {self.current_index}, char: {char}, char_index: {self.code.index(char)}')

            updated_distance = (self.code.index(char) - self.current_index) % len(self.code)
            if updated_distance != 0:
                distance += updated_distance
            else:
                distance += len(self.code)

            if self.debug:
                print(f'distance: {distance}')

            self.current_index = self.code.index(char)

        return distance

    def part2(self, data):
        self.current_index = 0
        max_distance_code = 'rvbgyo'

        sorted_data = sorted(data[0], key=lambda x: max_distance_code.index(x))
        if self.debug:
            print(f'sorted_data: {sorted_data}')
        distance = self.part1([sorted_data])
        return distance


if __name__ == '__main__':
    Day02.main('AoC 2026 day 2')
