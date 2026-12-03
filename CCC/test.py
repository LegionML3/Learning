from collections import deque

rows, columns = map(int, input().split())

grid = [input().strip() for _ in range(rows)]

directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

visited = [[False] * columns for _ in range(rows)]
q = deque()
q.append((0, 0))
visited[0][0] = True
count = 0
while len(q) > 0:
    r, c = q.popleft()
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < columns:
            if grid[nr][nc] == '.' and visited[nr][nc] == False:
                q.append((nr, nc))
                visited[nr][nc] = True
    count += 1
print(count)