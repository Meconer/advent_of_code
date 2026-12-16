from pathlib import Path

script_dir = Path(__file__).resolve().parent
input_file = script_dir / "d11in.txt"

lines = input_file.read_text(encoding="utf-8").splitlines()
lines.reverse()


def do_line(start, end, first, op, second):
    if first == "acc":
        start = start - int(second)
        end = end - int(second)
    else:
        o_end = end
        end = int(first) - start
        start = int(first) - o_end
    return (start, end)


wanted_list = [(2026, 2026)]
line_no = 1
for line in lines:
    line_no += 1
    parts = line.split(" ")
    new_wanted = []
    match parts:
        case _, _, first, op, second:
            # No condition
            for start, end in wanted_list:
                new_wanted.append(do_line(start, end, first, op, second))

        case _, _, first, op, second, _, _, comp, third:
            # If condition would be false
            # Means no calculation so we would just copy the value that makes the condition false
            limit = int(third)
            if comp == ">":
                # Everything thats <= third will be copied
                for start, end in wanted_list:
                    if end <= limit:  # The whole range is ok
                        new_wanted.append((start, end))
                    else:
                        if start <= limit:  # We have to limit the range
                            # start|-----l----|end
                            new_wanted.append((start, limit))
                        # Otherwise dont copy anything. Everything else would mean that the condition would be true

            else:
                # condition is false and comp == "<"
                for start, end in wanted_list:
                    if start >= limit:
                        new_wanted.append((start, end))
                    else:
                        if end >= limit:  # Limit the range
                            new_wanted.append((limit, end))

            # And now if the condition is true
            # We do the backwards calculation and check if the wanted value meets the condition
            bw_values = [
                do_line(start, end, first, op, second) for (start, end) in wanted_list
            ]
            if comp == ">":
                for start, end in bw_values:
                    if start > limit:  # Entire range is ok.
                        new_wanted.append((start, end))
                    else:
                        if end > limit:
                            # Limit the range
                            new_wanted.append((limit + 1, end))
            else:
                # comp is "<"
                for start, end in bw_values:
                    if end < limit:
                        new_wanted.append((start, end))
                    else:
                        if start < limit:
                            new_wanted.append((start, limit - 1))
    wanted_list = new_wanted
    ws = sorted(wanted_list)
    new_wanted = []
    idx = 0
    start, end = ws[0]
    for idx in range(1, len(ws)):
        n_st, n_end = ws[idx]
        if n_st <= end + 1:
            end = n_end
        else:
            new_wanted.append((start, end))
            start = n_st
            end = n_end
    new_wanted.append((start, end))
    wanted_list = new_wanted


total = 0
for start, end in wanted_list:
    total += end - start + 1
print(total)
