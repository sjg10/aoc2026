from __future__ import annotations

import io


class Eqn:
    def __init__(self, lhs: dict[str, float], rhs: tuple[float, float]) -> None:
        self.lhs = lhs
        self.rhs = rhs
        self.symbols: list[str] = []
        self.rev_symbols: dict[str, int] = {}

    @staticmethod
    def set_symbol_maps(eqns: list[Eqn], symbols: list[str]):
        rev_symbols = {x: i for i, x in enumerate(symbols)}
        for e in eqns:
            e.symbols = symbols
            e.rev_symbols = rev_symbols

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

    def subtract(self, a: Eqn, k: int) -> None:
        """
        Subtract enough copies of a from self so that k'th col goes to 0
        """
        if self.symbols[k] in self.lhs:
            f = self[k] / a[k]
            self[k] = 0
            for sym in set(self.lhs).union(a.lhs):
                if self.rev_symbols[sym] > k:
                    new = self.lhs.get(sym, 0) - a.lhs.get(sym, 0) * f
                    if new == 0:
                        self.lhs.pop(sym, None)
                    else:
                        self.lhs[sym] = new
            self.rhs = (self.rhs[0] - a.rhs[0] * f, self.rhs[1] - a.rhs[1] * f)

    def back_sub(self, knowns: dict[str, tuple[float, float]]) -> tuple[str, float, float] | None:
        x_res = self.rhs[0]
        y_res = self.rhs[1]
        solsym = None
        solmul = None
        for sym in self.lhs:
            if sym in knowns:
                x_res -= knowns[sym][0] * self.lhs.get(sym, 0)
                y_res -= knowns[sym][1] * self.lhs.get(sym, 0)
            elif solsym is None:
                solsym = sym
                solmul = self.lhs.get(sym, 0)
            else:
                # Multiple elements in row left, unsolved: row
                return None
        if solsym is not None and solmul is not None:
            return solsym, x_res / solmul, y_res / solmul
        else:
            return None


def gaussian_elimination(rows: list[Eqn], symbols: list[str]):
    Eqn.set_symbol_maps(rows, symbols)
    pivot_row = 0  # /* Initialization of the pivot row */
    pivot_column = 0  # /* Initialization of the pivot column */
    row_cnt = len(rows)
    augmented_col_cnt = 2
    col_cnt = len(symbols) + augmented_col_cnt

    while pivot_row < row_cnt and pivot_column < col_cnt - augmented_col_cnt:
        # Find the next pivot row:
        i_max = max(range(pivot_row, row_cnt), key=lambda i: abs(rows[i][pivot_column]))
        if rows[i_max][pivot_column] == 0:
            # No pivot in this column, pass to next column:
            pivot_column += 1
        else:
            rows[pivot_row], rows[i_max] = rows[i_max], rows[pivot_row]  # swap rows
            # Remove pivot_row from all rows below to force pivot_column to zero in them:
            for i in range(pivot_row + 1, row_cnt):
                rows[i].subtract(rows[pivot_row], pivot_column)
            pivot_row += 1
            pivot_column += 1


def parse_input(fs: io.TextIOWrapper) -> tuple[list[Eqn], set[str]]:
    eqns: list[Eqn] = []
    symbols: set[str] = set()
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
    return eqns, symbols


def volcano_solve(fs: io.TextIOWrapper, target_symbols: list[str]) -> list[tuple[int, int]]:
    eqns, symbols = parse_input(fs)
    symbol_list = sorted(symbols)
    gaussian_elimination(eqns, symbol_list)
    sols: dict[str, tuple[float, float]] = {}
    for e in reversed(eqns):
        res = e.back_sub(sols)
        if res is not None:
            sols[res[0]] = (res[1], res[2])
            if set(target_symbols).issubset(sols.keys()):
                break
    return [(int(sols[x][0]), int(sols[x][1])) for x in target_symbols]


def run(fs: io.TextIOWrapper) -> tuple[str, str]:
    res = volcano_solve(fs, ["SHOVEL", "X"])
    return f"{res[0][0]},{res[0][1]}", f"{res[1][0]},{res[1][1]}"
