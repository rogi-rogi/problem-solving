from sys import stdin
from collections import deque

input = stdin.readline


def init(value):
    for _ in range(int(input())):
        X1, Y1, X2, Y2 = map(int, input().split())
        if X1 > X2:
            X1, X2 = X2, X1
        if Y1 > Y2:
            Y1, Y2 = Y2, Y1
            
        for i in range(X1, X2 + 1):
            for j in range(Y1, Y2 + 1):
                board[i][j] = value
                
                
def bfs():
    dq = deque([(0, 0, 0)])
    board[0][0] = DEAD
    D = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    while dq:
        x, y, cost = dq.popleft()
        
        if x == 500 and y == 500:
            return cost
            
        for dx, dy in D:
            nx, ny = x + dx, y + dy
            
            if not (0 <= nx <= 500 and 0 <= ny <= 500):
                continue
            
            if board[nx][ny] == DEAD:
                continue
            
            if board[nx][ny] == SAFE:
                dq.appendleft((nx, ny, cost))
            else:
                dq.append((nx, ny, cost + 1))
                
            board[nx][ny] = DEAD
    return -1


if __name__ == '__main__':
    SAFE = 0
    WARNING = 1
    DEAD = 2
    
    board = [[SAFE] * 501 for _ in range(501)]
    init(WARNING)
    init(DEAD)
    
    print(bfs())
