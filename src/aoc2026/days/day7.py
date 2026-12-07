import io
from typing import List, Tuple

from sympy import Eq, solve, symbols


def volcano_solve(fs: io.TextIOWrapper, target_symbols: List[str]) -> List[Tuple[int, int]]:
    eqns_x = []
    eqns_y = []
    symbol_map = {}
    for line in fs:
        linesplit = line.strip().split()
        name = linesplit[0]
        if name not in symbol_map:
            symbol_map[name] = symbols(name)
        name = symbol_map[name]
        if linesplit[2] == "at":
            locsplit = linesplit[3].split(",")
            eqns_x.append(Eq(name, int(locsplit[0])))
            eqns_y.append(Eq(name, int(locsplit[1])))
        elif linesplit[2] == "between":
            a = linesplit[3]
            b = linesplit[5]
            if a not in symbol_map:
                symbol_map[a] = symbols(a)
            a = symbol_map[a]
            if b not in symbol_map:
                symbol_map[b] = symbols(b)
            b = symbol_map[b]
            eqns_x.append(Eq(name, (a + b) / 2))
            eqns_y.append(Eq(name, (a + b) / 2))
        else:
            locsplit = linesplit[2].split(",")
            a = linesplit[4]
            if a not in symbol_map:
                symbol_map[a] = symbols(a)
            a = symbol_map[a]
            eqns_x.append(Eq(name, a + int(locsplit[0])))
            eqns_y.append(Eq(name, a + int(locsplit[1])))
    x_solutions = solve(eqns_x, list(symbol_map.values()), dict=True)
    y_solutions = solve(eqns_y, list(symbol_map.values()), dict=True)
    return [(x_solutions[0][symbol_map[x]], y_solutions[0][symbol_map[x]]) for x in target_symbols]


def run(fs: io.TextIOWrapper) -> tuple[str, str]:
    res = volcano_solve(fs, ["SHOVEL", "X"])
    return f"{res[0][0]},{res[0][1]}", f"{res[1][0]},{res[1][1]}"
