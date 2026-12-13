from collections import deque
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d10in.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()

grids = []
grid = []
for line in lines:
    if len(line) == 0:
        grids.append(grid.copy())
        grid = []
        continue
    grid.append(list(line))

grids.append(grid.copy())


def get_size(grid):
    w = len(grid[0])
    h = len(grid)
    return h, w


def get_neighbours(grid, r, c):
    h, w = get_size(grid)
    neighbours = []
    for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
        ri = r + dr
        if ri < 0 or ri >= h:
            neighbours.append(" ")
            continue
        ci = c + dc
        if ci < 0 or ci >= w:
            neighbours.append(" ")
            continue
        neighbours.append(grid[ri][ci])
    return neighbours


def print_grid(grid):
    h, w = get_size(grid)
    for r in range(h):
        s = ""
        for c in range(w):
            s += grid[r][c]
        print(s)
    print()


def find_robots(grid):
    robots = set()
    h, w = get_size(grid)
    for r in range(h):
        for c in range(w):
            if grid[r][c] == "@":
                robots.add((r, c))
    return robots


def get_neighbour_poss(r, c, h, w):
    return [
        (r + dr, c + dc)
        for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]
        if r + dr >= 0 and r + dr < h and c + dc >= 0 and c + dc < w
    ]


def find_path_to_shelter(grid, robot):
    r, c = robot
    h, w = get_size(grid)

    cands = [
        (1, (r, c)) for r, c in get_neighbour_poss(r, c, h, w) if grid[r][c] == "."
    ]
    seen = {(r, c)}
    queue = deque(cands)
    while queue:
        dist, (rp, cp) = queue.popleft()
        if (rp, cp) in seen:
            continue
        seen.add((rp, cp))
        if grid[rp][cp] == "S":
            return dist
        new_cands = [
            (dist + 1, (r, c))
            for r, c in get_neighbour_poss(rp, cp, h, w)
            if grid[r][c] != "#"
        ]
        queue.extend(new_cands)
    return -1


def find_path(grid):
    robots = find_robots(grid)
    dist = 0
    for robot in robots:
        dist += find_path_to_shelter(grid, robot)
        print(dist)
    return dist


p1_res = 1
for g in grids:
    # print_grid(g)
    p1_res *= find_path(g)

print(f"Res part1: {p1_res}")
