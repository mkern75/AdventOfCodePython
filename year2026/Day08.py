from time import time
from bisect import bisect_left


def parse(data):
    pw_seed = data[0].split()[-1]
    pw_start = int(data[1].split()[-1])
    pw_length = int(data[2].split()[-1])
    return pw_seed, pw_start, pw_length


def solve1(pw_seed, pw_start, pw_length):
    step = 0
    current = pw_seed
    while len(current) < pw_start + pw_length:
        step += 1
        current = current + current[step - 1:step - 1 + step][::-1]
    return current[pw_start - 1:pw_start - 1 + pw_length]


def solve2(pw_seed, pw_start, pw_length):
    seq = [len(pw_seed)]
    while seq[-1] < pw_start + pw_length:
        seq += [seq[-1] + len(seq)]

    def find(k):
        while True:
            i = bisect_left(seq, k)
            if i == 0:
                return pw_seed[k - 1]
            seq_prev = seq[i - 1]
            seq_curr = seq[i]
            delta = seq_curr - seq_prev
            offset = k - seq_prev
            k = 2 * delta - offset

    res = []
    for k in range(pw_start, pw_start + pw_length):
        res.append(find(k))
    return "".join(res)


time_start = time()
INPUT_FILE = "./year2026/data/day08.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]

pw_seed, pw_start, pw_length = parse(data)

ans1 = solve1(pw_seed, pw_start, pw_length)
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = solve2(pw_seed, pw_start + 100000000000000, pw_length)
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
