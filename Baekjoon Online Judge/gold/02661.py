def is_valid(S):
    for i in range(1, len(S) // 2 + 1):
        if S[-i:] == S[-2*i:-i]:
            return False
    return True


def bt(S):
    if len(S) == N:
        print(S)
        exit(0)
        
    for num in '123':
        if is_valid(S + num):
            bt(S + num)
    

N = int(input())
bt('')
