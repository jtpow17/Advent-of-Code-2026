colours = ["r", "o", "y", "g", "b", "v"]

with open("Challenges/Day2Input.txt", "r") as file:
    instructions = list(file.read())

distance = 0
ci = colours.index("r")

for i in range(len(instructions)):
    ni = colours.index(instructions.pop(0))
    d = ni - ci
    if d <= 0: distance += (6 + d)
    else: distance += d
    ci = ni

print(distance)