import io
from typing import List, Tuple


def get_copy_idx(max: int, start_str_len: int) -> List[Tuple[int, int, int]]:
    """
    Find regions: (lowerbound, upperbound, originstartpos) where a region comes from
    """
    regions = []
    j = 0
    x = start_str_len
    while x <= max:
        regions.append((x, x + j, j * 2))
        j += 1
        x += j
    return regions


def get_ch(idxs: List[int], regions: List[Tuple[int, int, int]]) -> List[int]:
    """
    Using regions, map idxs back down to the starting region
    """
    max_idx = max(idxs)  # check max to quickly skip through ignorable regions
    for r in reversed(regions):
        if r[0] > max_idx:
            continue
        for i, idx in enumerate(idxs):
            if r[0] <= idx <= r[1]:
                idxs[i] = r[2] - (idx - r[0])
        max_idx = max(idxs)
    return idxs


def find(text: str, start: int, length: int) -> Tuple[str, str]:
    regions = get_copy_idx(start + length + 100000000000000, len(text))
    idxs = list(range(start - 1, start + length - 1)) + list(
        range(start + 100000000000000 - 1, start + 100000000000000 + length - 1)
    )
    newidxs = get_ch(idxs, regions)
    p1 = "".join(text[i] for i in newidxs[:length])
    p2 = "".join(text[i] for i in newidxs[length:])
    return p1, p2


def run(fs: io.TextIOWrapper) -> Tuple[str, str]:
    text = fs.readline().strip().split()[-1]
    start = int(fs.readline().strip().split()[-1])
    length = int(fs.readline().strip().split()[-1])
    return find(text, start, length)
