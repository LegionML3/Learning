import sys

n = int(sys.stdin.readline())

q = [sys.stdin.readline().strip() for _ in range(n)]

pos = [0, 0]
slimed_out = set()
slimed_out.add((0, 0))

count = 0
for item in q:
    c, num = item[:1], int(item[1:])

    for i in range(num):
        if c == 'S':
            pos[1] -= 1
        elif c == 'N':
            pos[1] += 1
        elif c == 'W':
            pos[0] -= 1
        elif c == 'E':
            pos[0] += 1

        if (pos[0], pos[1]) in slimed_out:
            count += 1
        else:
            slimed_out.add((pos[0], pos[1]))

print(count)