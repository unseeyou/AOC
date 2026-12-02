def find_next(curr, goal):
    arr = list("roygbv")
    curr_index = arr.index(curr)
    goal_index = arr.index(goal)
    if goal_index < curr_index:
        goal_index += 6
    return goal_index - curr_index


def calc_distance(instructions=None):
    if not instructions:
        with open("inputs/roygbv.txt") as file:
            instructions = file.read().strip()

    # instructions = "roygbv"

    pattern = "roygbv"
    current = "r"
    distance = 0

    for step in instructions:
        if step == current:
            distance += len(pattern)
        else:
            distance += find_next(current, step)
        current = step

    print(distance)

def max_distance(instructions=None):
    if not instructions:
        with open("inputs/roygbv.txt") as file:
            instructions = file.read().strip()

    sortedlist = list(instructions)
    sortedlist.sort(key=lambda x: list("rvbgyo").index(x))
    print("".join(sortedlist))
    calc_distance(sortedlist)

max_distance("vrvbvg")
max_distance("groovyyoyo")
max_distance("roygbvroygbvroygbv")
max_distance()