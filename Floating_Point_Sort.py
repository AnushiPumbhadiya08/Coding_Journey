# Given an array of floating-point numbers between 0 and 1, sort the array in ascending order using Bucket Sort.
# Time Complexity = O(n log n), Space Complexity = O(n)
# We can use any sorting method

nums = list(map(float, input("Enter the List :").split()))

bucket = [[] for _ in range(len(nums))]

key = ((max(nums) - min(nums) + 1) / len(nums))

for i in nums:
    B_ind = int((i - min(nums)) / key) 
    
    bucket[B_ind].append(i)
    
op = []

for ind in range(len(bucket)):
    op.extend(sorted(bucket[ind]))

print(op)
