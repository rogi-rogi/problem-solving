if __name__ == '__main__':
    N = int(input())
    
    answer = [(N - 1) ** 2]
    for vertex in range(2, N + 1):
        answer.append(f'1 {vertex}')
        
    print(*answer, sep='\n')
