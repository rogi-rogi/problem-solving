import sys


if __name__ == '__main__':
    input()
    _, _, r_p, c_p = map(int, input().split())
    
    count = 0
    for line in sys.stdin:
        count += line.count('P') 
    
    print(1 if count < r_p * c_p else 0)
