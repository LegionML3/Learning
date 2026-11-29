#J3 Climb — Step 2: Run-Length & Pattern Compression
import sys
sys.stdin.readline()

s = sys.stdin.readline().strip()

ans = ''
count = 1
for i in range(len(s) - 1):
    if s[i] == s[i+1]:
        count += 1
    else:
        ans += f'{count} {s[i]} '
        count = 1

ans += f'{count} {s[-1]}'

print(ans)