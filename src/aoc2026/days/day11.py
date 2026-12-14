from __future__ import annotations

import io
from dataclasses import dataclass


def accumulate(fs: list[str], init: int) -> int:
    acc = init
    for line in fs:
        ls = line.strip().split()
        if len(ls) == 9:
            if ls[7] == "<" and acc >= int(ls[8]):
                continue
            elif ls[7] == ">" and acc <= int(ls[8]):
                continue
        if ls[2] == "acc":
            acc += int(ls[4])
        else:
            acc = int(ls[2]) - acc
    return acc


@dataclass(frozen=True, order=True)
class Range:
    left: int
    right: int

    def shift1(self, a: int) -> Range:
        """
        Shift range x - a
        """
        return Range(self.left - a, self.right - a)

    def shift2(self, a: int):
        """
        Shift range a - x
        """
        return Range(a - self.right, a - self.left)

    def split_gt(self, a: int) -> Range | None:
        """
        Cut a range to be > a. Or None if no part is > a
        """
        if self.left > a:
            return self
        elif self.right <= a:
            return None
        else:
            return Range(a + 1, self.right)

    def split_lt(self, a: int) -> Range | None:
        """
        Cut a range to be < a. Or None if no part is < a
        """
        if self.right < a:
            return self
        elif self.left >= a:
            return None
        else:
            return Range(self.left, a - 1)

    def merge(self, other: Range) -> Range | None:
        """
        Compare two ranges, and return them merged into 1 or None if they dont overlap
        """
        if self.left <= other.left and self.right >= other.right:
            return self
        elif self.left >= other.left and self.right <= other.right:
            return other
        elif self.left >= other.left and self.left <= other.right + 1:
            return Range(other.left, self.right)
        elif self.right <= other.right and self.right >= other.left - 1:
            return Range(self.left, other.right)
        else:
            return None

    @staticmethod
    def combine_lt(a: list[Range], b: list[Range], x: int) -> list[Range]:
        """
        Combine two sorted lists of non overlapping ranges.
        Take only the < x from b and the >= x from a
        """
        ret = [b_s for c in b if (b_s := c.split_lt(x))]
        for c in a:
            if a_s := c.split_gt(x - 1):
                if ret and (merged := ret[-1].merge(a_s)):
                    ret[-1] = merged
                else:
                    ret.append(a_s)
        return ret

    @staticmethod
    def combine_gt(a: list[Range], b: list[Range], x: int) -> list[Range]:
        """
        Combine two sorted lists of non overlapping ranges.
        Take only the > x from b and the <= x from a
        """
        ret = [a_s for c in a if (a_s := c.split_lt(x + 1))]
        for c in b:
            if b_s := c.split_gt(x):
                if ret and (merged := ret[-1].merge(b_s)):
                    ret[-1] = merged
                else:
                    ret.append(b_s)
        return ret

    def __len__(self) -> int:
        return 1 + self.right - self.left


def accumulate_reverse(fs: list[str], target: int) -> int:
    cur: list[Range] = [Range(target, target)]
    for line in reversed(fs):
        ls = line.strip().split()
        new: list[Range] = []
        if ls[2] == "acc":
            new = [c.shift1(int(ls[4])) for c in cur]
        else:
            new = [c.shift2(int(ls[2])) for c in reversed(cur)]  # reverse so new is still sorted
        if len(ls) == 9:
            if ls[7] == "<":
                cur = Range.combine_lt(cur, new, int(ls[8]))
            elif ls[7] == ">":
                cur = Range.combine_gt(cur, new, int(ls[8]))
        else:
            cur = new
    return sum(len(c) for c in cur)


def run(fs: io.TextIOWrapper) -> tuple[str, str]:
    lines = fs.readlines()
    p1 = accumulate(lines, 2026)
    p2 = accumulate_reverse(lines, 2026)
    return str(p1), str(p2)
