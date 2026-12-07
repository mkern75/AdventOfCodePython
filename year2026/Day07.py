from time import time
from collections import defaultdict


def parse(data):
    coord = {}
    move = defaultdict(list)
    between = defaultdict(list)
    end = defaultdict(list)
    for line in data:
        p = line.split()
        if p[2] == "at":
            coord[p[0]] = tuple(map(int, p[3].split(",")))
        elif p[3] == "from":
            dx, dy = map(int, p[2].split(","))
            move[p[4]].append((dx, dy, p[0]))
            move[p[0]].append((-dx, -dy, p[4]))
        elif p[2] == "between":
            between[p[0]].append((p[3], p[5]))
            between[p[0]].append((p[5], p[3]))
            end[p[3]].append((p[0], p[5]))
            end[p[5]].append((p[0], p[3]))
        else:
            assert False
    return coord, move, between, end


def solve(data):
    coord, move, between, end = parse(data)

    progress = True
    while progress:
        progress = False

        # move
        for loc_from in move.keys():
            if loc_from not in coord:
                continue
            for dx, dy, loc_to in move[loc_from]:
                if loc_to in coord:
                    continue
                x_from, y_from = coord[loc_from]
                coord[loc_to] = (x_from + dx, y_from + dy)
                progress = True

        # calculate in-between location from end locations
        for loc_middle in between.keys():
            if loc_middle in coord:
                continue
            for loc1, loc2 in between[loc_middle]:
                if loc1 not in coord or loc2 not in coord:
                    continue
                x1, y1 = coord[loc1]
                x2, y2 = coord[loc2]
                coord[loc_middle] = ((x1 + x2) // 2, (y1 + y2) // 2)
                progress = True

        # calculate end location from other end location and in-between location
        for loc1 in end.keys():
            if loc1 in coord:
                continue
            for loc_middle, loc2 in end[loc1]:
                if loc_middle not in coord or loc2 not in coord:
                    continue
                x1, y1 = coord[loc_middle]
                x2, y2 = coord[loc2]
                coord[loc1] = (x1 + (x1 - x2), y1 + (y1 - y2))
                progress = True

        # "parallelogram"
        for loc_middle_a in between.keys():
            if loc_middle_a not in coord:
                continue
            for loc1_a, loc2_a in between[loc_middle_a]:
                for dx1, dy1, loc1_b in move[loc1_a]:
                    for dx2, dy2, loc2_b in move[loc2_a]:
                        if dx1 != dx2 or dy1 != dy2:
                            continue
                        for loc_middle_b, x in end[loc1_b]:
                            if x != loc2_b:
                                continue
                            if loc_middle_b in coord:
                                continue
                            x, y = coord[loc_middle_a]
                            coord[loc_middle_b] = (x + dx1, y + dy1)
                            progress = True

        # same "in-between" -> determine middle point
        for lst in end.values():
            for i in range(len(lst)):
                loc1_middle, loc1_end = lst[i]
                for j in range(len(lst)):
                    loc2_middle, loc2_end = lst[j]
                    if loc1_end != loc2_end:
                        continue
                    if loc1_middle == loc2_middle:
                        continue
                    if loc1_middle not in coord or loc2_middle in coord:
                        continue
                    coord[loc2_middle] = coord[loc1_middle]
                    progress = True

        # same "in-between" -> determine end point
        for lst in end.values():
            for i in range(len(lst)):
                loc1_middle, loc1_end = lst[i]
                for j in range(len(lst)):
                    loc2_middle, loc2_end = lst[j]
                    if loc1_middle != loc2_middle:
                        continue
                    if loc1_end == loc2_end:
                        continue
                    if loc1_end not in coord or loc2_end in coord:
                        continue
                    coord[loc2_end] = coord[loc1_end]
                    progress = True

    return coord


time_start = time()
INPUT_FILE = "./year2026/data/day07.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]

coord = solve(data)
ans1 = f"{coord['SHOVEL'][0]},{coord['SHOVEL'][1]}"
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = f"{coord['X'][0]},{coord['X'][1]}"
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
