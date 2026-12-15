import heapq
import sys
import termios
import time
import tty
from collections import deque
from collections.abc import Iterable
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d10in.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()

DELTAS = {"U": (-1, 0), "R": (0, 1), "D": (1, 0), "L": (0, -1)}
Coord = tuple[int, int]


class Grid:
    walk_paths: set[Coord]
    height: int
    width: int
    robots: list[Coord]
    shelters: tuple[Coord, ...]
    shelter_distances: dict[Coord, int]
    possible_moves: dict[Coord, list[str]]

    def __init__(self, lines: list[str]):
        self.height = len(lines)
        self.walk_paths = set()
        self.robots = []

        shelters = set()

        for r, line in enumerate(lines):
            self.width = len(line)
            for c, chr in enumerate(line):
                match chr:
                    case ".":
                        self.walk_paths.add((r, c))
                    case "@":
                        self.robots.append((r, c))
                        self.walk_paths.add((r, c))
                    case "S":
                        shelters.add((r, c))
                        self.walk_paths.add((r, c))
        self.shelters = tuple(sorted(shelters))
        self.init_shelter_distances()
        self.init_possible_moves()

    def print_grid(self, robots):
        for r in range(self.height):
            s = ""
            for c in range(self.width):
                chr = "#"
                if (r, c) in self.walk_paths:
                    chr = "."
                if (r, c) in self.shelters:
                    chr = "S"
                if (r, c) in robots:
                    chr = "@"

                s += chr
            print(s)
        print()

    def do_command(
        self, command: str, robot_state: Iterable[Coord]
    ) -> frozenset[Coord]:
        dr, dc = DELTAS[command]
        new_robots = []
        for robot in robot_state:
            r, c = robot
            new_pos = (r + dr, c + dc)
            if new_pos not in self.walk_paths:
                new_pos = (r, c)
            new_robots.append(new_pos)
        return frozenset(new_robots)

    def all_on_shelters(self, robots: frozenset[Coord]) -> bool:
        return all(shelter in robots for shelter in self.shelters)

    def man_dist_to_shelter(self, robots):
        max_dist = 0
        ordered_robots = sorted(robots)
        for idx, robot in enumerate(ordered_robots):
            max_dist = max(max_dist, self.shelter_distances[robot])
        return max_dist

    def init_shelter_distances(self):
        dists: dict[Coord, int] = {}
        for shelter in self.shelters:
            rs, cs = shelter
            dists[(rs, cs)] = 0
            visited = {(rs, cs)}
            neighbour_deltas = [(-1, 0), (0, 1), (1, 0), (0, -1)]
            neighbours = [(1, (rs + dr, cs + dc)) for dr, dc in neighbour_deltas]
            q = deque(neighbours)
            while q:
                dist, pos = q.popleft()
                if pos not in self.walk_paths:
                    continue
                if pos in visited:
                    continue
                visited.add(pos)
                dists[pos] = dist
                for delta in neighbour_deltas:
                    q.append((dist + 1, (pos[0] + delta[0], pos[1] + delta[1])))
        self.shelter_distances = dists

    def init_possible_moves(self):
        possible_moves: dict[Coord, list[str]] = {}

        for r in range(self.height):
            for c in range(self.width):
                if (r, c) not in self.walk_paths:
                    continue

                moves = []
                for dir, (dr, dc) in DELTAS.items():
                    dpos = r + dr, c + dc
                    if dpos in self.walk_paths:
                        moves.append(dir)
                possible_moves[(r, c)] = moves
        self.possible_moves = possible_moves


grids: list[Grid] = []
group_lines: list[str] = []
for line in lines:
    if len(line) == 0:
        grids.append(Grid(group_lines))
        group_lines = []
        continue
    group_lines.append(line)

grids.append(Grid(group_lines))


def find_path_A_star(grid: Grid) -> tuple[int, str]:
    start_state = frozenset(grid.robots)
    best_g: dict[frozenset[Coord], int] = {start_state: 0}
    pq: list[tuple[int, int, str, frozenset[Coord]]] = []
    h_start = grid.man_dist_to_shelter(start_state)
    heapq.heappush(pq, (h_start, 0, "", start_state))
    last_dist = 0
    while pq:
        _, dist, comm_str, state = heapq.heappop(pq)
        bg = best_g[state]
        if dist > bg:
            continue

        if dist > last_dist:
            print(f"Dist: {dist} ql: {len(pq)}")
            last_dist = dist
        for command in DELTAS:
            new_state = frozenset(grid.do_command(command, state))
            next_dist = dist + 1
            next_str = comm_str + command
            if grid.all_on_shelters(new_state):
                return next_dist, comm_str

            if next_dist < best_g.get(new_state, next_dist + 1):
                best_g[new_state] = next_dist
                f = next_dist + grid.man_dist_to_shelter(new_state)
                heapq.heappush(pq, (f, next_dist, next_str, new_state))

    raise ValueError("Kan inte hitta målet")


def read_key() -> str:
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        return sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


def show_anim(grid, commands):
    robots = grid.robots
    for command in commands:
        new_robots = grid.do_command(command, robots)
        grid.print_grid(new_robots)
        robots = new_robots
        time.sleep(0.10)


p2_res = 1
for grid in grids:
    min_instr_len, comm_str = find_path_A_star(grid)
    p2_res *= min_instr_len
    print(min_instr_len)
    print(comm_str)
    show_anim(grid, comm_str)
print(f"Part 2: {p2_res}")
