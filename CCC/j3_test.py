from sys import stdin
n, k = map(int, stdin.readline().split())
a = list(map(int, stdin.readline().split()))

l = 0
count = 0
p = [0]
for r in range(n):
    count += a[r]
    p.append(count)
    print(p[r] - p[l])
print(p)
