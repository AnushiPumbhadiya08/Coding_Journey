# Given a wall represented by rows of bricks, find the minimum number of bricks crossed by a vertical line.
# Time Complexity = O(n), Space Complexity = O(m)
# Leetcode = 554

wall = []

r = int(input("Enter the number of rows: "))

for i in range(r):
    row = list(map(int, input(f"Enter row {i+1}: ").split()))
    wall.append(row)

edge_count = {}

for row in wall:
    current_sum = 0

    for brick in row[:-1]:
        current_sum += brick
        edge_count[current_sum] = edge_count.get(current_sum, 0) + 1

max_edges = max(edge_count.values(), default=0)

total = r - max_edges

print(total)
