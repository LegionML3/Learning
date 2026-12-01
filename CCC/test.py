# Practice Problem: Crowned Minesweeper Cells
rows, columns = map(int, input().strip().split())

a = [input().strip() for _ in range(rows)]

d = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, 1), (-1, -1), (1, -1)]

ans = 0
for r in range(rows):
    for c in range(columns):
        if a[r][c] == '.':
            count = 0
            for dr, dc in d:
                nr = r + dr
                nc = c + dc
                # if the cell is inbound and the neighbor is "*" count + 1
                if 0 <= nr < rows and 0 <= nc < columns:
                    if a[nr][nc] == "*":
                        count += 1
            if count > 3:
                ans += 1
                    
print(ans)