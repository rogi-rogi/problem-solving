from sys import stdin


input = stdin.readline

if __name__ == '__main__':
    for _ in range(int(input())):
        M, N = map(int, input().split())
        answer = ['1']
        
        for row in range(M):
            answer.append(f'({row},0)')
            
        for step in range(M):
            row = M - 1 - step
            if step % 2 == 0:
                cols = range(1, N)
            else:
                cols = range(N - 1, 0, -1)
                
            for col in cols:
                answer.append(f'({row},{col})')
                
        print('\n'.join(answer))
