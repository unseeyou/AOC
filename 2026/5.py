from collections import deque


def read_buttons(path="inputs/microwave.txt"):
    with open(path) as f:
        line = [i.strip("[]") for i in f.readlines()[0].split()]

    buttonlist = []
    for button in line:
        if len(button) == 1:
            buttonlist.append((button, int(button)))
        elif button.startswith("*"):
            buttonlist.append((button[0], int(button[1:])))
        elif button.startswith("/"):
            buttonlist.append((button[0], int(button[1:])))
        elif "->" in button:
            buttonlist.append(("->", int(button[0]), int(button[-1])))
        elif button == "bksp":
            buttonlist.append((button, ))
        elif button == "oct":
            buttonlist.append((button, ))

    return buttonlist


def apply_button(current_num: str, button: tuple) -> str:
    old = current_num
    value = int(current_num)
    match button[0]:
        case "*":
            value *= button[1]
            current_num = str(value)
        case "/":
            value //= button[1]
            current_num = str(value)
        case "bksp":
            current_num = current_num[:-1] or "0"
        case "oct":
            current_num = oct(value)[2:]
        case "->":
            current_num = current_num.replace(str(button[1]), str(button[2]))
        case _:
            if current_num == "0":
                current_num = button[0]
            else:
                current_num += button[0]

    if len(current_num) > 4 or int(current_num) > 9999:
        return old
    return current_num


def find_Steps(target: str, buttons, max_presses=3):
    if target == 0:
        return []
    queue = deque([("0", [])])
    visited_paths = {"0"}

    while queue:
        current, path = queue.popleft()
        if len(path) >= max_presses:
            continue  # this path isnt viable to go on to the next option in queue

        for button in buttons:
            next_value = apply_button(current, button)
            nextint = int(next_value)
            if next_value == target:
                return [btn for btn in (*path, button)]

            if next_value not in visited_paths and 0 <= nextint:
                visited_paths.add(next_value)
                queue.append((next_value, [*path, button]))

    return ["NOT FOUND"]


def part1(buttonlist):
    valid = [0]
    for i in range(1000):
        steps = find_Steps(str(i), buttonlist)
        if steps and steps[0] != "NOT FOUND":  # this skips 0 but it has no impact on the sum
            # print(f"{i}: {steps=}")
            valid.append(i)
    print(sum(valid))


def find_all_nums(buttonlist):
    queue = deque(["0"])
    visited = {"0"}

    while queue:
        current = queue.popleft()
        for button in buttonlist:
            next_value = apply_button(current, button)
            if next_value not in visited:
                visited.add(next_value)
                queue.append(next_value)

    return {int(val) for val in visited}


def part2(buttonlist):
    nums = find_all_nums(buttonlist)
    print(sum(nums))


part1(read_buttons("inputs/microwave.txt"))
part2(read_buttons("inputs/microwave.txt"))
