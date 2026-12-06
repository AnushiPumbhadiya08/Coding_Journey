# Sort an array using Shell Sort and find the median of the sorted array.
# Time Complexity = O(n²), Space Complexity = O(1)

nums = list(map(int, input("Enter the list: ").split()))

gap = len(nums) // 2

while gap > 0:

    i = 0

    while i + gap < len(nums):

        j = i

        while j >= 0 and nums[j] > nums[j + gap]:

            nums[j], nums[j + gap] = nums[j + gap], nums[j]

            j -= gap

        i += 1

    gap = gap // 2

if len(nums) % 2 == 0:

    median = (nums[len(nums)//2 - 1] + nums[len(nums)//2]) / 2

else:

    median = nums[len(nums)//2]

print("Sorted List:", nums)
print("Median:", median)
