import io
from collections import defaultdict
from typing import DefaultDict, Dict, Tuple


def run(fs: io.TextIOWrapper) -> Tuple[str, str]:
    col_map: Dict[str, int] = {x: i for i, x in enumerate("roygbv")}
    cur_pos = col_map["r"]
    p1 = 0
    col_cnts: DefaultDict[int, int] = defaultdict(int)
    while (x := fs.read(1)) in col_map:
        nxt = col_map[x]
        col_cnts[nxt] += 1
        p1 += nxt - cur_pos + (6 if cur_pos >= nxt else 0)
        cur_pos = nxt

    p2 = 6 * (col_cnts[0])  # start with reds
    distance = 5  # distance to next furthest color
    for i in range(5, 0, -1):
        if col_cnts[i]:
            p2 += distance + 6 * (col_cnts[i] - 1)
            distance = 5
        else:
            distance -= 1

    return str(p1), str(p2)
