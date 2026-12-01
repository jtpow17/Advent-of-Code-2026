from collections import Counter

with open("Challenges/Day1Input.txt", "r") as file:
    nums = file.read().splitlines()

most_common = Counter(nums).most_common(3)

print(most_common)