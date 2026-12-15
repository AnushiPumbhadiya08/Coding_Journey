# Given an array containing numbers from 1 to n, one number is duplicated and one number is missing. Find the duplicated and missing numbers.
# Time Complexity = O(n), Space Complexity = O(n)

nums = list(map(int, input("Enter the list: ").split()))

frequency = {}

for i in nums:
    frequency[i] = frequency.get(i, 0) + 1

duplicate = 0
missing = 0

for i in range(1, len(nums) + 1):
    if i not in frequency:
        missing = i
    elif frequency[i] == 2:
        duplicate = i

print([duplicate, missing])
