from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d8in.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()

seed = lines[0].split(" ")[1]
pass_start = int(lines[1].split(" ")[2])
pass_len = int(lines[2].split(" ")[2])

step_no=1
while len(seed)<pass_start+pass_len:
    start = step_no-1
    end = step_no*2-1
    s=seed[start:end]
    sl=list(s)
    sl.reverse()
    sl="".join(sl)
    seed += sl
    step_no +=1


ans = seed[pass_start-1:pass_start + pass_len-1]
print(ans)
