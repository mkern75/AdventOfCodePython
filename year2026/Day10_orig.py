from time import time
from heapq import heappush, heappop
from math import prod

INF = 1 << 31


def parse(data):
    R, C = len(data), len(data[0])
    grid = data
    robots, shelters = [], []
    for r in range(R):
        for c in range(C):
            if grid[r][c] == "@":
                robots.append((r, c))
            elif grid[r][c] == "S":
                shelters.append((r, c))
    return grid, R, C, robots, shelters


def neighbours4(r, c, n_rows, n_cols):
    for rn, cn in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]:
        if 0 <= rn < n_rows and 0 <= cn < n_cols:
            yield rn, cn


def neighbour_states(robot_state, grid):
    for dr, dc in [(0, -1), (0, +1), (-1, 0), (+1, 0)]:
        robot_state_new = []
        for r_robot, c_robot in robot_state:
            if grid[r_robot + dr][c_robot + dc] == "#":  # can't move there
                robot_state_new.append((r_robot, c_robot))
            else:
                robot_state_new.append((r_robot + dr, c_robot + dc))
        yield tuple(robot_state_new)


def calc_dist(r_start, c_start, grid, R, C):
    dist = [[INF] * C for _ in range(R)]
    dist[r_start][c_start] = 0
    seen = {(r_start, c_start)}
    bfs = [(r_start, c_start)]
    for r, c in bfs:
        for rn, cn in neighbours4(r, c, R, C):
            if grid[rn][cn] == "#" or (rn, cn) in seen:
                continue
            dist[rn][cn] = dist[r][c] + 1
            seen.add((rn, cn))
            bfs.append((rn, cn))
    return dist


def solve1(data):
    grid, R, C, robots, shelters = parse(data)
    res = 0
    for (r_robot, c_robot), (r_shelter, c_shelter) in zip(robots, shelters):
        dist = calc_dist(r_shelter, c_shelter, grid, R, C)
        res += dist[r_robot][c_robot]
    return res


def heuristic(robot_state, dist_from_shelters):
    res = 0
    for (r_robot, c_robot), dist in zip(robot_state, dist_from_shelters):
        res = max(res, dist[r_robot][c_robot])
    return res


def solve2(data):
    grid, R, C, robots, shelters = parse(data)

    dist_from_shelters = []
    for r_shelter, c_shelter in shelters:
        dist_from_shelters.append(calc_dist(r_shelter, c_shelter, grid, R, C))

    robot_state = tuple(robots)
    h = heuristic(robot_state, dist_from_shelters)
    q = [(0 + h, 0, h, robot_state)]
    closed = set()
    while q:
        _, d, h, robot_state = heappop(q)
        if robot_state in closed:
            continue
        closed.add(robot_state)
        if h == 0:
            return d
        for robot_state_next in neighbour_states(robot_state, grid):
            if robot_state_next in closed:
                continue
            d_next = d + 1
            h_next = heuristic(robot_state_next, dist_from_shelters)
            heappush(q, (d_next + h_next, d_next, h_next, robot_state_next))
    assert False


time_start = time()
INPUT_FILE = "./year2026/data/day10.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]
blocks = [block.splitlines() for block in open(INPUT_FILE, "r").read().split("\n\n")]

ans1 = prod(solve1(block) for block in blocks)
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = prod(solve2(block) for block in blocks)
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
