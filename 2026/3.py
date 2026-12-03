# i low key suck at these 2d array type things

def get_points(rows: list[str]):
    points = set()
    for y, row in enumerate(rows):
        for i, node in enumerate(row):
            if node == "#":
                points.add((i, y))

    return points


def detect_squares(points: set[tuple[int, int]], rows: list[str]) -> None:
    squares = 0
    max_side_length = len(rows[0]) + 1

    for side_length in range(1,  max_side_length):
        for point in points:
            x, y = point
            topright = (x + side_length, y)
            bottomleft = (x, y - side_length)
            bottomright = (x + side_length, y - side_length)

            if topright in points and bottomleft in points and bottomright in points:
                squares += 1

    print(squares)


def detect_squares_vectors(points: set[tuple[int, int]]) -> None:
    count = 0

    for i, (c1, r1) in enumerate(points):
        for j, (c2, r2) in enumerate(points):  # we LOVE O(n^2)
            if i == j:
                continue
            delta_r = r2 - r1
            delta_c = c2 - c1

            p3 = (c2 + delta_r, r2 - delta_c)
            p4 = (c1 + delta_r, r1 - delta_c)

            if p3 in points and p4 in points:
                count += 1

    print(count // 4)



# text = """#.#.#
# .....
# #.#.#
# .....
# #.#.#""".split("\n")
#
# e = get_points(text)
# detect_squares(e, text)

def part1():
    with open("inputs/squares.txt") as f:
        text = f.readlines()

    print("Part 1: ", end="")
    detect_squares(get_points(text), text)


def part2():
    with open("inputs/squares.txt") as f:
        text = f.readlines()

    print("Part 2: ", end="")
    detect_squares_vectors(get_points(text))


part1()
part2()
