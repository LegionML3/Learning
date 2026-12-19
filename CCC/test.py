from sys import stdin

n, b = map(int, stdin.readline().split())
c = list(map(int, stdin.readline().split()))
l = 0
cost = 0
longest = 0
for r in range(n):
    cost += c[r]
    while cost > b:
        cost -= c[l]
        l += 1
    longest = max(longest, r - l + 1)

print(longest)