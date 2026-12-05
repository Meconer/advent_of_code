from itertools import   product
from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d4in1.txt"

lines =  input_file.read_text(encoding="utf-8").splitlines()

letters = "roygbv"

def is_matching(s:str,t_s:str):
    l = len(s)
    r_t = l // len(t_s)+1
    t_s_l = list(t_s)*r_t
    t_s_s = "".join(t_s_l)[:l]
    ok = True
    for i in range(len(s)):
        if s[i] == "?":
            continue
        if s[i] != t_s_s[i]:
            ok = False
            break
    return ok

sum_seq_len = 0
for line in lines:
    seq_length = 1
    tot_length = len(line)
    found = False
    while not found:
        seq = "?"*seq_length
        repeats = tot_length // seq_length+1
        ok = True
        for i in range(seq_length):
            s1 = seq[i]
            for rep in range(repeats):
                if i+ rep*seq_length>=len(line):
                    continue
                c = line[i+rep*seq_length]    
                if c == "?":
                    continue 
                else:
                    if s1 =="?":
                        s1 = c
                    else:
                        if c != s1:
                            ok = False
                if not ok:

                    break
            seq = seq[:i]+s1+seq[i+1:]
            if not ok:
                break
        if ok:
            found = True
        else:
            seq_length +=1
    sum_seq_len += seq_length

print(f"Summa seq len: {sum_seq_len}")