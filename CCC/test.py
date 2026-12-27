from sys import stdin
n = int(stdin.readline())
x_a = []
y_a = []
for line in range(n):
    x, y = map(int, stdin.readline().split(','))
    x_a.append(x)
    y_a.append(y)

max_x = 0
max_y = 0
min_x = x_a[0]
min_y = y_a[0]
for num in x_a:
    if num > max_x:
        max_x = num
    if num < min_x:
        min_x = num

for num in y_a:
    if num > max_y:
        max_y = num
    if num < min_y:
        min_y = num

print(f'{min_x - 1},{min_y - 1}')
print(f'{max_x + 1},{max_y + 1}')