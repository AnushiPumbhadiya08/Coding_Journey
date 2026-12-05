# Sort the given array of positive and negative integers in ascending order of their absolute values using Shell Sort.
# Time Complexity = O(n²), Space Complexity = O(1)

nums = list(map(int, input("Enter the list: ").split()))

gap = len(nums) // 2

while gap > 0:

    i = 0

    while i + gap < len(nums):

        j = i

        while j >= 0 and abs(nums[j]) > abs(nums[j + gap]):

            nums[j], nums[j + gap] = nums[j + gap], nums[j]

            j -= gap

        i += 1

    gap = gap // 2

print(nums)
