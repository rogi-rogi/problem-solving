if __name__ == '__main__':
    N, M = map(int, input().split())
    nums = [*map(int, input().split())]
    
    S = [0] * M
    S[0] = 1
    r = 0
    answer = 0
    
    for num in nums:
        r = (r + num) % M
        answer += S[r]
        S[r] += 1
        
    print(answer)
