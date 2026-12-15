from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d11in.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()


def do_line(acc,first,op,second):
    if first == "acc":
        if op == "+":
            acc = acc + int(second)
        else:
            acc = acc - int(second)
    else:
        if op == "+":
            acc = int(first) + acc
        else:
            acc = int(first) - acc
    return acc

def check_cond(acc,comp,third):
    if comp == ">":
        return acc > int(third)
    else:
        return acc < int(third)
            
acc = 2026
for line in lines:
    parts = line.split(" ")
    match parts:
        case _, _, first, op, second:

            acc = do_line(acc,first,op,second)

        case _, _, first, op, second, _, _, comp, third:
            if check_cond(acc,comp,third):
                acc = do_line(acc,first,op,second)

print(acc)