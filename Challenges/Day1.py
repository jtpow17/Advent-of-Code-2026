from collections import Counter

with open("Challenges/Day1Input.txt", "r") as file:
    nums = file.read().splitlines()

most_common = Counter(nums).most_common()

print(int(most_common[0][0]) * int(most_common[1][0]) * int(most_common[2][0]))
print(int(most_common[-1][0]) * int(most_common[-2][0]) * int(most_common[-3][0]))