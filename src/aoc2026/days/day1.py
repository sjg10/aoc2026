import io
from collections import defaultdict
from operator import itemgetter
from typing import DefaultDict, Tuple


def run(fs: io.TextIOWrapper) -> Tuple[str, str]:
    summary: DefaultDict[int, int] = defaultdict(int)
    for line in fs:
        summary[int(line)] += 1
    s = sorted(summary.items(), key=itemgetter(1), reverse=True)
    return str(s[0][0] * s[1][0] * s[2][0]), str(s[-1][0] * s[-2][0] * s[-3][0])
