import math
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d8in.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()

seed = lines[0].split(" ")[1]
pass_start = int(lines[1].split(" ")[2]) + 100000000000000 - 1
pass_len = int(lines[2].split(" ")[2])

# n is no of steps
# pass_length = seed + n*(n+1)/2
# n^2 + n - 2*(pass_length - seed) = 0


def find_original_idx(idx):
    # Round that produced the character att idx
    produced_round = math.ceil((-1 + math.sqrt(1 + 8 * (idx - len(seed) + 1))) / 2)
    idx = (
        produced_round
        + abs(idx - (produced_round * (produced_round + 1) // 2 + len(seed) - 1))
        - 1
    )
    # Recurse until we come to the first seed characters
    if idx >= len(seed):
        return find_original_idx(idx)
    return idx


password = ""
for idx in range(pass_start, pass_start + pass_len):
    org_idx = find_original_idx(idx)
    letter = seed[org_idx]
    password += letter

print(password)
