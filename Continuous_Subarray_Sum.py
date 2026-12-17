# Given an integer array nums and an integer k, check whether the array has a continuous subarray of at least length 2 whose sum is divisible by k.
# Time Complexity = O(n), Space Complexity = O(n)
# Leetcode = 523

nums = list(map(int, input("Enter the list: ").split()))

k = int(input("Enter k: "))

prefix_sums = {0: -1}

total = 0
result = False

for i in range(len(nums)):
    total += nums[i]

    remainder = total % k

    if remainder in prefix_sums:
        if i - prefix_sums[remainder] >= 2:
            result = True
            break

    else:
        prefix_sums[remainder] = i

print(result)
