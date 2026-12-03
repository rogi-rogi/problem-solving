from sys import stdin

input=stdin.readline


if __name__ == '__main__':
    N = int(input())
    YES = "yes"
    NO = "no"
    
    degree = [0] * (N + 1)
    for _ in range(N - 1):
        a, b = map(int, input().split())
        degree[a] += 1
        degree[b] += 1
    
    answer = []
    for _ in range(int(input())):
        t, k = map(int, input().split())
        if t == 1:
            answer.append(YES if degree[k] >= 2 else NO)
        else:
            answer.append(YES)
            
    print(*answer, sep='\n')
