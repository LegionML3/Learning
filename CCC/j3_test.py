from sys import stdin
n, k = map(int, stdin.readline().split())
a = list(map(int, stdin.readline().split()))
P = [0]
for i in range(n):
    P.append(P[i] + a[i])
count = 0

for l in range(n - k + 1):
    r = l + k - 1
    window_val = P[r+1] - P[l]
    if window_val == k:
        count += 1