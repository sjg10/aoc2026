import io
from typing import Dict, List, Set, Tuple


class Eqn:
    def __init__(self, lhs: Dict[str, float], rhs: Tuple[float, float]) -> None:
        self.lhs = lhs
        self.rhs = rhs
        self.symbols: List[str] = []

    def set_symbol_map(self, symbols: List[str]) -> None:
        self.symbols = symbols

    def get_coeff(self, sym: str) -> float:
        return self.lhs.get(sym, 0)

    def __getitem__(self, j: int) -> float:
        if j < len(self.symbols):
            return self.lhs.get(self.symbols[j], 0)
        elif j == len(self.symbols):
            return self.rhs[0]
        elif j == len(self.symbols) + 1:
            return self.rhs[1]
        else:
            raise KeyError

    def __setitem__(self, j: int, x: float) -> None:
        if j < len(self.symbols):
            if x == 0:
                self.lhs.pop(self.symbols[j], None)
            else:
                self.lhs[self.symbols[j]] = x
        elif j == len(self.symbols):
            self.rhs = x, self.rhs[1]
        elif j == len(self.symbols) + 1:
            self.rhs = self.rhs[0], x
        else:
            raise KeyError


def gaussian_elimination(symbols: List[str], a: List[Eqn]):
    for e in a:
        e.set_symbol_map(symbols)
    h = 0  # /* Initialization of the pivot row */
    k = 0  # /* Initialization of the pivot column */
    m = len(a)
    n = len(symbols) + 2

    def swap_rows(i: int, j: int):
        a[j], a[i] = a[i], a[j]

    while h < m and k < n - 2:
        # /* Find the k-th pivot: */
        i_max = max(range(h, m), key=lambda i: abs(a[i][k]))
        if a[i_max][k] == 0:
            # /* No pivot in this column, pass to next column */
            k += 1
        else:
            swap_rows(h, i_max)
            # /* Do for all rows below pivot: */
            for i in range(h + 1, m):
                f = a[i][k] / a[h][k]
                # /* Fill with zeros the lower part of pivot column: */
                a[i][k] = 0
                # /* Do for all remaining elements in current row: */
                for j in range(k + 1, n):
                    a[i][j] = a[i][j] - a[h][j] * f
            # /* Increase pivot row and column */
            h += 1
            k += 1


def volcano_solve(fs: io.TextIOWrapper, target_symbols: List[str]) -> List[Tuple[int, int]]:
    eqns: List[Eqn] = []
    symbols: Set[str] = set()
    for line in fs:
        linesplit = line.strip().split()
        name = linesplit[0]
        symbols.add(name)
        if linesplit[2] == "at":
            locsplit = linesplit[3].split(",")
            eqns.append(Eqn({name: 1.0}, (float(locsplit[0]), float(locsplit[1]))))
        elif linesplit[2] == "between":
            x = linesplit[3]
            y = linesplit[5]
            symbols.add(x)
            symbols.add(y)
            eqns.append(Eqn({x: 1.0, y: 1.0, name: -2.0}, (0.0, 0.0)))
        else:
            locsplit = linesplit[2].split(",")
            x = linesplit[4]
            symbols.add(x)
            eqns.append(Eqn({x: -1.0, name: 1.0}, (float(locsplit[0]), float(locsplit[1]))))
    gaussian_elimination(list(symbols), eqns)
    sols: Dict[str, Tuple[float, float]] = {}
    for r in reversed(eqns):
        x_res = r.rhs[0]
        y_res = r.rhs[1]
        solsym = None
        solmul = None
        for sym in r.lhs:
            if sym in sols:
                x_res -= sols[sym][0] * r.get_coeff(sym)
                y_res -= sols[sym][1] * r.get_coeff(sym)
            elif solsym is None:
                solsym = sym
                solmul = r.get_coeff(sym)
            else:
                # Multiple elements in row left, unsolved: row
                continue
        if solsym is not None and solmul is not None:
            sols[solsym] = (x_res / solmul, y_res / solmul)
            if set(target_symbols).issubset(sols.keys()):
                break
    return [(int(sols[x][0]), int(sols[x][1])) for x in target_symbols]


def run(fs: io.TextIOWrapper) -> tuple[str, str]:
    res = volcano_solve(fs, ["SHOVEL", "X"])
    return f"{res[0][0]},{res[0][1]}", f"{res[1][0]},{res[1][1]}"
