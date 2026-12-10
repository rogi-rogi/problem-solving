if __name__ == "__main__":
    N = int(input())
    A = [*map(int, input().split())]
    B = [*map(int, input().split())]
    
    A.sort()
    B.sort()
    
    i = j = 0
    matched = 0
    
    while i < N and j < N:
        if A[i] == B[j]:
            matched += 1
            i += 1
            j += 1
        elif A[i] < B[j]:
            i += 1
        else:
            j += 1
            
    print(N - matched)
