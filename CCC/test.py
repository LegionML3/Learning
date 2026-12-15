import sys

n = int(sys.stdin.readline())
a = [sys.stdin.readline().strip() for _ in range(n)]

left = 0
p_count = 0
longest = 0

for r in range(len(a)):
    if a[r] == 'P':
        p_count += 1
    
    while p_count > 1:
        if a[left] == 'P':
            p_count -= 1
        left += 1

    longest = max(longest, r - left + 1)
    if p_count == 0:
        longest -= 1

    
print(longest)