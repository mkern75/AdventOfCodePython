from time import time

time_start = time()
INPUT_FILE = "./year2026/data/day04.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]


def check(barcode, k):
    for i in range(k):
        colours = set()
        for j in range(i, len(barcode), k):
            if barcode[j] != "?":
                colours.add(barcode[j])
                if len(colours) > 1:
                    return False
    return True


def solve(barcode):
    n = len(barcode)
    for k in range(1, n):
        if check(barcode, k):
            return k
    return n


ans1 = sum(solve(s) for s in data)
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = solve("".join(data))
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
