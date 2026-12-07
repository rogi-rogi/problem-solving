if __name__ == '__main__':
    N = int(input())
    A = [*map(int, input().split())]
    
    odd_sum = sum(A[::2])
    even_sum = sum(A[1::2])
    diff = odd_sum - even_sum
    
    if N == 3 and diff > 0:
        print(-1)
    else:
        print(abs(diff))
