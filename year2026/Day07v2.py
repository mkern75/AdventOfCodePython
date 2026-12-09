from time import time


def parse(data):
    xy, move, between = {}, {}, []
    for line in data:
        p = line.split()
        if p[2] == "at":
            xy[p[0]] = tuple(map(int, p[3].split(",")))
        elif p[3] == "from":
            dx, dy = map(int, p[2].split(","))
            move[p[4], p[0]] = (dx, dy)
            move[p[0], p[4]] = (-dx, -dy)
        elif p[2] == "between":
            between.append((p[3], p[0], p[5]))
            between.append((p[5], p[0], p[3]))
    return xy, move, between


def solve(data):
    xy, move, between = parse(data)

    for a1, m1, b1 in between:
        for a2, m2, b2 in between:
            if a1 == a2 and b1 == b2 and m1 != m2:
                move[m1, m2] = (0, 0)
            if a1 == a2 and m1 == m2 and b1 != b2:
                move[b1, b2] = (0, 0)
            if (a1, a2) in move and (b1, b2) in move and move[a1, a2] == move[b1, b2]:
                move[m1, m2] = move[a1, a2]

    prev_cnt = -1
    while len(xy) > prev_cnt:
        prev_cnt = len(xy)
        for a, b in move:
            if a in xy and b not in xy:
                xy[b] = (xy[a][0] + move[a, b][0], xy[a][1] + move[a, b][1])
        for a, m, b in between:
            if a in xy and b in xy and m not in xy:
                xy[m] = ((xy[a][0] + xy[b][0]) // 2, (xy[a][1] + xy[b][1]) // 2)
            if a in xy and m in xy and b not in xy:
                xy[b] = (2 * xy[m][0] - xy[a][0], 2 * xy[m][1] - xy[a][1])

    return xy


time_start = time()
INPUT_FILE = "./year2026/data/day07.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]

xy = solve(data)
ans1 = f"{xy['SHOVEL'][0]},{xy['SHOVEL'][1]}"
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = f"{xy['X'][0]},{xy['X'][1]}"
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
