# Given a pattern and a string s, check whether the words in s follow the same pattern.
# Time complexity = O(n), Space complexity = O(n)

pattern = input("Enter the pattern :")
s = input("Enter the string :")

words = s.split()

seen = {}

if len(pattern) != len(words):
    print(False)
else:
    for i in range(len(pattern)):
        if pattern[i] in seen:
            if seen[pattern[i]] != words[i]:
                print(False)
                break
        else:
            seen[pattern[i]] = words[i]

    else:
        if len(set(seen.values())) == len(seen):
            print(True)
        else:
            print(False)
