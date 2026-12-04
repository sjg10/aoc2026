import io
from itertools import count
from typing import List, Tuple


class Barcode:
    def __init__(self, line: str) -> None:
        self.inp = line.strip()

    def _test(self, seq: List[str], fixed: List[bool]) -> Tuple[bool, bool]:
        """
        Check if seq of instructions where some are fixed works for this barcode.
        Update seq and fixed as possible
        Return success if works, and compatible if _test can make more changes
        """
        compatible = True
        success = True
        for j, x in enumerate(self.inp):
            seq_idx = j % len(seq)
            if x == seq[seq_idx]:
                fixed[seq_idx] = True
            elif x != "?" and x != seq[seq_idx]:
                success = False
                if fixed[seq_idx]:
                    compatible = False
                    break
                else:
                    seq[seq_idx] = x
                    fixed[seq_idx] = True
        return success, compatible

    def find_min_instruction_set(self) -> int:
        for i in count(1):
            seq = ["r" for _ in range(i)]
            fixed = [False for _ in range(i)]
            while (res := self._test(seq, fixed))[1]:  # loop while compatible
                if res[0]:  # and return i on success - found an instruction set!
                    return i
        raise RuntimeError("Should not reach")


def run(fs: io.TextIOWrapper) -> Tuple[str, str]:
    lines = [line.strip() for line in fs.readlines()]
    p1 = sum(Barcode(line).find_min_instruction_set() for line in lines)
    p2 = Barcode("".join(lines)).find_min_instruction_set()
    return str(p1), str(p2)
