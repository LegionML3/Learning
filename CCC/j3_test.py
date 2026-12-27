from sys import stdin
n, k = map(int, stdin.readline().split())
a = list(map(int, stdin.readline().split()))

P = [0]

for i in range(n):
    P.append(P[i] + a[i])

maximum = P[k] - P[0]

for l in range(n - k + 1):
    r = l+k-1
    block_val = P[r+1] - P[l]
    if block_val > maximum:
        maximum = block_val

print(maximum)