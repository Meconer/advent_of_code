C = lambda s: complex(*eval(s))

from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d7in.txt"

input = input_file.read_text(encoding="utf-8").splitlines()


def parse(line):
    match line.split():
        case a, _, _, c:
            return {0: C(c), a: 1}  # at
        case a, _, c, _, b:
            return {0: C(c), a: 1, b: -1}  # from
        case a, _, _, b, _, c:
            return {0: 0, a: 2, b: -1, c: -1}  # between


eqs = [parse(line) for line in input]

for e in eqs:
    p = next(r for r in e if r and e[r])
    c = e[p]
    for x in e:
        e[x] /= c
    for f in eqs:
        if f != e and p in f:
            c = f[p]
            for x in e:
                if x not in f:
                    f[x] = 0
                f[x] -= e[x] * c

for x in "SHOVEL", "X":
    print(next(e[0] for e in eqs if e.get(x)))
