"""
Advent of code run_all.py script.
Copyright (c) 2023, German Bravo
"""

import sys
import os
import argparse
import subprocess
import re
import traceback


class StoreProvidedValue(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        setattr(namespace, self.dest + '_provided', True)
        setattr(namespace, self.dest, values)


def cmdline_args():
    # Make parser object
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('-d', '--day', type=int,
                   help='select which day to run, options from 1 to 25 (default: complete year)',
                   action=StoreProvidedValue)
    p.add_argument('-y', '--year', type=int, choices=[int(d) for d in os.listdir()
                   if os.path.isdir(os.path.join(os.getcwd(), d)) and not d.startswith('.') and d[0].isdigit()],
                   default=max([int(d) for d in os.listdir() if os.path.isdir(os.path.join(os.getcwd(), d))
                                and not d.startswith('.') and d.isdigit()]),
                   help='select the year to run (default: %(default)s)')
    p.add_argument('-a', '--all', action='store_true',
                   help='run all days available')

    return p.parse_args()


PASSED, FAILED, UNFINISHED = 'passed', 'failed', 'unfinished'

# On GitHub Actions, also emit workflow commands so warnings and errors are annotated in the run summary.
IN_CI = os.environ.get('GITHUB_ACTIONS') == 'true'


def report(status, year, day_dir, message):
    print(f'\t[{status.capitalize()}] {message}')
    if IN_CI and status != PASSED:
        level = 'error' if status == FAILED else 'warning'
        print(f'::{level} title={year} {day_dir}::{message}')
    return status


def load_expected(year):
    """Return {day: (part1, part2)} from <year>/results.txt. A 0 means the answer is not recorded."""
    expected = {}
    path = os.path.join(year, 'results.txt')
    if not os.path.exists(path):
        return expected
    with open(path) as file:
        for day, line in enumerate(file.read().splitlines(), start=1):
            if line.strip():
                part1, part2 = (int(item) for item in line.split(','))
                expected[day] = (part1, part2)
    return expected


def check_output(result, year, day_dir, expected_p1, expected_p2):
    if result.returncode != 0:
        error = result.stderr.strip().splitlines()
        return report(FAILED, year, day_dir,
                      f'exit code {result.returncode}: {error[-1] if error else "no error output"}')

    output = result.stdout.split()
    if not output or len(output) > 2 or not all(re.fullmatch(r'-?\d+', part) for part in output):
        return report(FAILED, year, day_dir, f'output cannot be parsed: {output}')

    calculated = [int(part) for part in output]
    calculated_p2 = calculated[1] if len(calculated) == 2 else None

    if expected_p2 == 0:
        # Only part 1 is recorded (e.g. day 25, which has a single puzzle)
        if calculated[0] == expected_p1:
            return report(PASSED, year, day_dir, f'result: {expected_p1} (part 2 not recorded)')
        return report(FAILED, year, day_dir, f'P1 expected {expected_p1}, got {calculated[0]}')

    if calculated[0] == expected_p1 and calculated_p2 == expected_p2:
        return report(PASSED, year, day_dir, f'results: {expected_p1}, {expected_p2}')
    return report(FAILED, year, day_dir, f'expected {expected_p1}, {expected_p2}; got {calculated[0]}, {calculated_p2}')


def run_script(year, day_dir, expected):
    """Run one day's script and compare its output with results.txt. Returns the status."""
    print(f'Running {day_dir} from year {year}...')
    day = int(re.findall(r'\d+', day_dir)[0])
    expected_p1, expected_p2 = expected.get(day, (0, 0))
    script = os.path.join(os.getcwd(), year, day_dir, day_dir + '.py')

    # A day with no recorded answer is unfinished: warn and skip it instead of failing
    if expected_p1 == 0:
        reason = 'no script' if not os.path.exists(script) else 'no answer recorded in results.txt'
        return report(UNFINISHED, year, day_dir, f'day unfinished ({reason}), skipped')

    if not os.path.exists(script):
        return report(FAILED, year, day_dir, f'results.txt has an answer but {day_dir}.py is missing')

    # use the same python interpreter that is running this script
    result = subprocess.run([sys.executable, script],
                            capture_output=True, text=True, cwd=os.path.join(os.getcwd(), year, day_dir))
    return check_output(result, year, day_dir, expected_p1, expected_p2)


def day_dirs(year):
    return sorted(d for d in os.listdir(year)
                  if os.path.isdir(os.path.join(os.getcwd(), year, d)) and d.startswith('day'))


def execute_scripts(args):
    """Run the selected days and return the list of statuses."""
    if args.all:
        # Only consider directories whose names are numeric year values (e.g. '2015', '2024')
        years = sorted([y for y in os.listdir() if os.path.isdir(os.path.join(os.getcwd(), y)) and y.isdigit()], key=int)
    else:
        years = [str(args.year)]

    statuses = []
    for year in years:
        expected = load_expected(year)
        if not args.all and getattr(args, 'day_provided', False):
            days = [f'day_{args.day:02}']
        else:
            days = day_dirs(year)
        for day_dir in days:
            statuses.append(run_script(year, day_dir, expected))
    return statuses


if __name__ == '__main__':
    if sys.version_info < (3, 5, 0):
        sys.stderr.write('You need python 3.5 or later to run this script\n')
        sys.exit(1)

    try:
        statuses = execute_scripts(cmdline_args())
    except Exception as e:
        print(f'An exception occurred: {e}')
        traceback.print_exc()
        sys.exit(1)

    passed, failed, unfinished = (statuses.count(s) for s in (PASSED, FAILED, UNFINISHED))
    print(f'\nSummary: {passed} passed, {failed} failed, {unfinished} unfinished')
    sys.exit(1 if failed else 0)
