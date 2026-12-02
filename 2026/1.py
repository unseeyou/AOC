# Day 1: Dusty Shed
with open("inputs/input.txt") as file:
    numbers = list(map(int, file.readlines()))

collection = dict()

val = 1

for i in numbers:
    if str(i) not in collection:
        collection[str(i)] = 0
    collection[str(i)] += 1

for _ in range(3):
    largest = min(collection, key=lambda k: collection[k])
    print(largest)
    val *= int(largest)
    collection[str(largest)] = 9999999

print(val)
