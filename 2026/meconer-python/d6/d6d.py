from collections import defaultdict, deque
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d6in.txt"

input = input_file.read_text(encoding="utf-8").splitlines()

nodes = defaultdict(set[int])
for line in input:
    p1, p2s = line.split("-")
    p1 = int(p1)
    p2l = [int(p2) for p2 in p2s.split(",")]
    for p2 in p2l:
        nodes[p1].add(p2)
        nodes[p2].add(p1)

print(len(nodes))

node_dist_cache = {}


def find_dist(nodes, n1, n2):
    if (n1, n2) in node_dist_cache:
        return node_dist_cache[(n1, n2)]
    q: deque[tuple[int, int]] = deque([(0, n1)])
    visited = set()
    while q:
        dist, node = q.popleft()
        if node in visited:
            continue
        visited.add(node)
        if n2 == node:
            node_dist_cache[(n1, n2)] = dist
            node_dist_cache[(n2, n1)] = dist
            return dist

        neighbours = nodes[node]
        for node in neighbours:
            q.append((dist + 1, node))
    print("Not found")
    return 0


corners = set()
node_edges = set()
for node_id, edges in nodes.items():
    if len(edges) == 2:
        corners.add(node_id)
    if len(edges) == 3:
        node_edges.add(node_id)


def build_edge(start_node, first_edge):
    edge = [start_node]
    last_node = start_node
    curr_node = first_edge
    while curr_node not in corners:
        edge.append(curr_node)
        for next in nodes[curr_node]:
            if next == last_node:
                continue
            if next in node_edges or next in corners:
                last_node = curr_node
                curr_node = next
                break
    edge.append(curr_node)  # Add last node which is a corner
    return edge


# Set first corner to top left
top_left = next(iter(corners))

print(nodes[top_left])

top_edge, left_edge = (
    build_edge(top_left, start) for start in nodes[top_left]
)  # Builds two edges from one corners two connections

grid = {}
for x, node in enumerate(top_edge):
    grid[x, 0] = node
for y, node in enumerate(left_edge):
    grid[0, y] = node

grid_size = len(left_edge)
assert grid_size == len(top_edge)
for y in range(1, len(left_edge)):
    for x in range(1, len(top_edge)):
        left = grid[x - 1, y]  # Node to the left
        up = grid[x, y - 1]  # Node upwards
        up_left = grid[x - 1, y - 1]  # Node diagonally up and left
        # Now we take the common edges of the left and up and then remove the up_left node.
        # Should be only one edge left
        nl = nodes[left]
        nu = nodes[up]
        gxy = (nl & nu) - {up_left}
        (grid[x, y],) = gxy


middle = grid_size // 2
print(f"Part 1: {grid[middle, middle]} ")


def find_node(node_no):
    for x in range(grid_size):
        for y in range(grid_size):
            if grid[x, y] == node_no:
                return x, y
    return (0, 0)


positions: list[tuple[int, int]] = [find_node(no) for no in [1, 2, 3, 2026]]
print(positions)


# Inspected the results and varying the transformation to find the final one
wanted_positions = [(47, 30), (29, 59), (56, 35)]
dx = wanted_positions[1][0] - wanted_positions[0][0]
dy = wanted_positions[1][1] - wanted_positions[0][1]

dxp = positions[1][0] - positions[0][0]
dyp = positions[1][1] - positions[0][1]

# Based on the first two points, no rotation needed but a flip in x
fx = dxp / dx  # -1
fy = dyp / dy  # 1

# Check on next two points (1 and 2)
dx = wanted_positions[2][0] - wanted_positions[1][0]
dy = wanted_positions[2][1] - wanted_positions[1][1]

dxp = positions[2][0] - positions[1][0]
dyp = positions[2][1] - positions[1][1]

# Same result
fx = dxp / dx  # -1
fy = dyp / dy  # 1

dx = wanted_positions[2][0] - wanted_positions[0][0]
dy = wanted_positions[2][1] - wanted_positions[0][1]

dxp = positions[2][0] - positions[0][0]
dyp = positions[2][1] - positions[0][1]

# Last two:
fx = dxp / dx  # -1
fy = dyp / dy  # 1

# So we only need to reverse the x direction
ofsx = wanted_positions[0][0] - positions[0][0] * (-1)
ofsy = wanted_positions[0][1] - positions[0][1]

for i in range(3):
    print("Wanted:")
    print(wanted_positions[i])
    print(ofsx + positions[i][0] * -1, ofsy + positions[i][1])

# So position for node 2026 will be
print(ofsx + positions[3][0] * -1, ofsy + positions[3][1])
