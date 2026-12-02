import sys
n = int(sys.stdin.readline())

scores = [int(sys.stdin.readline()) for _ in range(n)]

unique = set()

for num in scores:
    if not num in unique:
        unique.add(num)

third = sorted(unique)[-3]

print(third, scores.count(third))
