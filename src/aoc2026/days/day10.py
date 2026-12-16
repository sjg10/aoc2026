from __future__ import annotations

import io
from collections import defaultdict
from heapq import heappop, heappush
from itertools import groupby
from math import prod
from typing import Iterator

# Encode coordinates as x * BASE_INT + y for speed
BASE_INT = 1024


class CrystalMaze:
    def __init__(self, lines: list[str]):
        self.grid: list[int] = []  # Encode coords as single int: x * width + y for speed
        robots_l: list[int] = []
        targets_l: list[int] = []
        i = 0
        for line in lines:
            if len(line) == 0:
                break
            line = line.strip()
            self.width = len(line)
            for c in line:
                if c == ".":
                    self.grid.append(True)
                elif c == "@":
                    self.grid.append(True)
                    robots_l.append(i)
                elif c == "S":
                    self.grid.append(True)
                    targets_l.append(i)
                else:
                    assert c == "#"
                    self.grid.append(False)
                i += 1

        self.robots: tuple[int, ...] = tuple(sorted(robots_l, key=lambda loc: loc % self.width))
        self.targets: tuple[int, ...] = tuple(sorted(targets_l, key=lambda loc: loc % self.width))
        self.shortest_single_path = self._precompute_heuristic()

    def get_nbors(self, all_locs: tuple[int, ...]) -> Iterator[tuple[int, ...]]:
        yield tuple(loc + self.width if self.grid[loc + self.width] else loc for loc in all_locs)
        yield tuple(loc - self.width if self.grid[loc - self.width] else loc for loc in all_locs)
        yield tuple(loc + 1 if self.grid[loc + 1] else loc for loc in all_locs)
        yield tuple(loc - 1 if self.grid[loc - 1] else loc for loc in all_locs)

    def p1(self) -> int:
        return sum(self.shortest_single_path[r] for r in self.robots)

    def p2(self):
        return self.Astar(self.robots, self.targets)

    def h(self, sources: tuple[int, ...]) -> int:
        return max(self.shortest_single_path[loc] for loc in sources)

    def _precompute_heuristic(self) -> dict[int, int]:
        heuristic: dict[int, int] = {}
        for target in self.targets:
            heuristic.update(self._dijkstra(target))
        return heuristic

    def _dijkstra(self, target: int) -> defaultdict[int, int]:
        """
        Dijkstra to find shortest paths to target from every reachable point
        """
        distances: defaultdict[int, int] = defaultdict(lambda: 100000000)
        distances[target] = 0

        pq: list[tuple[int, int]] = []
        heappush(pq, (0, target))

        visited = set()

        while pq:
            current_distance, current_node = heappop(pq)

            if current_node in visited:
                continue
            visited.add(current_node)

            for neighbor_1ple in self.get_nbors((current_node,)):
                neighbor = neighbor_1ple[0]  # extract from 1-ple
                tentative_distance = current_distance + 1
                if tentative_distance < distances[neighbor]:
                    distances[neighbor] = tentative_distance
                    heappush(pq, (tentative_distance, neighbor))
        return distances

    def Astar(self, source: tuple[int, ...], target: tuple[int, ...]) -> int:
        # The set of discovered nodes that may need to be (re-)expanded along with their f_score (i.e.estimated distance = g_score + h)
        open_set: list[tuple[int, tuple[int, ...]]] = []
        heappush(open_set, (self.h(source), source))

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
                    heappush(open_set, (tentative_g_score + self.h(neighbor), neighbor))
        raise RuntimeError


def run(fs: io.TextIOWrapper) -> tuple[str, str]:
    mazes = [
        CrystalMaze(list(group))
        for is_blank, group in groupby((line.strip() for line in fs), key=lambda s: not s)
        if not is_blank
    ]
    return str(prod(m.p1() for m in mazes)), str(prod(m.p2() for m in mazes))
