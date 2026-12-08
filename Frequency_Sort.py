# Given an array of integers, use a HashMap to count the frequency of each element and Shell Sort to arrange elements in descending order of frequency, breaking ties by ascending numerical order.
# Time Complexity = O(n²), Space Complexity = O(n)

nums = list(map(int, input("Enter the list : ").split()))

def frequency(arr):

    freq = {}

    for num in arr:

        if num in freq:
            freq[num] += 1

        else:
            freq[num] = 1

    return freq


def shell_sort(arr, freq):

    n = len(arr)
    gap = n // 2

    while gap > 0:

        for i in range(gap, n):

            temp = arr[i]
            j = i

            while j >= gap:

                if freq[arr[j-gap]] < freq[temp]:
                    arr[j] = arr[j-gap]
                    j -= gap

                elif freq[arr[j-gap]] == freq[temp] and arr[j-gap] > temp:
                    arr[j] = arr[j-gap]
                    j -= gap

                else:
                    break

            arr[j] = temp

        gap //= 2

    return arr

freq = frequency(nums)

nums = shell_sort(nums, freq)

print("Frequency :", freq)
print("Sorted array :", nums)
