from time import time
from heapq import heappush, heappop
from math import prod


class RobotSimulation:
    def __init__(self, data):
        self.n_rows = len(data)
        self.n_cols = len(data[0])
        self.n = self.n_rows * self.n_cols
        self.grid = [v for row in data for v in row]  # flatten grid to 1D
        self.robots = []
        self.shelters = []
        for idx, tile in enumerate(self.grid):
            if tile == "@":
                self.robots.append(idx)
            elif tile == "S":
                self.shelters.append(idx)
        self.shelter_dist = [self.calc_dist(idx) for idx in self.shelters]

    def calc_dist(self, idx_start):
        dist = [1 << 31] * self.n
        dist[idx_start] = 0
        seen = {idx_start}
        bfs = [idx_start]
        for idx in bfs:
            for idx_new in self.neighbours(idx):
                if self.grid[idx_new] == "#" or idx_new in seen:
                    continue
                dist[idx_new] = dist[idx] + 1
                seen.add(idx_new)
                bfs.append(idx_new)
        return dist

    def neighbours(self, idx):
        return [idx - self.n_cols, idx + self.n_cols, idx - 1, idx + 1]

    def solve1(self):
        return sum(dist[idx] for idx, dist in zip(self.robots, self.shelter_dist))

    def _heuristic(self, state):
        return max(dist[idx] for idx, dist in zip(state, self.shelter_dist))

    def _prebuild_adj(self):
        adj = [[] for _ in range(self.n)]
        for idx in range(self.n):
            if self.grid[idx] == "#":
                continue
            for idx_new in self.neighbours(idx):
                adj[idx].append(idx_new if self.grid[idx_new] != "#" else idx)
        return adj

    def solve2(self):
        adj = self._prebuild_adj()
        state = tuple(self.robots)
        h = self._heuristic(state)
        q = [(h, 0, h, state)]
        seen = {state}
        while q:
            _, d, h, state = heappop(q)
            if h == 0:
                return d
            for i in range(4):
                state_next = tuple(adj[idx][i] for idx in state)
                if state_next in seen:
                    continue
                seen.add(state_next)
                d_next = d + 1
                h_next = self._heuristic(state_next)
                heappush(q, (d_next + h_next, d_next, h_next, state_next))
        assert False


time_start = time()
INPUT_FILE = "./year2026/data/day10.txt"
blocks = [block.splitlines() for block in open(INPUT_FILE, "r").read().split("\n\n")]

sim = [RobotSimulation(block) for block in blocks]

ans1 = prod(s.solve1() for s in sim)
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = prod(s.solve2() for s in sim)
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
