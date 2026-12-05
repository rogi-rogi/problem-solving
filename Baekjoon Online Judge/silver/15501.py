if __name__ == '__main__':
    N = int(input())
    A = [*map(int, input().split())]
    B = [*map(int, input().split())]
    
    start = B.index(A[0])
    aligned_b = B[start:] + B[:start]
    
    reversed_b = aligned_b[:1] + aligned_b[:0:-1]
    print('good puzzle' if A == aligned_b or A == reversed_b else 'bad puzzle')
