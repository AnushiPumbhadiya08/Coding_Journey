# Given an integer array, find the shortest contiguous subarray that has the same degree as the original array.
# Degree = Maximum frequency of any element in the array.
# Time Complexity = O(n), Space Complexity = O(n)
# Leetcode = 697

nums = list(map(int, input("Enter the list: ").split()))

frequency = {}
first_index = {}
last_index = {}

for i in range(len(nums)):
    x = nums[i]

    frequency[x] = frequency.get(x, 0) + 1

    if x not in first_index:
        first_index[x] = i

    last_index[x] = i

degree = max(frequency.values())

min_length = len(nums)

for x in frequency:
    if frequency[x] == degree:
        length = last_index[x] - first_index[x] + 1

        min_length = min(min_length, length)

print(min_length)
