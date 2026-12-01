from collections import Counter
import math

with open("Challenges/Day1Input.txt", "r") as file:
    nums = file.read().splitlines()

most_common = Counter(nums).most_common(3)
result = math.prod(int(x[0]) for x in most_common)

print(result)