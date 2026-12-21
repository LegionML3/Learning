from sys import stdin
import heapq

n, m = map(int, stdin.readline().split())
a = list(map(int, stdin.readline().strip().split()))
heapq.heapify(a)

for i in range(m):
    m = heapq.heapreplace(a, a[0] + 1)  
    print(m)