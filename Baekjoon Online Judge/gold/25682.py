from sys import stdin

input = stdin.readline


if __name__ == '__main__':
    N, M, K = map(int, input().split())
    
    prefix = [[0] * (M + 1) for _ in range(N + 1)]
    
    for row in range(N):
        line = input().strip()
        row_sum = 0
        
        for col, color in enumerate(line):
            expected_color = 'W' if (row + col) % 2 == 0 else 'B'
            if color != expected_color:
                row_sum += 1
                
            prefix[row + 1][col + 1] = prefix[row][col + 1] + row_sum
    
    
    answer = K * K
    for row in range(N - K + 1):
        top = prefix[row]
        bottom = prefix[row + K]
        
        for col in range(M - K + 1):
            mismatch = bottom[col + K] - top[col + K] - bottom[col] + top[col]
            answer = min(answer, mismatch, K * K - mismatch)
            
    print(answer)
