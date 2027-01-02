from sys import stdin
m, n, k = map(int, stdin.readline().split())
s = stdin.readline().strip()
directions = [(1, 0), (0, -1), (-1, 0), (0, 1)]
heading = 0 # east
dir_maps = {
    0: 'E',
    1: 'S',
    2: 'W',
    3: 'N'
}
pos = [0, 0]
pads = set(tuple(map(int, stdin.readline().split())) for _ in range(n))
def updateHeading(val):
    if heading + val > 3:
        return 0
    elif heading + val < 0:
        return 3
    else:
        return heading + val



for i in range(k):
    on_pad = False
    for c in s:
        if c == 'F':
            pos[0] += directions[heading][0]
            pos[1] += directions[heading][1]
            if tuple(pos) in pads:
                on_pad = True
        if c == 'R':
            if on_pad:
                heading = updateHeading(-1)
                on_pad = False
            else:
                heading = updateHeading(1)

        if c == 'L':
            if on_pad:
                heading = updateHeading(1)
                on_pad = False
            else:
                heading = updateHeading(-1)
                
    print(pos[0], pos[1], dir_maps[heading])

