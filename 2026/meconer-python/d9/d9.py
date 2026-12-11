from collections import deque
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d9in.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()


grid = [list(line) for line in lines]

w = len(grid[0])
h = len(grid)


def get_neighbours(r, c):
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


def print_grid():
    for r in range(h):
        s = ""
        for c in range(w):
            s += grid[r][c]
        print(s)
    print()


# Connections and blocks for each neighbour
conn = {
    "F": ({"E", "S"}, {"W", "N"}),
    "7": ({"W", "S"}, {"E", "N"}),
    "J": ({"W", "N"}, {"E", "S"}),
    "L": ({"N", "E"}, {"S", "W"}),
    "-": ({"W", "E"}, {"N", "S"}),
    "|": ({"N", "S"}, {"E", "W"}),
    " ": (set(), {"N", "E", "S", "W"}),
    "#": (set(), {"N", "E", "S", "W"}),
    ".": (set(), set()),
}

print_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    ".": 0,
    "#": 0,
}


def get_open_conn(neighbours):
    if "S" in conn[neighbours[0]][0]:
        return (0, "N")
    if "W" in conn[neighbours[1]][0]:
        return (1, "E")
    if "N" in conn[neighbours[2]][0]:
        return (2, "S")
    if "E" in conn[neighbours[3]][0]:
        return (3, "W")
    return (-1, "")


def get_grid_char(neighbours):
    n_conns_and_blocks = [conn[c] for c in neighbours]
    cn, bn = n_conns_and_blocks[0]
    ce, be = n_conns_and_blocks[1]
    cs, bs = n_conns_and_blocks[2]
    cw, bw = n_conns_and_blocks[3]
    if "S" in bn and "W" in be:
        return "7"
    if "S" in bn and "N" in bs:
        return "-"
    if "S" in bn and "E" in bw:
        return "F"
    if "W" in be and "N" in bs:
        return "J"
    if "W" in be and "E" in bw:
        return "|"
    if "N" in bs and "E" in bw:
        return "L"
    if "S" in cn and "W" in ce:
        return "L"
    if "S" in cn and "N" in cs:
        return "|"
    if "S" in cn and "E" in cw:
        return "J"
    if "W" in ce and "N" in cs:
        return "F"
    if "W" in ce and "E" in cw:
        return "-"
    if "N" in cs and "E" in cw:
        return "7"
    return "."


def get_print_time():
    print_time = 0
    for r in range(h):
        for c in range(w):
            pos_factor = r + 1 + c * 1000
            ch = grid[r][c]
            print_time += pos_factor * print_times[ch]
    return print_time


changed = True
# print_grid()
while changed:
    changed = False
    for r in range(h):
        for c in range(w):
            if grid[r][c] != ".":
                continue
            neighbours = get_neighbours(r, c)
            ch = get_grid_char(neighbours)
            if ch != ".":
                changed = True
            grid[r][c] = get_grid_char(neighbours)
    # print_grid()

print(f"Part 1: {get_print_time()}")

# Part 2. Start filling in traces


def get_must_conn(neighbours):
    cn, bn = conn[neighbours[0]]
    ce, be = conn[neighbours[1]]
    cs, bs = conn[neighbours[2]]
    cw, bw = conn[neighbours[3]]
    if "S" in cn and "W" in ce:
        return "L"
    if "S" in cn and "N" in cs:
        return "|"
    if "S" in cn and "E" in cw:
        return "J"
    if "S" in cn and "E" in bw and "N" in bs:
        return "L"
    if "S" in cn and "N" in bs and "W" in be:
        return "J"
    if "W" in ce and "N" in cs:
        return "F"
    if "W" in ce and "E" in cw:
        return "-"
    if "W" in ce and "S" in bn and "E" in bw:
        return "F"
    if "W" in ce and "S" in bn and "N" in bs:
        return "-"
    if "W" in ce and "E" in bw and "N" in bs:
        return "L"
    if "N" in cs and "E" in cw:
        return "7"
    if "N" in cs and "S" in bn and "W" in be:
        return "7"
    if "N" in cs and "W" in be and "E" in bw:
        return "|"
    if "N" in cs and "S" in bn and "E" in bw:
        return "F"
    if "E" in cw and "S" in bn and "W" in be:
        return "7"
    if "E" in cw and "S" in bn and "N" in bs:
        return "-"
    if "E" in cw and "W" in be and "N" in bs:
        return "J"
    return "."


