def solve(A):
    drop = -1
    
    for i in range(N - 1):
        if A[i] > A[i + 1]:
            if drop != -1:
                return 0
            drop = i
            
    if drop == -1:
        return N
        
    i = drop
    answer = 0
    
    if i == 0 or A[i - 1] <= A[i + 1]:
        answer += 1
    if i + 1 == N - 1 or A[i] <= A[i + 2]:
        answer += 1
    return answer


if __name__ == "__main__":
    N = int(input())
    A = [*map(int, input().split())]
    print(solve(A))
