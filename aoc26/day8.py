with open("input.txt", "r") as f:
    lines = f.readlines()
    seed = lines[0].split()[1]
    start = int(lines[1].split(":")[1])
    length = int(lines[2].split(":")[1])

s = seed
n = 1

while len(s) < start+length-1:
    s += s[n-1 : n-1 + n][::-1]
    n += 1

print(s[start-1 : start+length-1])