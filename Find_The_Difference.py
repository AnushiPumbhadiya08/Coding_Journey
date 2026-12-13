# Find the extra character added to string t compared to string s using HashMap.
# Time Complexity = O(n), Space Complexity = O(n)

s = input("Enter the first string: ")
t = input("Enter the second string: ")

freq = {}

for i in s:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

for i in t:
    if i in freq:
        freq[i] -= 1
    else:
        freq[i] = 1

for i in freq:
    if freq[i] > 0:
        continue

    if freq[i] < 0:
        print("Extra character:", i)
        break
