from sys import stdin
n = int(stdin.readline())
a = [list(map(int, stdin.readline().split())) for _ in range(n)]

a.sort(key=lambda a: a[1])
last_end = -1
count = 0
for s, e in a:
    if s >= last_end:
        count += 1
        last_end = e

print(count)