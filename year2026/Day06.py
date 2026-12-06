from time import time
from collections import defaultdict
from math import isqrt
from itertools import permutations


def parse(data):
    graph = defaultdict(list)
    for line in data:
        left, right = line.split("-")
        u = int(left)
        for v in list(map(int, right.split(","))):
            graph[u].append(v)
            graph[v].append(u)
    return graph


# dist[d]: set of nodes that have distance d from start
def calc_distance_sets(start, graph):
    dist = defaultdict(set)
    dist[0].add(start)
    seen = {start}
    bfs = [(start, 0)]
    for u, d in bfs:
        for v in graph[u]:
            if v not in seen:
                dist[d + 1].add(v)
                bfs.append((v, d + 1))
                seen.add(v)
    return dist


def manhattan(r1, c1, r2, c2):
    return abs(r1 - r2) + abs(c1 - c2)


def solve1(graph):
    n = isqrt(len(graph))  # square length
    corners = [v for v, adj in graph.items() if len(adj) == 2]  # only corners have exactly 2 adjacent nodes
    dist = {c: calc_distance_sets(c, graph) for c in corners}
    res = dist[corners[0]][n - 1] & dist[corners[1]][n - 1] & dist[corners[2]][n - 1] & dist[corners[3]][n - 1]
    return list(res)[0]


def build_coordinates(n, corners, corner_dist_sets):
    coord = {}
    for r in range(n):
        for c in range(n):
            candidates = corner_dist_sets[corners[0]][manhattan(r, c, 0, 0)] & \
                         corner_dist_sets[corners[1]][manhattan(r, c, 0, n - 1)] & \
                         corner_dist_sets[corners[2]][manhattan(r, c, n - 1, 0)] & \
                         corner_dist_sets[corners[3]][manhattan(r, c, n - 1, n - 1)]
            if len(candidates) != 1:
                return {}
            coord[list(candidates)[0]] = (r, c)
    return coord


def solve2(graph, target, coord_known):
    n = isqrt(len(graph))
    corners = [v for v, adj in graph.items() if len(adj) == 2]
    dist = {c: calc_distance_sets(c, graph) for c in corners}

    # check permutations of corners with p[0]: NW, p[1]: NE, p[2]: SW and p[3]: SE
    for p in permutations(corners):
        if p[1] not in dist[p[0]][n - 1] or p[2] not in dist[p[0]][n - 1]:
            continue
        coord = build_coordinates(n, p, dist)  # coordinates with NW = (0, 0)
        if not coord:
            continue
        row_offset = {coord_known[v][0] - coord[v][0] for v in coord_known.keys()}
        col_offset = {coord_known[v][1] - coord[v][1] for v in coord_known.keys()}
        if len(row_offset) != 1 or len(col_offset) != 1:
            continue
        return coord[target][0] + list(row_offset)[0], coord[target][1] + list(col_offset)[0]
    assert False


time_start = time()
INPUT_FILE = "./year2026/data/day06.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]
graph = parse(data)

ans1 = solve1(graph)
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = solve2(graph, 2026, {1: (47, 30), 2: (29, 59), 3: (56, 35)})
print(f"part 2: {ans2[0]},{ans2[1]}  ({time() - time_start:.3f}s)")
