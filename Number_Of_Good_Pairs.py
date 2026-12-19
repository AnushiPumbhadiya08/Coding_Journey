# Given an array of integers, count the number of good pairs (i, j) such that nums[i] == nums[j] and i < j.
# Time Complexity = O(n), Space Complexity = O(n)
# Leetcode = 1512

nums = list(map(int, input("Enter the list: ").split()))

freq = {}

for i in nums:
    freq[i] = freq.get(i, 0) + 1

total = 0

for i in freq:
    total += (freq[i] * (freq[i] - 1)) // 2

print(total)
