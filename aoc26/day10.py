import re

with open("input.txt", "r") as f:
    instructions = [line.strip() for line in f.readlines()]

def check_condition(sign, a, b):
    if sign is None:
        return True
    elif sign == '<':
        return a < int(b)
    elif sign == '>':
        return a > int(b)

# Part 1
def part_1():
    acc = 2026
    
    for i in instructions:
        if m := re.search(r"^acc = acc \+ (-?\d+)(?: if acc ([<>]) (-?\d+))?$", i):
            x, op, y = m.groups()
            if check_condition(op, acc, y):
                acc += int(x)

        elif m := re.search(r"^acc = (-?\d+) - acc(?: if acc ([<>]) (-?\d+))?$", i):
            x, op, y = m.groups()
            if check_condition(op, acc, y):
                acc = int(x) - acc

    print(f"Part1: {acc}")

part_1()