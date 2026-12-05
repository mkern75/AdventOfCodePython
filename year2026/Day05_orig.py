from time import time

time_start = time()
INPUT_FILE = "./year2026/data/day05.txt"
data = [line.rstrip("\n") for line in open(INPUT_FILE, "r")]

ops = [p[1:-1] for p in data[0].split()]


def press_button(vals):
    vals_new = vals.copy()
    for x in vals:
        for op in ops:
            if op.isdigit():
                vals_new.add(str(int(x + op)))
            elif op.startswith("*"):
                vals_new.add(str(int(x) * int(op[1:])))
            elif op.startswith("/"):
                vals_new.add(str(int(x) // int(op[1:])))
            elif "->" in op:
                vals_new.add(x.replace(op[0], op[-1]))
            elif op == "oct":
                vals_new.add(oct(int(x))[2:])
            elif op == "bksp":
                vals_new.add(x[:-1] if len(x) > 1 else "0")
            else:
                assert False, f"operation {op} not recognised"
    return vals_new


vals = {"0"}
for _ in range(3):
    vals = press_button(vals)
ans1 = sum(int(x) for x in vals)
print(f"part 1: {ans1}  ({time() - time_start:.3f}s)")

vals = {"0"}
while True:
    vals_new = press_button(vals)
    vals_new = {x for x in vals_new if len(x) <= 4}
    if len(vals_new) == len(vals):
        break
    vals = vals_new
ans2 = sum(int(x) for x in vals)
print(f"part 2: {ans2}  ({time() - time_start:.3f}s)")
