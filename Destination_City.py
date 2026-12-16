# Given a list of paths where paths[i] = [cityA, cityB], find the destination city that has no outgoing path.
# Time Complexity = O(n), Space Complexity = O(n)
# Leetcode = 1436

n = int(input("Enter the number of paths: "))

paths = []

for i in range(n):
    path = list(input("Enter source and destination: ").split())
    paths.append(path)

destinations = set()

for source, destination in paths:
    destinations.add(source)

for source, destination in paths:
    if destination not in destinations:
        print(destination)
        break
