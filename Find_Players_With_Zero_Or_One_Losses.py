# Given an integer array matches where matches[i] = [winner, loser], find players who have not lost any matches and players who have lost exactly one match.
# Time Complexity = O(n log n), Space Complexity = O(n)
# Leetcode = 2225

matches = []

n = int(input("Enter the number of matches: "))

for i in range(n):
    winner, loser = map(int, input("Enter winner and loser: ").split())
    matches.append([winner, loser])

losses = {}

for winner, loser in matches:

    losses[winner] = losses.get(winner, 0)

    losses[loser] = losses.get(loser, 0) + 1

zero_losses = []
one_loss = []

for player in losses:

    if losses[player] == 0:
        zero_losses.append(player)

    elif losses[player] == 1:
        one_loss.append(player)

zero_losses.sort()
one_loss.sort()

print([zero_losses, one_loss])
