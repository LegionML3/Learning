import sys

n = int(sys.stdin.readline())
s = sys.stdin.readline().strip()
pos = 0
ans = False

for i in range(n):
    if s[i] == 'R':
        pos += 1
    elif s[i] == 'L':
        pos -= 1

    if i > 0 and pos == 0:
        ans = True

print('YES' if ans else 'NO') 