# Given two strings ransomNote and magazine, check whether ransomNote can be constructed using the letters from magazine.
# Each letter in magazine can only be used once.
# Time Complexity = O(n + m), Space Complexity = O(1)
# Leetcode = 383

ransomNote = input("Enter the ransom note: ")

magazine = input("Enter the magazine: ")

char_count = {}

for i in magazine:
    char_count[i] = char_count.get(i, 0) + 1

can_construct = True

for i in ransomNote:
    if char_count.get(i, 0) > 0:
        char_count[i] -= 1
    else:
        can_construct = False
        break

print(can_construct)
