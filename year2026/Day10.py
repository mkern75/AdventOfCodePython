from time import time
from heapq import heappush, heappop
from math import prod


class RobotSimulation:
    def __init__(self, data):
        self.n_rows = len(data)
        self.n_cols = len(data[0])
        self.grid = [v for row in data for v in row]  # flatten grid to 1D
        self.robots = []
        self.shelters = []
        for idx in range(self.n_rows * self.n_cols):
            if self.grid[idx] == "@":
                self.robots.append(idx)
            elif self.grid[idx] == "S":
                self.shelters.append(idx)
        self.dist_from_shelters = [self.calc_dist(idx_shelter) for idx_shelter in self.shelters]

    def _rowcol2idx(self, r, c):
        return r * self.n_cols + c

    def _idx2rowcol(self, idx):
        return divmod(idx, self.n_cols)

    def calc_dist(self, idx_start):
        dist = [1 << 31] * (self.n_rows * self.n_cols)
        dist[idx_start] = 0
        seen = {idx_start}
        bfs = [idx_start]
        for idx in bfs:
            for idx_new in self.neighbours(idx):
                if idx_new in seen:
                    continue
                dist[idx_new] = dist[idx] + 1
                seen.add(idx_new)
                bfs.append(idx_new)
        return dist

    def neighbours(self, idx):
        r, c = self._idx2rowcol(idx)
        for idxn in [self._rowcol2idx(r - 1, c), self._rowcol2idx(r + 1, c), self._rowcol2idx(r, c - 1),
                     self._rowcol2idx(r, c + 1)]:
            if self.grid[idxn] != "#":
                yield idxn

    def solve1(self):
        res = 0
        for i, idx_robot in enumerate(self.robots):
            res += self.dist_from_shelters[i][idx_robot]
        return res

    def _heuristic(self, robot_state):
        return max(self.dist_from_shelters[i][idx_robot] for i, idx_robot in enumerate(robot_state))

    def _build_adj(self):
        adj = [[] for _ in range(self.n_rows * self.n_cols)]
        for idx in range(self.n_rows * self.n_cols):
            if self.grid[idx] == "#":
                continue
            r, c = self._idx2rowcol(idx)
            for dr, dc in [(0, -1), (0, +1), (-1, 0), (+1, 0)]:
                idx_new = self._rowcol2idx(r + dr, c + dc)
                adj[idx].append(idx_new if self.grid[idx_new] != "#" else idx)
        return adj

    def solve2(self):
        adj = self._build_adj()  # pre-build adjacency
        state = tuple(self.robots)
        h = self._heuristic(state)
        q = [(h, 0, h, state)]
        closed = set()
        while q:
            _, d, h, state = heappop(q)
            if state in closed:
                continue
            closed.add(state)
            if h == 0:
                return d
            for state_next in [tuple(adj[idx][i] for idx in state) for i in range(4)]:
                if state_next in closed:
                    continue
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