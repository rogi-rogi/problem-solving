def recursion(s, left, right, calls=1):
    if left >= right:
        return 1, calls
    if s[left] != s[right]:
        return 0, calls
    return recursion(s, left + 1, right - 1, calls + 1)
    
    
if __name__ == '__main__':
    for _ in range(int(input())):
        s = input().strip()
        print(*recursion(s, 0, len(s) - 1))