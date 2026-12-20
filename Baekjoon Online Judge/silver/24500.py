N = int(input())

M = (1 << N.bit_length()) - 1

if N == M:
    print(1)
    print(N)
else:
    print(2)
    print(M ^ N)
    print(N)
