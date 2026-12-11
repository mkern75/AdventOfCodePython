from time import time
from functools import cache

INF = 1 << 100

time_start = time()
INPUT_FILE = "./year2026/data/day11.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]
prog = [op.split() for op in data]


def execute(acc):
    for op in prog:
        if len(op) == 9 and op[7] == ">" and acc <= int(op[8]):
            continue
        if len(op) == 9 and op[7] == "<" and acc >= int(op[8]):
            continue
        if op[3] == "+":
            acc += int(op[4])
        if op[3] == "-":
            acc = int(op[2]) - acc
    return acc


ans1 = execute(2026)
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")


def transform(i, mn, mx):
    if prog[i][3] == "+":
        return mn + int(prog[i][4]), mx + int(prog[i][4])
    else:
        return int(prog[i][2]) - mx, int(prog[i][2]) - mn


@cache
def solve2(i, mn, mx):
    if mn > mx:
        return 0

    if i == len(prog):
        return 1 if mn <= 2026 <= mx else 0

    if len(prog[i]) == 5:
        return solve2(i + 1, *transform(i, mn, mx))

    k = int(prog[i][8])
    if prog[i][7] == ">":
        if mn > k:
            return solve2(i + 1, *transform(i, mn, mx))
        elif k >= mx:
            return solve2(i + 1, mn, mx)
        else:
            return solve2(i + 1, mn, k) + solve2(i + 1, *transform(i, k + 1, mx))
    else:
        if mx < k:
            return solve2(i + 1, *transform(i, mn, mx))
        elif k <= mn:
            return solve2(i + 1, mn, mx)
        else:
            return solve2(i + 1, *transform(i, mn, k - 1)) + solve2(i + 1, k, mx)


ans2 = solve2(0, -INF, INF)
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
