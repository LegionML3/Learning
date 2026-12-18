# #Rover Step Log
# pos = 0

# n = int(input())
# s = input()
# ans = False

# for i in range(n):
#     if s[i] == 'L': pos -= 1
#     elif s[i] == 'R': pos += 1
#     if i > 0 and pos == 0:
#         ans = True
#         break

# print('YES' if ans else 'NO')

# # Drone Battery Window
# n, max_wind = map(int, input().strip().split())
# s = input().strip()
# longest = 0
# current_wind = 0
# l = 0
# for r in range(n):
#     if s[r] == 'W':
#         current_wind += 1
#     while current_wind > max_wind:
#         if s[l] == 'W':
#             current_wind -= 1
#         l += 1

#     longest = max(longest, r - l+1)

# print(longest)

# # Beacon Signal Boost
# import sys
# n = int(sys.stdin.readline())
# a = [sys.stdin.readline().strip() for _ in range(n)]
# maximum = 0
# l = 0
# f_nums = 0
# longest = 0
# for r in range(n):
#     if a[r] == 'F':
#         f_nums += 1

#     while f_nums > 1:
#         if a[l] == 'F':
#             f_nums -= 1
#         l += 1
#     longest = max(longest, r - l+1)

# if f_nums == 0:
#     print(longest - 1)
# else:
#     print(longest)

# Wildfire Fronts
import sys
from collections import deque
rows, columns, lines = map(int, sys.stdin.readline().strip().split())
grid = [sys.stdin.readline().strip() for _ in range(rows)]
flame = [[-1] * columns for _ in range(rows)]

delayed = []
for line in range(lines):
    r, c, t = map(int, sys.stdin.readline().strip().split())
    delayed.append((r, c, t))

for i in range(rows):
    for j in range(columns):
        if grid[i][j] == 'F':
            flame[i][j] == 0
            qf.append((i, j, 0 ))
print(grid)
#lock in for CCC
#lock in more