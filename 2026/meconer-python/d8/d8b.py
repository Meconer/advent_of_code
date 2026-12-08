from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d8ex.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()

seed = lines[0].split(" ")[1]
pass_start = int(lines[1].split(" ")[2])+100000000000000
pass_len = int(lines[2].split(" ")[2])

letters = set(seed)
def sp_print(s:str,c):
    h_l  = letters.copy()
    h_l.remove(c)
    for l in h_l:
        s=s.replace(l,"_")
    print(s)

def pos_print(s:str,c:str):
    pos = []
    for i,ch in enumerate( s):
        if ch == c:
            pos.append(i)
    print(pos)


step_no=1
while len(seed)<pass_start+pass_len:
    start = step_no-1
    end = step_no*2-1
    s=seed[start:end]
    sl=list(s)
    sl.reverse()
    sl="".join(sl)
    seed += sl
    print(seed)
    pos_print(seed,"a")
    pos_print(seed,"b")
    step_no +=1


ans = seed[pass_start-1:pass_start + pass_len-1]
print(ans)
