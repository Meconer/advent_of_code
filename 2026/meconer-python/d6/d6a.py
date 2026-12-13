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
    if (n1,n2) in node_dist_cache:
        return node_dist_cache[(n1,n2)]
    q: deque[tuple[int, int]] = deque([(0, n1)])
    visited = set()
    while q:
        dist, node = q.popleft()
        if node in visited:
            continue
        visited.add(node)
        if n2 == node:
            node_dist_cache[(n1,n2)]= dist
            node_dist_cache[(n2,n1)]= dist
            return dist

        neighbours = nodes[node]
        for node in neighbours:
            q.append((dist + 1, node))
    print("Not found")
    return 0


eccs: dict[int, int] = {}
cnt = 0
for node_no1 in nodes:
    cnt += 1
    print(f"{cnt} - N1: {node_no1}")
    ecc = 0
    max_dist = 0
    for node_no2 in nodes:
        if node_no1 == node_no2:
            continue
        dist = find_dist(nodes, node_no1, node_no2)

        max_dist = max(max_dist, dist)
    ecc = max(ecc, max_dist)
    eccs[node_no1] = ecc
    print(ecc)

m = min(eccs, key=eccs.get, default=None)  # type: ignore
print(m)
