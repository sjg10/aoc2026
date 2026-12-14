from __future__ import annotations

import io
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from functools import partial
from heapq import heappop, heappush
from typing import Callable, Iterator


@dataclass(frozen=True, order=True)
class Point:
    x: int
    y: int

    def nbors(self) -> Iterator[Point]:
        yield Point(self.x + 1, self.y)
        yield Point(self.x - 1, self.y)
        yield Point(self.x, self.y + 1)
        yield Point(self.x, self.y - 1)


@dataclass(frozen=True)
class Path:
    start: Point
    end: Point
    distance: int


def dijkstra(
    end_points: set[Point], get_nbor: Callable[[Point], Iterator[tuple[Point, int]]]
) -> dict[Point, set[Path]]:
    ret: dict[Point, set[Path]] = {}
    for start in end_points:
        nxt = False
        ret[start] = set()
        visited: defaultdict[Point, float] = defaultdict(lambda: float("inf"))
        visited[start] = 0
        pq: list[tuple[int, Point]] = [(0, start)]

        while pq:
            current_weight, cur_v = heappop(pq)
            for nbor, extra_weight in get_nbor(cur_v):
                weight = current_weight + extra_weight
                if nbor not in visited:
                    if weight < visited[nbor]:
                        visited[nbor] = weight
                        heappush(pq, (weight, nbor))
                        if nbor in end_points and nbor != start:
                            ret[start].add(Path(start, nbor, weight))
                            if len(ret[start]) == len(end_points) - 1:
                                nxt = True
                                break
            if nxt:
                break
    return {r: ret[r] for r in ret if ret[r]}


class Workshop:
    def __init__(self, fs: io.TextIOWrapper, recurse_depth: int) -> None:
        self.recurse_depth = recurse_depth
        self.recurse_map: dict[str, dict[Point, str]] = {}
        self.mundane_map: dict[str, dict[Point, bool]] = {}
        for line in fs:
            try:
                if not line.strip():
                    break
                cur_room = line.strip().split()[-1][1:-2]
                self.recurse_map[cur_room] = {}
                self.mundane_map[cur_room] = {}
                next(fs)
                x = 0
                while ls := next(fs).strip():
                    for y, c in enumerate(ls):
                        self.recurse_map[cur_room][Point(x, y)] = c
                    x += 1
                x = 0
                while ls := next(fs).strip():
                    for y, c in enumerate(ls):
                        self.mundane_map[cur_room][Point(x, y)] = c == "."
                    x += 1
                next(fs)
            except StopIteration:
                break
        # Assume T exists and all tiles have same width/height
        self.tile_height: int = max(a.x + 1 for a in self.recurse_map["T"])
        self.tile_width: int = max(a.y + 1 for a in self.recurse_map["T"])

    def pt_map(self, a: Point, rec_a: Point, depth: int) -> Point:
        return Point(
            rec_a.x + a.x * (self.tile_height ** (depth + 1)),
            rec_a.y + a.y * (self.tile_width ** (depth + 1)),
        )

    def get_successful_path(self, paths: dict[Point, set[Path]], depth: int) -> int:
        best_path = 1000000000000000000
        for p in paths:
            if p.y == 0:
                for pth in paths[p]:
                    if pth.end.y == self.tile_width ** (depth) - 1:
                        best_path = min(best_path, pth.distance)
        return best_path

    def get_edge_points(self, pts: Iterable[Point], depth: int) -> set[Point]:
        return {
            a
            for a in pts
            if a.x == 0
            or a.x == (self.tile_height ** (depth + 1)) - 1
            or a.y == 0
            or a.y == (self.tile_width ** (depth + 1)) - 1
        }

    def get_mundane_paths(self) -> dict[str, dict[Point, set[Path]]]:
        paths: dict[str, dict[Point, set[Path]]] = {}

        def get_nbors_mundane(
            a: Point, mundane_map: dict[Point, bool]
        ) -> Iterator[tuple[Point, int]]:
            for b in a.nbors():
                if mundane_map.get(b, False):
                    yield b, 1

        for t in self.mundane_map:
            edge_points = self.get_edge_points(
                filter(lambda a: self.mundane_map[t][a], self.mundane_map[t]), 0
            )
            paths[t] = dijkstra(
                edge_points, partial(get_nbors_mundane, mundane_map=self.mundane_map[t])
            )
        return paths

    def get_recursed_paths(
        self, paths: dict[str, dict[Point, set[Path]]], depth: int
    ) -> dict[str, dict[Point, set[Path]]]:
        def get_nbors_recurse(
            a: Point, existing_paths: dict[Point, set[Path]]
        ) -> Iterator[tuple[Point, int]]:
            for pth in existing_paths[a]:
                yield pth.end, pth.distance
                for b in pth.end.nbors():
                    if b in existing_paths:
                        yield b, 1 + pth.distance

        # Map the paths of individual parts into absolute paths in larger grid.
        newpaths: dict[str, dict[Point, set[Path]]] = {}
        for t in self.recurse_map:
            curpaths: dict[Point, set[Path]] = {}
            for a_coord, a_src in self.recurse_map[t].items():
                for pth_start, pths in paths[a_src].items():
                    new_start = self.pt_map(a_coord, pth_start, depth)
                    curpaths[new_start] = set()
                    for pth in pths:
                        np = Path(
                            self.pt_map(a_coord, pth.start, depth),
                            self.pt_map(a_coord, pth.end, depth),
                            pth.distance,
                        )
                        curpaths[new_start].add(np)
            # Now dijkstra the larger grid:
            edge_points = self.get_edge_points(curpaths, depth + 1)
            newpaths[t] = dijkstra(edge_points, partial(get_nbors_recurse, existing_paths=curpaths))
        return newpaths

    def p1(self) -> int:
        paths = self.get_mundane_paths()
        for depth in range(self.recurse_depth + 1):  # we do this once (mundane) + recursions
            paths = self.get_recursed_paths(paths, depth)
        return self.get_successful_path(paths["T"], self.recurse_depth + 2)


def run(fs: io.TextIOWrapper) -> tuple[str, str]:
    w = Workshop(fs, 8)
    return str(w.p1()), "Merry Christmas"
