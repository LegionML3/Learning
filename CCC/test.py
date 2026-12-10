from collections import deque

rows, columns = map(int, input().split())
directions = [(0, 1), (0, 1), (-1, 0), (0, -1)]
q_dis = deque()
q_spk = deque()
grid = [input().strip() for _ in range(rows)]

#make the spark grid update + 2 instead of 1