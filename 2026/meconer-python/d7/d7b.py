from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d7in.txt"

input = input_file.read_text(encoding="utf-8").splitlines()

rules:dict[str,str] = {}


for line in input:
    k,s = line.split(" is ")
    rules[k] = s

def find_coord_in_at_rule(rule)->tuple[int,int]:
    assert(rule.startswith("at"))
    pos = tuple([int(c) for c in rule.removeprefix("at ").split(",")])
    return pos # type: ignore

def get_delta_and_org(rule):
    assert(rule.startswith("+") or rule.startswith("-"))
    deltas,org = rule.split(" from ")
    deltas = deltas.split(",")
    delta = tuple([int(d) for d in deltas])
    return (delta,org)

def find_as_non_key(org):
    for k,rule in rules.items():
        if rule.index("org") >=0:
            if rule.startswith("between"):
                s1,s2 = rule.split(" and ")
                if s1 == org:
                    p1 = find_pos(k)
                    p2 = find_pos(s2)
                    return
    return (0,0)

def find_pos(org:str) -> tuple[int,int]:
    if not org in rules:
        return find_as_non_key(org)
    rule = rules[org]
    if rule.startswith("at"):
        return find_coord_in_at_rule(rule)
    if rule.startswith("+") or rule.startswith("-"):
        delta,org = get_delta_and_org(rule)
        x,y = find_pos(org)
        dx,dy = delta
        return (x+dx,y+dy)
    if rule.startswith("between"):
        a,b = rule.removeprefix("between ").split(" and ")
        (ax,ay) = find_pos(a)
        (bx,by) = find_pos(b)
        x = (ax+bx)//2
        y = (ay+by)//2
        return (x,y)

    return (0,0)

print(find_pos("X"))