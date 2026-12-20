from sys import stdin
n, k_u = map(int, stdin.readline().split())
s = stdin.readline().strip()


def atMost(k):
    l = 0
    curr_k = 0
    count = 0
    for r in range(n):
        if s[r] == 'H':
            curr_k += 1

        while curr_k > k:
            if s[l] == 'H':
                curr_k -= 1
            l += 1
        count += r - l + 1
    return count

ans = atMost(k_u) - atMost(k_u - 1)
print(ans)