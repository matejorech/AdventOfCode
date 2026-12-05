import regex

with open("input.txt", "r") as f:
    content = f.read().strip()

def op(num, action):
    if match := regex.search(r"^\[(\d)\]$", action):
        num = num * 10 + int(match.group(1))

    elif match := regex.search(r"^\[(\d)->(\d)\]$", action):
        num = int(str(num).replace(match.group(1), match.group(2)))

    elif match := regex.search(r"^\[\*(\d)\]$", action):
        num *= int(match.group(1))

    elif match := regex.search(r"^\[/(\d)\]$", action):
        num //= int(match.group(1))

    elif regex.search(r"^\[bksp\]$", action):
        num //= 10

    elif regex.search(r"^\[oct\]$", action):
        num = int(format(num, 'o'))

    return num



actions = content.split()

def part1(actions):
    numbers = {0}

    for a1 in actions:
        current_num = op(0, a1)
        numbers.add(current_num)

        for a2 in actions:
            num2 = op(current_num, a2)
            numbers.add(num2)

            for a3 in actions:
                num3 = op(num2, a3)
                numbers.add(num3)

    print(f"Part 1: {sum(numbers)}")

def part2(actions):
    visited = {0}
    current = {0}

    while current:
        next_numbers = set()

        for num in current:
            for action in actions:
                result = op(num, action)

                if result > 9999:
                    continue

                if result not in visited:
                    visited.add(result)
                    next_numbers.add(result)
                    
        current = next_numbers

    print(f"Part 2: {sum(visited)}")

part1(actions)
part2(actions)