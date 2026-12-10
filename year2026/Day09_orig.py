from time import time
from collections import defaultdict
import sys

sys.setrecursionlimit(20_000)


class Mainboard:
    FACTOR = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, ".": 0, "#": 0}

    def __init__(self, data):
        self.n_rows = len(data)
        self.n_cols = len(data[0])
        self.grid = defaultdict(lambda: "#")
        for r, row in enumerate(data):
            for c, v in enumerate(row):
                self.grid[r, c] = v
        self.target = self.n_rows * self.n_cols - self.count_tiles("#")

    def count_tiles(self, tile):
        res = 0
        for r in range(self.n_rows):
            for c in range(self.n_cols):
                if self.grid[r, c] == tile:
                    res += 1
        return res

    def cost(self):
        res = 0
        for r in range(self.n_rows):
            for c in range(self.n_cols):
                res += Mainboard.FACTOR[self.grid[r, c]] * (1 + r + c * 1000)
        return res

    def possible_tiles(self, r, c):
        if self.grid[r, c] != ".":
            return {self.grid[r, c]}
        res = {"-", "|", "F", "7", "L", "J"}
        if self.grid[r - 1, c] in ["#", "-", "L", "J"]:
            res -= {"|", "L", "J"}
        elif self.grid[r - 1, c] in ["|", "F", "7"]:
            res -= {"-", "F", "7"}
        if self.grid[r + 1, c] in ["#", "-", "F", "7"]:
            res -= {"|", "F", "7"}
        elif self.grid[r + 1, c] in ["|", "L", "J"]:
            res -= {"-", "L", "J"}
        if self.grid[r, c - 1] in ["#", "|", "7", "J"]:
            res -= {"-", "7", "J"}
        elif self.grid[r, c - 1] in ["-", "F", "L"]:
            res -= {"|", "F", "L"}
        if self.grid[r, c + 1] in ["#", "|", "F", "L"]:
            res -= {"-", "F", "L"}
        elif self.grid[r, c + 1] in ["-", "7", "J"]:
            res -= {"|", "7", "J"}
        return res

    def solve1(self):
        progress = True
        while progress:
            progress = False
            for r in range(self.n_rows):
                for c in range(self.n_cols):
                    if self.grid[r, c] == ".":
                        p = self.possible_tiles(r, c)
                        if len(p) == 1:
                            self.grid[r, c] = list(p)[0]
                            progress = True
        return self.cost()

    def solve2(self):
        open_areas = self.find_open_areas()
        candidate_solutions = []
        for area in open_areas:
            sol = []
            self.find_candidate_solutions(area, 0, sol)
            candidate_solutions.append(sol)

        progress = True
        while progress:
            progress = False
            candidate_solutions_new = []
            for sol1 in candidate_solutions:
                sol2 = [s for s in sol1 if self.no_short_cycle(s)]
                if len(sol2) == 1:
                    for (r, c), v in sol2[0].items():
                        self.grid[r, c] = v
                    progress = True
                else:
                    candidate_solutions_new.append(sol2)
            candidate_solutions = candidate_solutions_new

        assert not candidate_solutions
        return self.cost()

    @classmethod
    def neighbours(cls, r, c):
        for rn, cn in [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]:
            yield rn, cn

    def find_open_areas(self):
        areas = []
        seen = set()
        for r in range(self.n_rows):
            for c in range(self.n_cols):
                if self.grid[r, c] != "." or (r, c) in seen:
                    continue
                bfs = [(r, c)]
                seen.add((r, c))
                for rr, cc in bfs:
                    for rn, cn in Mainboard.neighbours(rr, cc):
                        if self.grid[rn, cn] != "." or (rn, cn) in seen:
                            continue
                        bfs.append((rn, cn))
                        seen.add((rn, cn))
                areas.append(bfs)
        return areas

    def find_candidate_solutions(self, open_area, i, solutions):
        if i == len(open_area):
            solutions.append({(r, c): self.grid[r, c] for r, c in open_area})
        else:
            r, c = open_area[i]
            for tile in self.possible_tiles(r, c):
                self.grid[r, c] = tile
                self.find_candidate_solutions(open_area, i + 1, solutions)
                self.grid[r, c] = "."

    def no_short_cycle(self, solution):
        res = True
        for (r, c), v in solution.items():
            self.grid[r, c] = v
        for r, c in solution.keys():
            if not self.follow_path(r, c, set()):
                res = False
                break
        for r, c in solution.keys():
            self.grid[r, c] = "."
        return res

    def follow_path(self, r, c, seen):
        if len(seen) == self.target:
            return True
        if self.grid[r, c] == ".":
            return True
        for rn, cn in self.calc_next_pos(r, c) - seen:
            seen.add((rn, cn))
            res = self.follow_path(rn, cn, seen)
            if res:
                return True
            seen.remove((rn, cn))
        return False

    def calc_next_pos(self, r, c):
        if self.grid[r, c] == "|":
            return {(r - 1, c), (r + 1, c)}
        if self.grid[r, c] == "-":
            return {(r, c - 1), (r, c + 1)}
        if self.grid[r, c] == "L":
            return {(r - 1, c), (r, c + 1)}
        if self.grid[r, c] == "F":
            return {(r + 1, c), (r, c + 1)}
        if self.grid[r, c] == "7":
            return {(r + 1, c), (r, c - 1)}
        if self.grid[r, c] == "J":
            return {(r - 1, c), (r, c - 1)}
        assert False


time_start = time()
INPUT_FILE = "./year2026/data/day09.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]

mainboard = Mainboard(data)

ans1 = mainboard.solve1()
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

ans2 = mainboard.solve2()
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
