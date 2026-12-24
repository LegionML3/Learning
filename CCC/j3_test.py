n = int(input())
P = [0]
s = list(map(int, input().split()))
for i in range(n):
    P.append(P[i] + s[i])
found = False
for r in range(n):
    if P[r] == P[n] - P[r+1]:
        print(r)
        found = True
        break

if not found: print(-1)