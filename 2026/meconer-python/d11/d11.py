from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d11ex.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()

for line in lines:
    parts = line.split(" ")
    match parts:
        case acc, _, first, op, second:
            print(acc, first, op, second)
        case acc, _, first, op, second, _, _, comp, third:
            print(acc, first, op, second, comp, third)
