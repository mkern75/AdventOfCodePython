from time import time
from collections import Counter

time_start = time()
INPUT_FILE = "./year2026/data/day02.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]

program = data[0]
waypoints = "roygbv"
idx = {c: i for i, c in enumerate(waypoints)}

ans1 = 0
i_curr = idx["r"]
for c in program:
    i_next = idx[c]
    ans1 += i_next - i_curr if i_next > i_curr else 6 + i_next - i_curr
    i_curr = i_next
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = 0
cnt = Counter(program)
curr = "r"
for _ in range(len(program)):
    i_curr = idx[curr]
    for d in range(6, 0, -1):
        i_next = (i_curr - d) % 6
        nxt = waypoints[i_next]
        if cnt[nxt] > 0:
            ans2 += d
            cnt[nxt] -= 1
            curr = nxt
            break
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
