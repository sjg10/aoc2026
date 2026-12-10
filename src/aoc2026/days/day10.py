from __future__ import annotations

import io
from collections import defaultdict
from heapq import heappop, heappush
from itertools import groupby
from math import prod
from operator import itemgetter
from typing import Iterator


class CrystalMaze:
    def __init__(self, lines: list[str]):
        self.grid: set[tuple[int, int]] = set()
        robots_l: list[tuple[int, int]] = []
        targets_l: list[tuple[int, int]] = []
        for x, line in enumerate(lines):
            if len(line) == 0:
                break
            for y, c in enumerate(line):
                loc = (x, y)
                if c == ".":
                    self.grid.add(loc)
                elif c == "@":
                    self.grid.add(loc)
                    robots_l.append(loc)
                elif c == "S":
                    self.grid.add(loc)
                    targets_l.append(loc)
        self.robots: tuple[tuple[int, int], ...] = tuple(sorted(robots_l, key=itemgetter(1)))
        self.targets: tuple[tuple[int, int], ...] = tuple(sorted(targets_l, key=itemgetter(1)))

    def get_nbors(
        self, all_locs: tuple[tuple[int, int], ...]
    ) -> Iterator[tuple[tuple[int, int], ...]]:
        for x in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            yield tuple(
                (loc[0] + x[0], loc[1] + x[1])
                if (loc[0] + x[0], loc[1] + x[1]) in self.grid
                else loc
                for loc in all_locs
            )

    def p1(self) -> int:
        return sum(self.Astar((r[0],), (r[1],)) for r in zip(self.robots, self.targets))

    def p2(self):  # using A*
        return self.Astar(self.robots, self.targets)

    @staticmethod
    def h(sources: tuple[tuple[int, int], ...], targets: tuple[tuple[int, int], ...]) -> int:
        return max(
            abs(loc[0] - targets[i][0]) + abs(loc[1] - targets[i][1])
            for i, loc in enumerate(sources)
        )

    def Astar(
        self, source: tuple[tuple[int, int], ...], target: tuple[tuple[int, int], ...]
    ) -> int:
        # The set of discovered nodes that may need to be (re-)expanded along with their f_score (i.e.estimated distance = g_score + h)
        open_set: list[tuple[int, tuple[tuple[int, int], ...]]] = []
        heappush(open_set, (CrystalMaze.h(source, target), source))

        # g_score[n] is the currently known cost of the cheapest path from start to n.
        g_score = defaultdict(lambda: 100000000)
        g_score[source] = 0

        while open_set:
            current_f_score, current = heappop(open_set)
            if current == target:
                return current_f_score
            for neighbor in self.get_nbors(current):
                tentative_g_score = g_score[current] + 1
                if tentative_g_score < g_score[neighbor]:
                    g_score[neighbor] = tentative_g_score
                    heappush(
                        open_set, (tentative_g_score + CrystalMaze.h(neighbor, target), neighbor)
                    )
        raise RuntimeError


def run(fs: io.TextIOWrapper) -> tuple[str, str]:
    mazes = [
        CrystalMaze(list(group))
        for is_blank, group in groupby((line.strip() for line in fs), key=lambda s: not s)
        if not is_blank
    ]
    return str(prod(m.p1() for m in mazes)), str(prod(m.p2() for m in mazes))
