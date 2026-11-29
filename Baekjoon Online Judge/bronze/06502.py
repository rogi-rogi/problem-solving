import sys


if __name__ == '__main__':
    answer = []
    for case, line in enumerate(sys.stdin, start=1):
        values = list(map(int, line.split()))
        if values[0] == 0:
            break
        
        r, w, h = values
        if w**2 + h**2 <= (2 * r)**2:
            answer.append(f"Pizza {case} fits on the table.")
        else:
            answer.append(f"Pizza {case} does not fit on the table.")
        
    print(*answer, sep='\n')