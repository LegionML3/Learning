# J4 Warmup: Forest Spread & Decay ($K$ Rounds)

n, rounds = map(int, input().split())
ans = 0
a = [input().strip() for _ in range(n)]

d = [(0, -1), (0, 1), (1, 0), (-1, 0)]
for k in range(rounds):
    new = [['.'] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            count = 0
            for dr, dc in d:

                nr = r + dr
                nc = c + dc
                if 0 <= nr < n and 0 <= nc < n:
                    if a[nr][nc] == 'T':
                        count += 1

            if a[r][c] == '.':
                if count >= 2:
                    new[r][c] = 'T'
                else:
                    new[r][c] = '.'

            else:
                if count >= 4:
                    new[r][c] = '.'
                else:
                    new[r][c] = 'T'
    a = new

for i in range(n):
    for j in range(n):
        if a[i][j] == 'T':
            ans += 1

print(ans)        