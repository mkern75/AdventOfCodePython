from time import time
from collections import Counter
from math import prod

time_start = time()
INPUT_FILE = "./year2026/data/day01.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]

cnt = Counter(int(line) for line in data)
ans1 = prod(x[0] for x in cnt.most_common()[:3])
ans2 = prod(x[0] for x in cnt.most_common()[-3:])

print(f"part 1: {ans1}")
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
