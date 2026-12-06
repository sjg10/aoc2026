import io
from collections import defaultdict
from heapq import heappop, heappush
from itertools import product
from typing import Dict, List, Set, Tuple


class Airfield:
    def __init__(self, fs: io.TextIOWrapper) -> None:
        self.graph = defaultdict(set)
        for line in fs:
            l1 = line.split("-")
            targets = list(map(int, l1[1].split(",")))
            src = int(l1[0])
            self.graph[src].update(targets)
            for t in targets:
                self.graph[t].add(src)
        self._label()

    def _label(self) -> None:
        # Find the corners (nodes of order 2) an pick one as top left
        corners = {x for x in self.graph if self.is_corner(x)}
        top_left = corners.pop()
        # Find its closest other corner, and assume top right, to form a top edge path
        top_edge = self.find_shortest_path_to_corner(top_left)

        # Now start label coords for that path
        self.coords: Dict[int, Tuple[int, int]] = {}
        for i, x in enumerate(top_edge):
            self.coords[x] = (0, i)

        # And iterate through each row (unvisited neighbours of last row)
        last_row = set(top_edge)
        self.size = len(last_row)  # b/c square
        while last_row:
            next_row: Set[int] = set()
            for x in last_row:
                for y in self.graph[x]:
                    if y not in self.coords:
                        # New point y directly below x
                        self.coords[y] = (self.coords[x][0] + 1, self.coords[x][1])
                        if self.coords[y] == (self.size // 2, self.size // 2):
                            self.centre = y
                        next_row.add(y)
            last_row = next_row

    def is_corner(self, x: int) -> bool:
        return len(self.graph[x]) == 2

    def find_centre(self) -> int:
        return self.centre

    def find_new_coord(
        self, target: int, id1: Tuple[int, int], id2: Tuple[int, int], id3: Tuple[int, int]
    ) -> Tuple[int, int]:

        new = [id1, id2, id3]

        def coordmap(x: int, mod: Tuple[int, ...]):
            return (mod[0] * x) + sum(mod[1:])

        # Test all affine transforms of x
        coordflip = False
        for xmod in product(
            [-1, 1], [0, self.coords[1][0], -self.coords[1][0]], [0, id1[0], -id1[0]]
        ):
            if all(coordmap(self.coords[i][0], xmod) == new[i - 1][0] for i in range(1, 4)):
                break
        else:
            coordflip = True
            for xmod in product(
                [-1, 1], [0, self.coords[1][0], -self.coords[1][0]], [0, id1[1], -id1[1]]
            ):
                if all(coordmap(self.coords[i][0], xmod) == new[i - 1][1] for i in range(1, 4)):
                    break
            else:
                raise RuntimeError("No compatible map for x found")

        # Test all affine transforms of y
        if not coordflip:
            for ymod in product(
                [-1, 1], [0, self.coords[1][1], -self.coords[1][1]], [0, id1[1], -id1[1]]
            ):
                if all(coordmap(self.coords[i][1], ymod) == new[i - 1][1] for i in range(1, 4)):
                    break
            else:
                raise RuntimeError("No compatible map for y found")
        else:
            for ymod in product(
                [-1, 1], [0, self.coords[1][1], -self.coords[1][1]], [0, id1[0], -id1[0]]
            ):
                if all(coordmap(self.coords[i][1], ymod) == new[i - 1][0] for i in range(1, 4)):
                    break
            else:
                raise RuntimeError("No compatible map for y found")

        if not coordflip:
            return (coordmap(self.coords[target][0], xmod), coordmap(self.coords[target][1], ymod))
        else:
            return (coordmap(self.coords[target][1], ymod), coordmap(self.coords[target][0], xmod))

    def find_shortest_path_to_corner(self, source: int) -> List[int]:
        """
        Dijkstra to find shortest paths from source to a closest other corner
        """
        distances = {node: float("inf") for node in self.graph}
        distances[source] = 0
        predecessors = defaultdict(int)

        pq: List[Tuple[int, int]] = []
        heappush(pq, (0, source))

        visited = set()

        while pq:
            current_distance, current_node = heappop(pq)

            if current_node in visited:
                continue
            visited.add(current_node)

            for neighbor in self.graph[current_node]:
                tentative_distance = current_distance + 1
                if tentative_distance < distances[neighbor]:
                    distances[neighbor] = tentative_distance
                    predecessors[neighbor] = current_node
                    heappush(pq, (tentative_distance, neighbor))
                    if self.is_corner(neighbor):
                        # Found closest corner, now unravel the path
                        ret: List[int] = []
                        p = neighbor
                        while p != source:
                            ret.insert(0, p)
                            p = predecessors[p]
                            assert p != 0
                        ret.insert(0, source)
                        return ret
        raise RuntimeError("Completed graph found no other corner")


def run(fs: io.TextIOWrapper) -> Tuple[str, str]:
    airfield = Airfield(fs)
    centre = airfield.find_centre()
    new_2026 = airfield.find_new_coord(2026, (47, 30), (29, 59), (56, 35))
    return str(centre), f"{new_2026[0]},{new_2026[1]}"
