from collections import defaultdict, deque


def build_graph(lines):
    connections = defaultdict(set)
    for line in lines:
        node, neighbours = line.split("-")
        for n in neighbours.split(","):
            connections[node].add(n)
            connections[n].add(node)
    return connections


def find_middle(lines):
    connections = build_graph(lines)

    while len(connections) > 1:
        outer = [nd for nd, neighbours in connections.items() if len(neighbours) < 4]

        for node in outer:
            for neighbour in connections[node]:
                connections[neighbour].remove(node)
            del connections[node]

    return next(iter(connections))


def search_distances(connections, start, key):
    distances = {start: 0}
    q = deque([start])

    while q:
        current = q.popleft()

        for n in connections[current]:
            if n not in distances:
                distances[n] = distances[current] + 1
                q.append(n)

    return distances[key]


def candidate_coords(connections, node, anchors):
    (a1, p1), (a2, p2), (a3, p3) = anchors
    d1 = search_distances(connections, a1, node)
    d2 = search_distances(connections, a2, node)
    d3 = search_distances(connections, a3, node)

    matches = []
    for dx in range(-d1, d1 + 1):
        rem = d1 - abs(dx)
        for dy in ({-rem, rem}):
            x, y = p1[0] + dx, p1[1] + dy
            if (
                abs(x - p2[0]) + abs(y - p2[1]) == d2
                and abs(x - p3[0]) + abs(y - p3[1]) == d3
            ):
                matches.append((x, y))
    return matches


def locate_point(lines, target="2026", pt1=(47, 30), pt2=(29, 59), pt3=(56, 35)):
    connections = build_graph(lines)
    anchors = [("1", pt1), ("2", pt2), ("3", pt3)]

    corners = [nd for nd, nbrs in connections.items() if len(nbrs) == 2]
    corner_data = []
    for c in corners:
        c_cands = candidate_coords(connections, c, anchors)
        d_c_to_target = search_distances(connections, c, target)
        corner_data.append((c_cands, d_c_to_target))

    matches = []
    for x, y in candidate_coords(connections, target, anchors):
        if all(
            any(abs(x - cx) + abs(y - cy) == dist for cx, cy in c_cands)
            for c_cands, dist in corner_data
        ):
            matches.append((x, y))

    for x, y in matches:
        print(f"Coordinates of {target}: {x},{y}")


def part1():
    with open("inputs/lights.txt") as f:
        lights = [i.strip() for i in f.readlines() if i.strip()]

    print(find_middle(lights))


def part2():
    with open("inputs/lights.txt") as f:
        lights = [i.strip() for i in f.readlines() if i.strip()]

    locate_point(lights)


part1()
part2()


"""
Explaining part 2:

Ok so I am using the 3 points given in the question to triangulate the position of the 2026 node because aint nobody got time to build the whole grid. 
Problem! how tf do I do this???
Since this is a grid i cant rlly draw circles but I can do something similar.
I can draw manhattan circles which are composed of equidistant points measured in travel time whilst adhering to the grid, i.e. sticking to the right angles
Problem! this results in a whole diagonal of points being viable because these so called circles are actually diamond shaped
This can be solved by finding the corners (the only nodes that have 2 connections) and seeing which of the candidate points is the right distance away from all of them.
If the grid is valid then this will yield one singular point and voila you have the right answer.

"""
