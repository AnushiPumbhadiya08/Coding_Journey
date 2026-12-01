# Bucket Sort
# Time Complexity = O(n log n), Space Complexity = O(n)

nums = list(map(int, input("Enter the List :").split()))

# Empty Buckets
bucket = [[] for _ in range(len(nums))]

# Range of each buckets
key = ((max(nums) - min(nums) + 1) / len(nums))

# Inserting list to buckets
for i in nums:
    B_ind = int((i - min(nums)) / key) # - min(nums) because we don't want 1st bucket(always empty) and need to add 1 more bucket for max(nums)
    
    bucket[B_ind].append(i)
    
op = []

for ind in range(len(bucket)):
    op.extend(sorted(bucket[ind]))

print(op)
