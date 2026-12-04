from collections import deque

rows, columns = map(int, input().split())

grid = [input() for _ in range(rows)]
distance = [[-1] * columns for _ in range(rows)]

directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

end = (rows - 1, columns - 1)

q = deque()
q.append((0, 0))
distance[0][0] = 0

reachable = False

while len(q) > 0: 
    r, c = q.popleft()
    if (r, c) == end:
        print(distance[r][c])
        reachable = True
        break

    for dr, dc in directions:
        nr = r + dr
        nc = c + dc
        if 0 <= nr < rows and 0 <= nc < columns:
            if grid[nr][nc] == '.' and distance[nr][nc] < 0:
                distance[nr][nc] = distance[r][c] + 1
                q.append((nr, nc))

if not reachable:
    print(-1)
