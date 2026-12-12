from collections import deque
rows, columns = map(int, input().split())
grid = [input().strip() for _ in range(rows)]

directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

spores = [[-1] * columns for _ in range(rows)]
moves = [[-1] * columns for _ in range(rows)]

q_s = deque()
q_m = deque()

for r in range(rows):
    for c in range(columns):
        element = grid[r][c]
        if element == 'S':
            spores[r][c] = 0
            q_s.append((r, c))
        elif element == 'A':
            moves[r][c] = 0
            q_m.append((r, c))
        elif element == 'E':
            end_r, end_c = r, c

while len(q_s) > 0:
    r, c = q_s.popleft()
    for dr, dc in directions:
        nr, nc = r+dr, c+dc
        if 0 <= nr < rows and 0 <= nc < columns:
            if grid[nr][nc] != '#' and spores[nr][nc] == -1:
                spores[nr][nc] = spores[r][c] + 3
                q_s.append((nr, nc))

while len(q_m) > 0:
    r, c = q_m.popleft()
    t = moves[r][c] + 1
    for dr, dc in directions:
        nr, nc = r+dr, c+dc
        if 0 <= nr < rows and 0 <= nc < columns:
            safe = t < spores[nr][nc] or spores[nr][nc] == -1
            if grid[nr][nc] != '#' and moves[nr][nc] == -1 and safe:
                moves[nr][nc] = moves[r][c] + 1
                q_m.append((nr, nc))

ans = moves[end_r][end_c]

print(ans if ans >= 0 else -1)