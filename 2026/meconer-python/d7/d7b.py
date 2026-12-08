from collections import defaultdict, deque
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d7in.txt"

input = input_file.read_text(encoding="utf-8").splitlines()

rules: dict[str, str] = {}

for line in input:
    k, s = line.split(" is ")
    rules[k] = s

known: dict[str, tuple[int, int]] = {}
rel: defaultdict[str, list[tuple[str, int, int]]] = defaultdict(list)

# Varje element är (mid, end_a, end_b) för "M is between P and Q"
between_triples: list[tuple[str, str, str]] = []

# Snabb uppslagning: vilka index i between_triples innehåller en given nod
node_to_triples: defaultdict[str, list[int]] = defaultdict(list)
queue: deque[str] = deque()


def add_between_triple(mid: str, end_a: str, end_b: str) -> None:
    idx = len(between_triples)
    between_triples.append((mid, end_a, end_b))
    for n in (mid, end_a, end_b):
        node_to_triples[n].append(idx)


def midpoint(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)


def other_endpoint(mid: tuple[int, int], known_end: tuple[int, int]) -> tuple[int, int]:
    return (2 * mid[0] - known_end[0], 2 * mid[1] - known_end[1])


def check_triple(mid: str, end_a: str, end_b: str) -> None:
    in_k = (mid in known, end_a in known, end_b in known)
    match in_k:
        case (False, True, True):
            set_known(mid, midpoint(known[end_a], known[end_b]))
        case (True, False, True):
            set_known(end_a, other_endpoint(known[mid], known[end_b]))
        case (True, True, False):
            set_known(end_b, other_endpoint(known[mid], known[end_a]))


def find_coord_in_at_rule(rule: str) -> tuple[int, int]:
    assert rule.startswith("at")
    pos = tuple([int(c) for c in rule.removeprefix("at ").split(",")])
    return pos  # type: ignore


def get_delta_and_org(rule):
    assert rule.startswith(("+", "-"))
    deltas, org = rule.split(" from ")
    deltas = deltas.split(",")
    delta = tuple([int(d) for d in deltas])
    return (delta, org)


def set_known(node: str, pos: tuple[int, int]) -> None:
    if node not in known:
        known[node] = pos
        queue.append(node)
        for idx in node_to_triples[node]:
            check_triple(*between_triples[idx])


for k, rule in rules.items():
    if rule.startswith("at"):
        pos = find_coord_in_at_rule(rule)
        set_known(k, pos)
    if rule.startswith(("+", "-")):
        delta, org = get_delta_and_org(rule)

        dx, dy = delta
        rel[k].append((org, -dx, -dy))
        rel[org].append((k, dx, dy))
    # När raden "M is between P and Q" parsas:
    # between_rules[P].append((Q, M))
    # between_rules[Q].append((P, M))
    if rule.startswith("between"):
        a, b = rule.removeprefix("between ").split(" and ")
        add_between_triple(k, a, b)


while queue:
    cur = queue.popleft()
    cx, cy = known[cur]

    # 1. Propagera relativa förskjutningar (B = C + (dx, dy))
    for nxt, dx, dy in rel[cur]:
        set_known(nxt, (cx + dx, cy + dy))

    # 2. Kontrollera between-regler
    for idx in node_to_triples[cur]:
        check_triple(*between_triples[idx])

if "X" in known:
    x_pos, y_pos = known["X"]
    print(f"X = {x_pos},{y_pos}")
else:
    print("X kunde inte härledas från nuvarande kända punkter")

print(f"Antal kända punkter: {len(known)}")
print("X i rules:", "X" in rules, rules.get("X"))

# Vilka noder refererar direkt till "X"?
refs_x = [
    (src, nxt, dx, dy)
    for src, edges in rel.items()
    for nxt, dx, dy in edges
    if nxt == "X"
]
print("Relativa kanter till X:", refs_x)

triples_x = [t for t in between_triples if "X" in t]
print("Between-triplar med X:", triples_x)

targets = {"NVN", "JBSRH", "BDBQM", "WF", "RWGT", "X", "DTMV"}

print("--- Regler som nämner någon i kedjan ---")
for node, rule in rules.items():
    if node in targets or any(t in rule.split() for t in targets):
        print(f"{node}: {rule}")

print("\n--- Relativa kanter (from) som rör någon i kedjan ---")
for src, edges in rel.items():
    for nxt, dx, dy in edges:
        if src in targets or nxt in targets:
            print(f"{src} -> {nxt} ({dx},{dy}) | known: {src in known}, {nxt in known}")
