from sys import stdin

n, max_h = map(int, stdin.readline().split())
s = stdin.readline().strip()

l = 0
count = 0
current = 0

for r in range(n):
    if s[r] == 'H':
        current += 1

    while current > max_h:
        if s[l] == 'H':
            current -= 1
        l += 1

    count += r - l + 1

print(count)
#Motivation