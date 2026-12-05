def reconstitute(instruction, current):
    base = ""
    i = 0
    for _ in current:
        if i > len(instruction) - 1:
            i = 0
        base += instruction[i]
        i += 1
    print(base)
    return base

def check_match(new, base):
    errors = 0
    for i, char in enumerate(base):
        if new[i] == char or not char.isalpha():
            continue
        else:
            errors += 1
    return errors == 0

def find_min_instructions(combination: str):  # ok this wont work
    chars = []
    for char in combination.strip():
        if char not in chars and char.isalpha():
            chars.append(char)
    if len(chars) < 1:
        return 1
    if check_match(reconstitute("".join(chars), combination), combination):
        return len(chars)
    else:
        ...  # welp


def find_min_instructions_better(barcode: str) -> int:
    barcode = barcode.strip()
    n = len(barcode)

    for k in range(1, n + 1):
        valid = True

        for offset in range(k):
            known_colors = {
                barcode[i]
                for i in range(offset, n, k)
                if barcode[i] != "?"
            }
            if len(known_colors) > 1:
                valid = False
                break

        if valid:
            return k

    return n


def part1():
    with open("inputs/barcodes.txt") as f:
        instructions = f.readlines()

    result = 0
    for instruction in instructions:
        result += find_min_instructions_better(instruction)

    print(result)


def part2():
    with open("inputs/barcodes.txt") as f:
        instructions = f.readlines()

    barcode = "".join([i.strip() for i in instructions])
    print(find_min_instructions_better(barcode))


part1()
part2()
