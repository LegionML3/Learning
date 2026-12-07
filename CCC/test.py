from collections import deque

rows, columns = map(int, input().split())
grid = [input().strip() for _ in range(rows)]
distance = [[-1] * columns for _ in range(rows)]
water = [[-1] * columns for _ in range(rows)]
q = deque()
q.append((0, 0))
distance[0][0] = 0
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
for row in range(rows):
    for column in range(columns):
        if grid[row][column] == 'W':
            q.append((row, column))
            water[row][column] = 0

while len(q) > 0:
    r, c = q.popleft()
    for dr, dc in directions:
        nr, nc = r+dr, c+dc
        if 0 <= nr < rows and 0 <= nc < columns:
            if grid[nr][nc] != '#' and water[nr][nc] == -1:
                distance[nr][nc] = distance[r][c] + 1
                water[nr][nc] = water[r][c] + 1
                q.append((nr, nc))

    print(q)





def print_dis():
    for i in distance:
        print(i)
def print_wat():
    for i in water:
        print(i)
print_dis()
print()
print_wat()