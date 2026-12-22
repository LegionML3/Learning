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