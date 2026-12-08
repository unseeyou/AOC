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


def find_char_at(seed, index):
    seed_len = len(seed)
    while index >= seed_len:
        distance = index - seed_len



def part2():
    seed, start, length = read_file()



part1()
part2()