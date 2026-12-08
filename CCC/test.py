from collections import deque

rows, columns = map(int, input().split())
grid = [input().strip() for _ in range(rows)]
fire = [[-1] * columns for _ in range(rows)]
distance = [[-1] * columns for _ in range(rows)]
directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

q_fire = deque()
q_distance = deque()

for row in range(rows):
    for column in range(columns):
        if grid[row][column] == 'F':
            q_fire.append((row, column))
            fire[row][column] = 0
        elif grid[row][column] == 'A':
            q_distance.append((row, column))
            distance[row][column] = 0
        elif grid[row][column] == 'E':
            end_r, end_c = row, column

while len(q_fire) > 0:
    r, c = q_fire.popleft()
    for dr, dc in directions:
        nr, nc = r+dr, c+dc
        if 0 <= nr < rows and 0 <= nc < columns:
            if grid[nr][nc] != '#' and fire[nr][nc] == -1:
                fire[nr][nc] = fire[r][c] + 1
                q_fire.append((nr, nc))

while len(q_distance) > 0:
    r, c = q_distance.popleft()
    time = distance[r][c] + 1
    for dr, dc in directions:
        nr, nc = r+dr, c+dc

        if 0 <= nr < rows and 0 <= nc < columns:
            safe = (fire[nr][nc] > time or fire[nr][nc] == -1) # or and area where no fire is
            if grid[nr][nc] != '#' and distance[nr][nc] == -1 and safe:
                distance[nr][nc] = distance[r][c] + 1
                q_distance.append((nr, nc))

ans = distance[end_r][end_c]

print(ans if ans >= 0 else -1)

