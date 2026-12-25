# Sort an array of pairs using Selection sort
# Time Complexity = O(n²), Space Complexity = O(1)

li = []

n = int(input("Enter the Number of Pairs:"))

for i in range(n):
    a, b = map(int, input("Enter Pair:").split())
    li.append((a, b))

for i in range(len(li)):
    small = i

    for j in range(i+1, len(li)):
        if li[small][0] > li[j][0]:
            small = j

    li[i], li[small] = li[small], li[i]

print(li)
