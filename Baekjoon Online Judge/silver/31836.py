N = int(input())

A, B = [], []

if N % 3 == 2:
    A.append(1)
    B.append(2)

for i in range(N % 3 + 1, N + 1, 3):
    A.extend([i, i + 1])
    B.append(i + 2)

print(len(A))
print(*A)
print(len(B))
print(*B)
