from time import time

INF = 1 << 31

time_start = time()
INPUT_FILE = "./year2026/data/day05.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]

ops = [p[1:-1] for p in data[0].split()]


def press_button(x: int, op: str, digit_limit: int = INF) -> int:
    if op.isdigit():
        res = int(str(x) + op)
    elif "*" in op:
        res = x * int(op[1:])
    elif "/" in op:
        res = x // int(op[1:])
    elif "->" in op:
        res = int(str(x).replace(op[0], op[-1]))
    elif op == "oct":
        res = int(oct(x)[2:])
    elif op == "bksp":
        res = x // 10
    else:
        assert False, f"operation {op} not recognised"
    return res if len(str(res)) <= digit_limit else x


def solve(press_limit, digit_limit):
    press = 0
    vals = {0}
    vals_new = {0}
    while press < press_limit and vals_new:
        press += 1
        vals_new = {press_button(x, op, digit_limit) for x in vals_new for op in ops} - vals
        vals |= vals_new
    return sum(int(x) for x in vals)


ans1 = solve(3, INF)
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = solve(INF, 4)
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
