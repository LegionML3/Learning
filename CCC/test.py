from sys import stdin

n, t = map(int, stdin.readline().split())
s = list(stdin.readline().strip())
swaps = 0
for time in range(t):
    i = 0
    while i < n - 1:
        if s[i] == 'F' and s[i+1] == 'S':
            s[i], s[i+1] = s[i+1], s[i]
            swaps += 1
            i += 2
        else:
            i += 1

print(''.join(s))
print(swaps)