"""
Small helper module for Advent of Code day scripts.

Provides BaseDay which standardises input loading (relative to the script file),
common parsing helpers (ints, grids), timing and a simple run() method that
prints part outputs. Day scripts should import BaseDay and subclass it,
overriding part1() and part2().

Usage example in a day script (2026/day_01/day_01.py):

    import sys
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../utils"))

    from aoc_base import BaseDay

    class Day01(BaseDay):
        def __init__(self, year: int = None, day: int = None, **kwargs):
            super().__init__(year=2026, day=1, **kwargs)

        def part1(self, data):
            # data is the list of lines by default
            return len(data)

        def part2(self, data):
            return 0

    if __name__ == '__main__':
        Day01.main("AoC 2026 day 1")

The input file is looked up next to the script that constructed BaseDay, so
it is found even when the script is invoked from another working directory.
Pass script_file explicitly only to override that.
"""
from __future__ import annotations

import argparse
import inspect
import os
import time
import re
from typing import List, Optional, Any


def _caller_file() -> Optional[str]:
    """Return the file of the first stack frame outside this module.

    That is the day script that constructed BaseDay (or a subclass of it),
    so input files are found next to the script without passing __file__.
    """
    frame = inspect.currentframe()
    try:
        while frame is not None and frame.f_code.co_filename == __file__:
            frame = frame.f_back
        return frame.f_code.co_filename if frame is not None else None
    finally:
        del frame


class BaseDay:
    """Base class for AoC day scripts.

    Parameters
    - year, day: integers identifying the puzzle
    - script_file: path to the day script; defaults to the file that
      constructed the object, so callers normally omit it
    - input_name: filename inside the day folder (default 'input.txt')
    - input_lines: optional pre-loaded lines (bypass file loading)
    - debug: if True, subclasses may print extra diagnostics
    """

    def __init__(self, year: int, day: int, script_file: Optional[str] = None,
                 input_name: str = 'input.txt', input_lines: Optional[List[str]] = None,
                 debug: bool = False):
        self.year = int(year)
        self.day = int(day)
        self.input_name = input_name
        self._input_lines = input_lines
        self.debug = debug

        if script_file is None:
            script_file = _caller_file()
        self.script_file = script_file

        if script_file is not None:
            self.script_dir = os.path.dirname(os.path.abspath(script_file))
        else:
            # fallback to cwd
            self.script_dir = os.getcwd()

    @staticmethod
    def parse_cli(description: Optional[str] = None) -> argparse.Namespace:
        """Parse the standard day-script command line (--debug)."""
        parser = argparse.ArgumentParser(description=description)
        parser.add_argument('--debug', action='store_true', help='print debug output')
        return parser.parse_args()

    @classmethod
    def main(cls, description: Optional[str] = None) -> None:
        """Entry point for a day script: parse the CLI, then run the day.

        Subclasses call this from their __main__ block.
        """
        args = cls.parse_cli(description)
        cls(debug=args.debug).run()

    @property
    def input_path(self) -> str:
        return os.path.join(self.script_dir, self.input_name)

    def read_lines(self, strip_newline: bool = True) -> List[str]:
        if self._input_lines is not None:
            return list(self._input_lines)

        with open(self.input_path, 'r', encoding='utf-8') as f:
            if strip_newline:
                return [line.rstrip('\n') for line in f]
            else:
                return [line for line in f]

    def read_text(self) -> str:
        if self._input_lines is not None:
            return '\n'.join(self._input_lines)
        with open(self.input_path, 'r', encoding='utf-8') as f:
            return f.read()

    def ints_in_line(self, line: str) -> List[int]:
        """Return all integers found in a line using regex (robust)."""
        return [int(x) for x in re.findall(r'-?\d+', line)]

    def read_all_ints(self) -> List[int]:
        """Return all integers appearing anywhere in the input file."""
        text = self.read_text()
        return [int(x) for x in re.findall(r'-?\d+', text)]

    def read_grid_chars(self) -> List[List[str]]:
        return [list(line) for line in self.read_lines()]

    def read_grid_ints(self) -> List[List[int]]:
        return [[int(c) for c in line] for line in self.read_lines()]

    # Convenience wrapper: subclasses override these
    def part1(self, data: Any) -> Any:
        raise NotImplementedError()

    def part2(self, data: Any) -> Any:
        raise NotImplementedError()

    def run(self, data: Optional[Any] = None) -> None:
        """Run parts and print results, plus a timing line when debug is on.

        By default `data` is the list of input lines (stripped).

        Parameters
        - data: optional pre-parsed data to pass to part1/part2
        """
        if data is None:
            data = self.read_lines()

        t0 = time.perf_counter()
        try:
            p1 = self.part1(data)
        except Exception as e:
            print(f'Error running part1: {e}')
            raise
        t1 = time.perf_counter()

        try:
            p2 = self.part2(data)
        except Exception as e:
            print(f'Error running part2: {e}')
            raise
        t2 = time.perf_counter()

        print(p1)
        print(p2)
        if self.debug:
            print(f'# timings: p1={t1-t0:.4f}s p2={t2-t1:.4f}s')


if __name__ == '__main__':
    # quick smoke test when running this helper directly
    print('aoc_base module - not intended to be run directly')
