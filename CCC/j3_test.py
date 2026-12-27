from sys import stdin
n, k = map(int, stdin.readline().split())
a = list(map(int, stdin.readline().split()))

P = [0]

for i in range(n):
    P.append(P[i] + a[i])

maximum = P[k] - P[0]

for l in range(n - k + 1):
    r = l+k-1
    block_val = P[r+1] - P[l]
    if block_val > maximum:
        maximum = block_val

print(maximum)

#first step make the prefix sum array
#second iterate over 0 - k before n : 0, n - k + 1
#ex a = 0, 1, 2, 3, 4, n = 5, k = 3 -> range(0, 3 (exclusive))
#result iterates over 0, 1, 2 so you can make r = i + k - 1
#third using prefix sum window sum formula P[r+1] - P[l] gives you 
#the block sum