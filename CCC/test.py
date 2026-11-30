#J3 Climb — Step 3: Grid / 2D Neighbor & Occupancy Count

n = int(input())

a = [input() for _ in range(n)]

ans = 0

direction = [(1, 0), (0, 1), (-1, 0), (0, -1)]

for i in range(n):
    for j in range(n):
        if a[i][j] == '#':
            count = 0
            # for every direction (4)
            for di, dj in direction:
                ni = i + di
                nj = j + dj
                # bound check
                if 0 <= ni < n and 0 <= nj < n:
                    if a[ni][nj] == '#':
                        count += 1
                        
            if count >= 2:
                ans += 1
print(ans)