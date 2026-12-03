from time import time

time_start = time()
INPUT_FILE = "./year2026/data/day03.txt"
grid = [list(line.rstrip("\n")) for line in open(INPUT_FILE, "r")]
R, C = len(grid), len(grid[0])


def is_tree(r, c):
    return 0 <= r < R and 0 <= c < C and grid[r][c] == "#"


ans1 = 0
for r1 in range(R - 1):
    for c1 in range(C - 1):
        if not is_tree(r1, c1):
            continue
        for c2 in range(c1 + 1, C):
            if not is_tree(r1, c2):
                continue
            if is_tree(r1 + (c2 - c1), c1) and is_tree(r1 + (c2 - c1), c2):
                ans1 += 1
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = 0
for r1 in range(R):
    for c1 in range(C):
        if not is_tree(r1, c1):
            continue
        for r2 in range(r1 + 1, R):
            for c2 in range(c1 + 1):
                if not is_tree(r2, c2):
                    continue
                if is_tree(r1 - (c2 - c1), c1 + (r2 - r1)) and is_tree(r2 - (c2 - c1), c2 + (r2 - r1)):
                    ans2 += 1
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
