# Binary Search algorithm
# Time Complexity = O(log n), Space Complexity = O(log n)

def binarysearch(arr, target, start, end, mid):

    if start > end:
        print(-1)

    elif arr[mid] == target:
        print(mid)

    elif arr[mid] > target:
        end = mid - 1
        mid = (start + end) // 2
        binarysearch(arr, target, start, end, mid)

    elif arr[mid] < target:
        start = mid + 1
        mid = (start + end) // 2
        binarysearch(arr, target, start, end, mid)


nums = list(map(int, input("Enter the Array:").split()))
target = int(input("Enter the target:"))

start = 0
end = len(nums) - 1
mid = (start + end) // 2
binarysearch(nums, target, start, end, mid)