def get_candidates(neighbours):
    cn, bn = conn[neighbours[0]]
    ce, be = conn[neighbours[1]]
    cs, bs = conn[neighbours[2]]
    cw, bw = conn[neighbours[3]]
    if "S" in cn and "W" in be:
        return ["J", "|"]
    if "S" in cn and "N" in bs:
        return ["J", "L"]
    if "S" in cn and "E" in bw:
        return ["L", "|"]

    if "W" in ce and "S" in bn:
        return ["-", "F"]
    if "W" in ce and "N" in bs:
        return ["-", "L"]
    if "W" in ce and "E" in bw:
        return ["L", "F"]

    if "N" in cs and "E" in bw:
        return ["F", "|"]
    if "N" in cs and "S" in bn:
        return ["F", "7"]
    if "N" in cs and "W" in be:
        return ["7", "|"]

    if "E" in cw and "S" in bn:
        return ["7", "-"]
    if "E" in cw and "W" in be:
        return ["7", "J"]
    if "E" in cw and "N" in bs:
        return ["J", "-"]
    return []


print_grid()

deltas = {
    0: (-1, 0),
    1: (0, 1),
    2: (1, 0),
    3: (0, -1),
}


directions = {
    (-1, 0): "N",
    (0, 1): "E",
    (1, 0): "S",
    (0, -1): "W",
}

dirs_by_num = ["N", "E", "S", "W"]

dir_num_by_char = {"N": 0, "E": 1, "S": 2, "W": 3}


def opposite_dir(dir_no):
    return (dir_no + 2) % 4


def track_trace(start_r: int, start_c: int, start_dir: int) -> tuple[int, int]:
    queue: deque[tuple[int, int, int]] = deque([(start_r, start_c, start_dir)])

    while queue:
        r, c, dir_num = queue.popleft()
        dr, dc = deltas[dir_num]
        nr, nc = r + dr, c + dc
        cell = grid[nr][nc]

        if cell == ".":
            return (nr, nc)

        next_dirs: set[str] = conn[cell][0].copy()
        opp_dir = dirs_by_num[opposite_dir(dir_num)]
        next_dirs.remove(opp_dir)
        next_dir_char = next_dirs.pop()
        next_dir_num = dir_num_by_char[next_dir_char]

        queue.append((nr, nc, next_dir_num))

    raise ValueError("Kunde inte slutföra spårningen")


def is_adjacent(p1, p2):
    r1, c1 = p1
    r2, c2 = p2
    if r1 == r2 and abs(c1 - c2) == 1:
        return True
    return c1 == c2 and abs(r1 - r2) == 1


def get_squeezes(neighbours):
    cn, bn = conn[neighbours[0]]
    ce, be = conn[neighbours[1]]
    cs, bs = conn[neighbours[2]]
    cw, bw = conn[neighbours[3]]
    if "S" in bn and "W" in be:
        return "7"
    if "S" in bn and "N" in bs:
        return "-"
    if "S" in bn and "E" in bw:
        return "F"
    if "W" in be and "N" in bs:
        return "J"
    if "W" in be and "E" in bw:
        return "|"
    if "N" in bs and "E" in bw:
        return "L"
    return "."


def check_integrity():
    for r in range(h):
        for c in range(w):
            ch = grid[r][c]
            cons = conn[ch][0]
            neighbours = get_neighbours(r, c)
            for con in cons:
                # North
                if "N" in con and "S" in conn[neighbours[0]][1]:
                    print(f"Err at {r}, {c} N {ch} and S {neighbours[0]}")
                # East
                if "E" in con and "W" in conn[neighbours[1]][1]:
                    print(f"Err at {r}, {c} E {ch} and W {neighbours[1]}")
                # South
                if "S" in con and "N" in conn[neighbours[2]][1]:
                    print(f"Err at {r}, {c} S {ch} and N {neighbours[2]}")
                # West
                if "W" in con and "E" in conn[neighbours[3]][1]:
                    print(f"Err at {r}, {c} W {ch} and E {neighbours[0]}")


changed = True
while changed:
    changed = False
    undecided_count = 0
    for r in range(h):
        for c in range(w):
            if c == 117 and r == 138 and not changed:
                print("Here")
            # print_grid()
            # check_integrity()
            chrc = grid[r][c]
            if chrc != ".":
                continue
            undecided_count += 1
            neighbours = get_neighbours(r, c)
            ch = get_must_conn(neighbours)
            if ch != ".":
                grid[r][c] = ch
                changed = True
                continue
            ch = get_squeezes(neighbours)
            if ch != ".":
                grid[r][c] = ch
                changed = True
                continue
            cands = get_candidates(neighbours)
            if cands == []:
                continue
            dec_connection = get_open_conn(neighbours)

            lp = track_trace(r, c, dec_connection[0])
            if is_adjacent(lp, (r, c)):
                # Traces to a neighbour so we can decide which trace we should use
                dir_to_lp = (lp[0] - r, lp[1] - c)
                dir_to_lp = directions[dir_to_lp]
                for cand in cands:
                    con = conn[cand][0]
                    if dir_to_lp in con:
                        continue
                    grid[r][c] = cand
                    changed = True
    print(undecided_count)
    print_grid()
print(get_print_time())


# 8485049296 too low
