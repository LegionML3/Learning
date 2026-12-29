from sys import stdin

n, s = map(int, stdin.readline().split())
a = list(map(int, stdin.readline().split()))

P = [0]
for i in range(n):
    P.append(P[i] + a[i])

r = 0
best = n + 1

for l in range(n):
    while r < n and P[r] - P[l] < s:
        r += 1
    if P[r] - P[l] < s:
        break
    length = r - l
    if length < best:
        best = length

print(0 if best == n + 1 else best)