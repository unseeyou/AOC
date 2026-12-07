def read_instructions():
    with open("inputs/directions.txt") as f:
        lines = [i.strip().split(" is ") for i in f.readlines()]

    for line in lines:
        if line[1].startswith("at"):
            line[1] = tuple(int(i) for i in line[1].replace("at ","").split(","))
            line.append("at")

        elif line[1].startswith("between"):
            line[1] = line[1].replace("between ","").split(" and ")
            line.append("between")

        elif "from" in line[1]:
            offset, target = line[1].split(" from ")
            line[1] = tuple(int(i) for i in offset.split(","))
            line.append("from")
            line.append(target)

    return lines


def calc_coords(instructions):
    coords = {}
    progress = True

    while progress:
        progress = False

        for item in instructions:
            name, kind = item[0], item[2]

            if name in coords:
                continue

            try:
                if kind == "at":
                    coords[name] = tuple(int(i) for i in item[1])
                    progress = True

                elif kind == "from":
                    dx, dy = tuple(int(i) for i in item[1])
                    ref_x, ref_y = coords[item[3]]
                    coords[name] = (ref_x + dx, ref_y + dy)
                    progress = True

                elif kind == "between":
                    p1_name, p2_name = item[1]
                    x1, y1 = coords[p1_name]
                    x2, y2 = coords[p2_name]
                    coords[name] = ((x1 + x2) / 2, (y1 + y2) / 2)
                    progress = True

            except (KeyError, ValueError):
                # Dependency not resolved yet; try again on a later pass
                continue

        if "SHOVEL" in coords and "QDFJQ" in coords.keys():
            break

    return coords


def solve_x(instructions, coords):
    changed = True
    while changed:
        changed = False
        for item in instructions:
            name, val, kind = item[0], item[1], item[2]

            if kind == "between":
                p1, p2 = val
                if name not in coords and p1 in coords and p2 in coords:
                    x1, y1 = coords[p1]
                    x2, y2 = coords[p2]
                    coords[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
                    changed = True

                elif name in coords and p2 in coords and p1 not in coords:
                    mx, my = coords[name]
                    x2, y2 = coords[p2]
                    coords[p1] = (2 * mx - x2, 2 * my - y2)
                    changed = True

                elif name in coords and p1 in coords and p2 not in coords:
                    mx, my = coords[name]
                    x1, y1 = coords[p1]
                    coords[p2] = (2 * mx - x1, 2 * my - y1)
                    changed = True

            elif kind == "from":
                dx, dy = val
                target = item[3]
                if name not in coords and target in coords:
                    rx, ry = coords[target]
                    coords[name] = (rx + dx, ry + dy)
                    changed = True

                elif name in coords and target not in coords:
                    nx, ny = coords[name]
                    coords[target] = (nx - dx, ny - dy)
                    changed = True

    return coords


s = read_instructions()
print(s)
e = calc_coords(s)
x = solve_x(s, e)
for key in ("SHOVEL", "BH", "QDFJQ", "CFBNGG", "X"):
    print(f"{key}: {x.get(key)}")