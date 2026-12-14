input()

s = list(map(int, input().strip().split()))

l = 0
zeros = 0
max_zeros = 1
longest = 0
for r in range(len(s)):
    if s[r] == 0:
        zeros += 1

    while zeros > max_zeros:
        if s[l] == 0:
            zeros -= 1
        l += 1
    longest = max(longest, r - l + 1)

print(longest)