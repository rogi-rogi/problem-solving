from sys import stdin


input=stdin.readline


def area(a, b, c):
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))


if __name__ == '__main__':
    A = tuple(map(int, input().split()))
    B = tuple(map(int, input().split()))
    C = tuple(map(int, input().split()))
    
    total = area(A, B, C)
    count = 0
    
    for _ in range(int(input())):
        P = tuple(map(int, input().split()))
        if area(P, A, B) + area(P, B, C) + area(P, C, A) == total:
            count += 1
    
    print(total / 2)
    print(count)
