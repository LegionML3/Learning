from sys import stdin
n = int(stdin.readline())

s = [list(map(int, stdin.readline().split())) for _ in range(n)]
seen = set()



def get_rotations(a):
    reversed_a = a[::-1]
    views = []
    double = a+a
    rev_double = reversed_a + reversed_a
    for start in range(6):
        views.append(tuple(double[start:start+6]))
        views.append(tuple(rev_double[start:start+6]))

    return min(views)

for line in s:
    v = get_rotations(line)
    if v in seen:
        print('Twin snowflakes found.')
        break
    seen.add(v)
else:
    print("No two snowflakes are alike.")