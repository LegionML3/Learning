from sys import stdin

n, k = map(int, stdin.readline().split())
s = stdin.readline().strip()

l = 0
longest = 0
current_k = 0
for r in range(n):
    if s[r] == 'X':
        current_k += 1

    while current_k > k:
        if s[l] == 'X':
            current_k -= 1
        l += 1

    longest = max(longest, r - l + 1)

print(longest)