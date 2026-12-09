from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d9ex.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()


grid = [list(line) for line in lines]

w = len(grid[0])
h = len(grid)


def get_neighbours(r,c):
    neighbours = []
    for dr,dc in [(-1,0),(0,1),(1,0),(0,-1)]:
        ri = r + dr
        if ri <0 or ri>=h:
            neighbours.append(None)
            continue
        ci = c + dc
        if ci < 0 or ci >= w:
            neighbours.append(None)
            continue
        neighbours.append(grid[ri][ci])
    return neighbours

def print_grid():
    for r in range(h):
        s=""
        for c in range(w):
            s+=grid[r][c]
        print(s)
    print()
print_grid()
changed = True
while changed:
    changed = False
    for r in range(h):
        for c in range(w):
            if grid[r][c] != ".":
                continue
            neighbours = get_neighbours(r,c)
            match neighbours:
                case [None|"J"|"#"|"-"|"L",".",".",None|"|"|"7" | "J"]:
                    grid[r][c] = "F"
                    changed = True
                case [None,None,".","."]:
                    grid[r][c] = "7"
                    changed = True
                case [".",None,None,"."]:
                    grid[r][c] = "J"
                    changed = True
                case [".",".",None,None]:
                    grid[r][c] = "L"                    
                    changed = True
    print_grid()