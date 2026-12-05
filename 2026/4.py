with open("inputs/barcodes.txt") as f:
    instructions = f.readlines()

print(len(instructions))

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

def find_min_instructions(combination: str):
    chars = []
    for char in combination.strip():
        if char not in chars and char.isalpha():
            chars.append(char)
    print(chars)
    if check_match(reconstitute("".join(chars), combination), combination):
        return len(chars)


x = find_min_instructions(instructions[0])
print(x)
x = find_min_instructions(instructions[2])
print(x)
