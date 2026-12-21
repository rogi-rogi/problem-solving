N, K = map(int, input().split())
A = [*map(int, input().split())]

chocolate_count = sum(A) - A[0] * N
day_count = N - A.count(A[0])

print(chocolate_count, day_count)
