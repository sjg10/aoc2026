import argparse
import importlib
from pathlib import Path
from time import perf_counter
from typing import Set

CURRENT_DAY: int = 12
SKIPS: Set[int] = {8, 9, 10, 11}

TITLE: str = """
┏┓ ┓         ┏┓┏  ┏┓   ┓    ┏┓┏┓┏┓┏┓
┣┫┏┫┓┏┏┓┏┓╋  ┃┃╋  ┃ ┏┓┏┫┏┓  ┏┛┃┫┏┛┣┓
┛┗┗┻┗┛┗ ┛┗┗  ┗┛┛  ┗┛┗┛┗┻┗   ┗━┗┛┗━┗┛
"""


def adventofcode(input_dir_list: Path, current_day: int, skip: Set[int]) -> None:
    """
    Run advent of code up to and including current_day
    """
    print(TITLE)
    for day in range(1, current_day + 1):
        module = importlib.import_module(f"aoc2026.days.day{day}")
        run = module.run
        print(f"\n{'#' * 32}\nDay {day}")
        if day in skip:
            print("SKIP")
            continue
        start = perf_counter()
        res = run(open(input_dir_list / Path(f"day{day}.txt")))
        end = perf_counter()
        print(f"Part 1: {res[0]}")
        print(f"Part 2: {res[1]}")
        print(f"Time elapsed: {(end - start) * 1000:.02f}ms")


def main() -> None:
    """
    Main function for CLI
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("input_dir", type=Path, help="Input directory path")
    args = parser.parse_args()
    adventofcode(Path(args.input_dir), CURRENT_DAY, SKIPS)


if __name__ == "__main__":
    adventofcode(Path("input"), CURRENT_DAY, SKIPS)
