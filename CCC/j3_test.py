<<<<<<< HEAD
lines = int(input())
ans = []
for line in range(lines):
    n = int(input())
    a = list(map(int, input().split()))
    strongest = []
    counter = 0
    i = 0
    while i < n:
        if i > 0:
            counter = max(a[i], counter) - 1
        else:
            counter = a[0]
        i += 1
    strongest.append(counter)
    a.reverse()
    i = 0
    counter += 1
    while i < n:
        if i > 0:
            counter = max(a[i], counter) - 1
        else:
            counter = a[0]
        i += 1
    strongest.append(counter)
    ans.append(max(strongest))

for an in ans:
    print(an)
=======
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
>>>>>>> 520c01d240c7243d17de0ad6871360f4fa8ef33c
