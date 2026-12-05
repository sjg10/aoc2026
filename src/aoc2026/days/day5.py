import io
from functools import cache
from itertools import count, product
from typing import Tuple


@cache
def parse(inp: str, x: int) -> int:
    if len(inp) == 3:
        ret = x * 10 + int(inp[1])
    elif inp[1] == "*":
        ret = x * int(inp[2])
    elif inp[1] == "/":
        ret = x // int(inp[2])
    elif inp == "[oct]":
        ret = int(oct(x)[2:])
    elif inp == "[bksp]":
        ret = x // 10
    elif inp[2:4] == "->":
        a = inp[1]
        b = inp[4]
        ret = int(str(x).replace(a, b))
    return ret if ret < 10000 else x


def run(fs: io.TextIOWrapper) -> Tuple[str, str]:
    ops = list(fs.read().split())
    results = {0}
    p1 = 0
    p2 = 0
    for i in count(1):
        new_results = {parse(op, x) for x, op in product(results, ops)}
        terminate = new_results.issubset(results)
        results.update(new_results)
        if i == 3:
            p1 = sum(results)
        if terminate:
            p2 = sum(results)
            break

    return str(p1), str(p2)
