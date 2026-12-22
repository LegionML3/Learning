from sys import stdin

cases = int(stdin.readline())

for case in range(cases):
    n = int(stdin.readline())
    a = list(map(int, stdin.readline().split()))

    i = 0
    print()
    end_s = 0
    while len(a) != 1:
        new = []
        while i < n - 1:
            print(a[i], a[i+1])
            end_s = max(a[i], a[i+1]) - 1
            new.append(end_s)
            print(end_s)
            i += 2
        print(new)
        a = new
        a = [1]
        
    print()