import io
from typing import Tuple


def run(fs: io.TextIOWrapper) -> Tuple[str, str]:
    text = list(fs.readline().strip().split()[-1])
    start = int(fs.readline().strip().split()[-1])
    length = int(fs.readline().strip().split()[-1])
    i = 0
    while len(text) < start + length:
        text.extend(reversed(text[i : i + i + 1]))
        i += 1
    return "".join(text[start - 1 : (start - 1) + length]), ""
