# Given an alphanumeric string s, find the second largest distinct numerical digit.
# Time Complexity = O(n), Space Complexity = O(1)
# Leetcode = 1796

s = input("Enter the string: ")

digits = set()

for ch in s:
    if ch.isdigit():
        digits.add(int(ch))

digits = sorted(digits, reverse=True)

if len(digits) < 2:
    print(-1)
else:
    print(digits[1])
