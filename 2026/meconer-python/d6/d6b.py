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


dists = {}
int_nodes = [1, 2, 3, 2026]
for node_no1 in int_nodes:
    ecc = 0
    max_dist = 0
    for node_no2 in int_nodes:
        if node_no1 == node_no2:
            continue
        if (node_no2, node_no1) in dists:
            continue
        dist = find_dist(nodes, node_no1, node_no2)

        dists[(node_no1, node_no2)] = dist


def printgrid(poss, dists):
    result = (0, 0)
    for r in range(100):
        s = ""
        for c in range(100):
            mdists = []
            ch = "."
            for k, v in poss.items():
                rp, cp = v
                if rp == r and cp == c:
                    ch = str(k)
                else:
                    dist = dists[(k, 2026)]

                    man_dist = abs(r - rp) + abs(c - cp)
                    if man_dist == dist:
                        ch = "#"
                        mdists.append(True)
            s += ch
            if len(mdists) == 3 and all(f for f in mdists):
                result = (r, c)

        print(s)
    return result


# poss = {}
# poss[1] = (11, 20)
# poss[2] = (10, 22)
# poss[3] = (12, 20)


poss = {}
poss[1] = (47, 30)
poss[2] = (29, 59)
poss[3] = (56, 35)
print(dists[(1, 2)])
print(dists[(1, 3)])
print(dists[(2, 3)])
print(dists[(1, 2026)])
print(dists[(2, 2026)])
print(dists[(3, 2026)])

print(printgrid(poss, dists))
