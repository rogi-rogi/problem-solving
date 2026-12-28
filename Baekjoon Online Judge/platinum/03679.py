from sys import stdin


input = stdin.readline


def ccw(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


if __name__ == '__main__':
    for _ in range(int(input())):
        N, *arr = map(int, input().split())
        points = [(arr[2 * i], arr[2 * i + 1], i) for i in range(N)]
        points.sort()
        
        A, B = points[0], points[-1]
        
        upper = []
        lower = []
        
        for P in points[1:-1]:
            if ccw(A, B, P) > 0:
                upper.append(P)
            else:
                lower.append(P)
                
        if not upper:
            upper = [p for p in lower if ccw(A, B, p) == 0]
            lower = [p for p in lower if ccw(A, B, p) < 0]
            
        result = [A] + lower + [B] + upper[::-1]
        
        print(*(p[2] for p in result))
