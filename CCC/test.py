from collections import deque

rows, columns = map(int, input().split())
grid = [input().strip() for _ in range(rows)]
distance = [[-1] * columns for _ in range(rows)]
water = [[-1] * columns for _ in range(rows)]

end_r, end_c = rows - 1, columns - 1

q = deque()
q.append((0, 0))
distance[0][0] = 0

water_q = deque()

directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
for row in range(rows):
    for column in range(columns):
        if grid[row][column] == 'W':
            water_q.append((row, column))
            water[row][column] = 0

while len(water_q) > 0:
    r, c = water_q.popleft()
    for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < columns:
            if grid[nr][nc] != "#" and water[nr][nc] == -1:
                water[nr][nc] = water[r][c] + 1
                water_q.append((nr, nc))

while len(q) > 0:
    r, c = q.popleft()
    t = distance[r][c] + 1
    for dr, dc in directions:
        nr, nc = r+dr, c+dc
        if 0 <= nr < rows and 0 <= nc < columns:
            safe = (water[nr][nc] > t or water[nr][nc] < 0)
            if grid[nr][nc] != '#' and distance[nr][nc] == -1 and safe:
                distance[nr][nc] = distance[r][c] + 1
                q.append((nr, nc))

ans = distance[end_r][end_c]

print(ans if ans >= 0 else -1)