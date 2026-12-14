# Find the largest lucky integer in the array. A lucky integer is an integer whose frequency is equal to its value.
# Time Complexity = O(n), Space Complexity = O(n)

nums = list(map(int, input("Enter the list: ").split()))

freq = {}

for i in range(len(nums)):

    if nums[i] in freq:

        freq[nums[i]] += 1

    else:

        freq[nums[i]] = 1

lucky = -1

for key in freq:

    if key == freq[key] and key > lucky:

        lucky = key

print(lucky)
