import math


def read_file():
    with open("inputs/password.txt") as f:
        lines = [i.strip().split(": ")[1] for i in f.readlines()]

    return lines


def generate_password(seed, start, length):
    n = 1
    pwlength = len(seed)
    pw = seed
    offset = 0

    while pwlength < (start + length):
        stub = ""
        for i in range(n):
            stub += pw[i + offset]

        stub = stub[::-1]
        pw += stub

        pwlength += n
        n += 1
        offset += 1


    output = ""
    for i in range(start, start + length):
        output += pw[i-1]

    return output


def part1():
    seed, start, length = read_file()
    print(generate_password(seed, int(start), int(length)))


def char_at(index, seed):
    seed_len = len(seed)

    while index >= seed_len:
        distance = index - seed_len

        # find the iteration where the char at index can be found
        n = int((1 + math.isqrt(1 + 8 * distance)) // 2)
        while seed_len + n * (n + 1) // 2 <= index:
            n += 1
        while seed_len + n * (n - 1) // 2 > index:
            n -= 1

        block_start = seed_len + n * (n - 1) // 2
        local_offset = index - block_start
        index = (2 * n - 2) - local_offset

    return seed[index]


def generate_password_fast(seed: str, start: int, length: int) -> str:
    return "".join(
        char_at(i, seed) for i in range(start - 1, start - 1 + length)
    )


def part2():
    seed, start, length = read_file()
    pw = generate_password_fast(seed, int(start) + 100000000000000, int(length))
    print(pw)


part1()
part2()
