from sys import stdin
n, target = map(int, stdin.readline().split())
b = [tuple(map(int, stdin.readline().split())) for _ in range(n)]
intervals = []
for x, r in b:
    l, r = max(0, x - r), x + r
    intervals.append([l, r])
intervals.sort()

count = 0
covered = 0
i = 0

while covered < target:
    best_end = covered
    while i < n and intervals[i][0] <= covered:
        if intervals[i][1] > best_end:
            best_end = intervals[i][0]
        i += 1

    if best_end == covered:
        print(-1)
        break
    covered = best_end
    count += 1

else:
    print(count)
