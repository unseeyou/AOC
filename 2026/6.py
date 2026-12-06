from collections import defaultdict, deque


def find_middle(lines):
    connections = defaultdict(set)

    for line in lines:
        node, neighbours = line.split("-")
        for n in neighbours.split(","):
            connections[node].add(n)
            connections[n].add(node)

    while len(connections) > 1:
        outer = [nd for nd, neighbours in connections.items() if len(neighbours) < 4]

        for node in outer:
            for neighbour in connections[node]:
                connections[neighbour].remove(node)
            del connections[node]

    middle = next(iter(connections))
    return middle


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


def locate_point(lines, target="2026", pt1=(47,30), pt2=(29,59), pt3=(56,35)):
    connections = defaultdict(set)

    for line in lines:
        node, neighbours = line.split("-")

        for n in neighbours.split(","):
            connections[node].add(n)
            connections[n].add(node)

    d1 = search_distances(connections, "1", target)
    d2 = search_distances(connections, "2", target)
    d3 = search_distances(connections, "3", target)

    for dx in range(-d1, d1 + 1):
        rem = d1 - abs(dx)
        for dy in ({-rem, rem}):
            x, y = pt1[0] + dx, pt1[1] + dy
            if abs(x - pt2[0]) + abs(y - pt2[1]) == d2 and abs(x - pt3[0]) + abs(y - pt3[1]) == d3:
                print(f"Coordinates of 2026: {x},{y}")


def part1():
    with open("inputs/lights.txt") as f:
        lights = [i.strip() for i in f.readlines()]

    print(find_middle(lights))


def part2():
    with open("inputs/lights.txt") as f:
        lights = [i.strip() for i in f.readlines()]

    locate_point(lights)


part1()
part2()
