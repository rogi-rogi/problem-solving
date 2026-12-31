N = int(input())
A = [*map(int, input().split())]

if sum(x % 2 for x in A) == (N + 1) // 2:
    print(1)
else:
    print(0)
