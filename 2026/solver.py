import re
from z3 import Int, Optimize, Or, is_true, sat, unsat

opt = Optimize()
vars_x, vars_y = {}, {}
constraints = []

def get_vars(name):
    if name not in vars_x:
        vars_x[name] = Int(f"{name}_x")
        vars_y[name] = Int(f"{name}_y")
    return vars_x[name], vars_y[name]

with open("inputs/directions.txt") as f:
    for idx, raw_line in enumerate(f, 1):
        line = raw_line.strip()
        if not line:
            continue
        if m := re.match(r"^(\w+) is at (-?\d+),(-?\d+)$", line):
            a, x, y = m.group(1), int(m.group(2)), int(m.group(3))
            ax, ay = get_vars(a)
            constraints.append((f"L{idx}: {line}", [ax == x, ay == y]))
        elif m := re.match(r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$", line):
            b, dx, dy, a = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
            bx, by = get_vars(b)
            ax, ay = get_vars(a)
            constraints.append((f"L{idx}: {line}", [bx == ax + dx, by == ay + dy]))
        elif m := re.match(r"^(\w+) is between (\w+) and (\w+)$", line):
            z, a, b = m.group(1), m.group(2), m.group(3)
            zx, zy = get_vars(z)
            ax, ay = get_vars(a)
            bx, by = get_vars(b)
            constraints.append((f"L{idx}: {line}", [2 * zx == ax + bx, 2 * zy == ay + by]))

for tag, exprs in constraints:
    for e in exprs:
        opt.add_soft(e)

assert opt.check() == sat
m = opt.model()

# Add only the satisfied soft constraints into a Solver to test uniqueness of X
s = opt.solver() if hasattr(opt, "solver") else None
from z3 import Solver
check_s = Solver()
for tag, exprs in constraints:
    for e in exprs:
        if is_true(m.eval(e, model_completion=True)):
            check_s.add(e)

xx, xy = vars_x["X"], vars_y["X"]
val_x, val_y = m[xx].as_long(), m[xy].as_long()

check_s.push()
check_s.add(Or(xx != val_x, xy != val_y))
is_uniq = (check_s.check() == unsat)
check_s.pop()

print(f"X = {val_x},{val_y} (unique={is_uniq})")