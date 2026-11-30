#J3 Climb — Step 3: Grid / 2D Neighbor & Occupancy Count
import sys

n = int(sys.stdin.readline())

a = [input() for _ in range(n)]

ans = 0
for i in range(1, len(a) - 1):
    for j in range(1, len(a[i]) - 1):
        count = 0
        #a[i][j] is cell thats not at the border
        if a[i][j] == '#':
            #up
            if a[i - 1][j] == '#':
                count += 1
            #down
            if a[i + 1][j] == '#':
                count += 1
            #left
            if a[i][j - 1] == '#':
                count += 1
            #right
            if a[i][j - 1] == '#':
                count += 1

            if count >= 2:
                ans += 1

print(ans)