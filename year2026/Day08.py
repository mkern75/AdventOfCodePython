from time import time

INF = 1 << 63


def parse(data):
    seed = data[0].split()[-1]
    start = int(data[1].split()[-1])
    length = int(data[2].split()[-1])
    return seed, start, length


def f(length, steps):
    return length + steps * (steps + 1) // 2


def solve(seed, start, length):
    res = []
    for k in range(start, start + length):
        while k > len(seed):
            lo, hi = 0, INF
            while lo + 1 < hi:
                mid = (lo + hi) // 2
                if f(len(seed), mid) < k:
                    lo = mid
                else:
                    hi = mid
            k = 2 * (lo + 1) - k + f(len(seed), lo)
        res.append(seed[k - 1])
    return "".join(res)


time_start = time()
INPUT_FILE = "./year2026/data/day08.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]

seed, start, length = parse(data)

ans1 = solve(seed, start, length)
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = solve(seed, start + 100000000000000, length)
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
