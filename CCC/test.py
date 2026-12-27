from sys import stdin

s = stdin.readline().strip()
c = stdin.readline().strip()
ans = False
for i in range(len(c)):
    if c in s:
        ans = True
        break
    c = c[1:] + c[:1]

print('yes' if ans else 'no')