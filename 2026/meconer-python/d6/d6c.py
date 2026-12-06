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

def find_corners(nodes):
    corners = set()
    for node,conns in nodes.items():
        if len(conns) == 2:
            corners.add(node)
    return corners
    


def find_dist(nodes, n1, n2):
    q: deque[tuple[int, int]] = deque([(0, n1)])
    visited = set()
    while q:
        dist, node = q.popleft()
        if node in visited:
            continue
        visited.add(node)
        if n2 == node:
            return dist

        neighbours = nodes[node]
        for node in neighbours:
            q.append((dist + 1, node))
    print("Not found")
    return 0


corners = find_corners(nodes)


dists = {}
int_nodes =list(corners)

for node_no1 in int_nodes: # type: ignore
    max_dist = 0
    for node_no2 in int_nodes: # type: ignore
        if node_no1 == node_no2:
            continue
        if (node_no2, node_no1) in dists:
            continue
        dist = find_dist(nodes, node_no1, node_no2)

        dists[(node_no1, node_no2)] = dist


print(dists)