from sys import stdin

n = int(stdin.readline())
s = list(map(int, stdin.readline().split()))

P = [0]
count = 0
for i in range(n):
    P.append(P[i] + s[i])

for r in range(1, n+1):
    if P[r] - P[r - 1] < 0: count += 1

print(count)