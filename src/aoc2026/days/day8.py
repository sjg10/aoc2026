import io
from math import floor, sqrt
from typing import List, Tuple

P2_OFFSET: int = 100000000000000


def triangle(n: int, start_str_len: int) -> int:
    return start_str_len + (n * (n + 1)) // 2


def triangle_inv(x: int, start_str_len: int) -> float:
    return -0.5 + sqrt(0.25 - 2 * (start_str_len - x))


def get_ch(idxs: List[int], start_str_len: int) -> List[int]:
    """
    Using regions, map idxs back down to the starting region
    """
    for i in range(len(idxs)):
        while idxs[i] >= start_str_len:
            n = triangle_inv(idxs[i], start_str_len)
            floorn = floor(n)
            region_floor = triangle(floorn, start_str_len)
            mapped_from = floorn * 2
            idxs[i] = mapped_from - (idxs[i] - region_floor)
    return idxs


def find(text: str, start: int, length: int) -> Tuple[str, str]:
    idxs = list(range(start - 1, start + length - 1)) + list(
        range(start + P2_OFFSET - 1, start + P2_OFFSET + length - 1)
    )
    newidxs = get_ch(idxs, len(text))
    p1 = "".join(text[i] for i in newidxs[:length])
    p2 = "".join(text[i] for i in newidxs[length:])
    return p1, p2


def run(fs: io.TextIOWrapper) -> Tuple[str, str]:
    text = fs.readline().strip().split()[-1]
    start = int(fs.readline().strip().split()[-1])
    length = int(fs.readline().strip().split()[-1])
    return find(text, start, length)
