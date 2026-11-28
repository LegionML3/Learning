#J3 Climb — Step 1: Alternating Turn / Score Ledger
import sys
n = int(sys.stdin.readline().strip())
a = 0
b = 0
for i in range(n):
    inp = sys.stdin.readline().strip()
    if inp == 'A':
        a += 2
        b -= 1
    else:
        b += 2
        a -= 1
    a = max(0, a)
    b = max(0, b)

print(f'{a} {b}')