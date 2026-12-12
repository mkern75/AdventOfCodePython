from time import time
from collections import defaultdict
from heapq import heappush, heappop

INF = 1 << 63

time_start = time()
INPUT_FILE = "./year2026/data/day12.txt"
blocks = [block.splitlines() for block in open(INPUT_FILE, "r").read().split("\n\n\n")]

sz = 0
ids = []
rec_grids = {}
mun_grids = {}
for block in blocks:
    sz = (len(block) - 3) // 2
    id = block[0][6]
    ids.append(id)
    rec_grids[id] = [block[i] for i in range(2, 2 + sz)]
    mun_grids[id] = [block[i] for i in range(3 + sz, 3 + sz + sz)]
hf = sz // 2
west = (hf, 0)
east = (hf, sz - 1)
north = (0, hf)
south = (sz - 1, hf)


# BFS for the mundane grids
def bfs(grid, r_start, c_start):
    dist = defaultdict(lambda: INF)
    dist[r_start, c_start] = 0
    todo = [(r_start, c_start)]
    for r, c in todo:
        for rn, cn in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]:
            if rn < 0 or sz <= rn or cn < 0 or sz <= cn:
                continue
            if grid[rn][cn] == "#" or dist[rn, cn] <= dist[r, c] + 1:
                continue
            dist[rn, cn] = dist[r, c] + 1
            todo.append((rn, cn))
    return dist


# initialise current distances with distances from mundane grids
dist_curr = defaultdict(lambda: INF)
for id in ids:
    dist_west = bfs(mun_grids[id], *west)
    dist_east = bfs(mun_grids[id], *east)
    dist_north = bfs(mun_grids[id], *north)
    dist_curr[id, "wn"] = dist_west[north]
    dist_curr[id, "we"] = dist_west[east]
    dist_curr[id, "ws"] = dist_west[south]
    dist_curr[id, "en"] = dist_east[north]
    dist_curr[id, "es"] = dist_east[south]
    dist_curr[id, "ns"] = dist_north[south]


# Dijkstra for recursive grids
def dijkstra(graph, start):
    dist = defaultdict(lambda: INF)
    dist[start] = 0
    queue = [(0, start)]
    while queue:
        d, v = heappop(queue)
        if d == dist[v]:
            for u, w in graph[v]:
                if d + w < dist[u]:
                    dist[u] = d + w
                    heappush(queue, (d + w, u))
    return dist


def add_edge(graph, node1, node2, weight):
    graph[node1].append((node2, weight))
    graph[node2].append((node1, weight))


def recurse(id):
    g = defaultdict(list)  # graph / adjacency
    for r in range(sz):
        for c in range(sz):
            add_edge(g, (r, c, "w"), (r, c, "n"), dist_curr[rec_grids[id][r][c], "wn"])
            add_edge(g, (r, c, "w"), (r, c, "e"), dist_curr[rec_grids[id][r][c], "we"])
            add_edge(g, (r, c, "w"), (r, c, "s"), dist_curr[rec_grids[id][r][c], "ws"])
            add_edge(g, (r, c, "e"), (r, c, "n"), dist_curr[rec_grids[id][r][c], "en"])
            add_edge(g, (r, c, "e"), (r, c, "s"), dist_curr[rec_grids[id][r][c], "es"])
            add_edge(g, (r, c, "n"), (r, c, "s"), dist_curr[rec_grids[id][r][c], "ns"])
            if c + 1 < sz:
                add_edge(g, (r, c, "e"), (r, c + 1, "w"), 1)
            if r + 1 < sz:
                add_edge(g, (r, c, "s"), (r + 1, c, "n"), 1)
    dist_west = dijkstra(g, (*west, "w"))
    dist_east = dijkstra(g, (*east, "e"))
    dist_north = dijkstra(g, (*north, "n"))
    dist = defaultdict(lambda: INF)
    dist[id, "we"] = min(dist_west[(*east, "e")], INF)
    dist[id, "wn"] = min(dist_west[(*north, "n")], INF)
    dist[id, "ws"] = min(dist_west[(*south, "s")], INF)
    dist[id, "en"] = min(dist_east[(*north, "n")], INF)
    dist[id, "es"] = min(dist_east[(*south, "s")], INF)
    dist[id, "ns"] = min(dist_north[(*south, "s")], INF)
    return dist


def recure_all():
    dist = defaultdict(lambda: INF)
    for id in ids:
        dist |= recurse(id)
    return dist


for _ in range(1 + 8):
    dist_curr = recure_all()
ans1 = dist_curr["T", "we"]
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")
