n, t = map(int, input().split())
s = list(input().strip())

for time in range(t):
    i = 0

    while i < n - 1:
        if s[i] == 'E' and s[i+1] == 'W':
            s[i], s[i+1] = s[i+1], s[i]
            i += 2
        else:
            i += 1

print(''.join(s))