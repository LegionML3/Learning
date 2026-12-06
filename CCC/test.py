from collections import deque

rows, columns = map(int, input().strip().split())
grid = [input().strip() for _ in range(rows)]
distance = [[-1] * columns for _ in range(rows)]
directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
q = deque()

for r in range(rows):
    for c in range(columns):
        if grid[r][c] == 'S':
            distance[r][c] = 0
            q.append((r, c))


while len(q) > 0:
    r, c = q.popleft()
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < columns:
            if not grid[nr][nc] == '#' and distance[nr][nc] == -1:
                distance[nr][nc] = distance[r][c] + 1
                q.append((nr, nc))


ans = distance[rows - 1][columns - 1]
print(ans if ans >= 0 else -1)