from collections import deque
slime = set()
slime.add((0, 0))
position = [0, 0]
q = deque()
slime_count = 0

for _ in range(int(input())):
    command = input().strip()
    c, n = command[:1], command[1:] 
    q.append((c, n))

while len(q) > 0:
    c, n_raw = q.popleft()
    n = int(n_raw)
    for i in range(n):
        if c == 'S': position[1] -= 1
        elif c == 'N': position[1] += 1
        elif c == 'W': position[0] -= 1
        elif c == 'E': position[0] += 1
        #position update
        if (position[0], position[1]) in slime:
            slime_count += 1
        else:
            slime.add((position[0], position[1]))

print(slime_count)