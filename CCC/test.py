from collections import deque

rows, columns = map(int, input().split())
grid = [input().strip() for _ in range(rows)]

directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

distance = [[-1] * columns for _ in range(rows)]
spark = [[-1] * columns for _ in range(rows)]

q_dis = deque()
q_spk = deque()

for i in range(rows):
    for j in range(columns):
        if grid[i][j] == 'S':
            spark[i][j] = 0
            q_spk.append((i, j))
        elif grid[i][j] == 'A':
            distance[i][j] = 0
            q_dis.append((i, j))
        elif grid[i][j] == 'E':
            end_x, end_y = i, j

while len(q_spk) > 0:
    r, c = q_spk.popleft()
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < columns:
            if grid[nr][nc] != '#' and spark[nr][nc] == -1:
                spark[nr][nc] = spark[r][c] + 2
                q_spk.append((nr, nc))

while len(q_dis) > 0:
    r, c = q_dis.popleft()
    t = distance[r][c] + 1
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < columns:
            safe = t < spark[nr][nc] or spark[nr][nc] == -1
            if grid[nr][nc] != '#' and distance[nr][nc] == -1 and safe:
                distance[nr][nc] = distance[r][c] + 1
                q_dis.append((nr, nc))

ans = distance[end_x][end_y]

print(ans if ans >= 0 else -1)

#soltuion