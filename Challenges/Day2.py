from collections import Counter

colours = "roygbv"
pos = "r"
total = 0

with open("Challenges/Day2Input.txt", "r") as file:
    instructions = list(file.read())

def distance(c, n):
    d = (colours.index(n) - colours.index(c)) % 6
    return 6 if d == 0 else d

# Part 1
# for i in instructions:
#     total += distance(pos, i)
#     pos = i

# Part 2
r = Counter(instructions)
for _ in range(len(instructions)):
    best = max((c for c in colours if r[c] > 0), key=lambda c: distance(pos, c))
    total += distance(pos, best)
    r[best] -= 1
    pos = best

print(total)