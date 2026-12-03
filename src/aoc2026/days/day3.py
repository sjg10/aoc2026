import io
from typing import List, Set, Tuple


class Forest:
    def __init__(self, fs: io.TextIOWrapper) -> None:
        self.points: Set[Tuple[int, int]] = set()
        self.cols: List[Set[int]] = []
        self.p1 = 0
        self.p2 = 0
        for i, line in enumerate(fs):
            for j, x in enumerate(line):
                if i == 0:
                    self.cols.append(set())
                if x == "#":
                    # assume (i,j) is bottom-right
                    # search for bottom left (q,r)
                    for q in range(0, j):
                        for p in self.cols[q]:
                            # (i,j) -> (p,q)
                            rd = i - p
                            cd = j - q
                            r, s = p - cd, q + rd  # top left
                            if (r, s) not in self.points:
                                continue
                            u, v = i - cd, j + rd  # top right
                            if (u, v) in self.points:
                                self.p2 += 1
                                if rd == 0:
                                    self.p1 += 1
                    self.cols[j].add(i)
                    self.points.add((i, j))

    def get_p1(self) -> int:
        return self.p1

    def get_p2(self) -> int:
        return self.p2


def run(fs: io.TextIOWrapper) -> Tuple[str, str]:
    f = Forest(fs)
    return str(f.get_p1()), str(f.get_p2())
