# Practice Problem: Sheltered Empty Spaces
n = int(input().strip())
a = [input().strip() for _ in range(n)]
ans = 0
dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
for r in range(n):
    for c in range(n):
        if a[r][c] == '.':
            count = 0
            for dr, dc in dirs:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < n and 0 <= nc < n:
                    if a[nr][nc] == '#':
                        count += 1
            if count >= 2:
                ans += 1

print(ans)