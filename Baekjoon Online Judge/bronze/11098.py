for _ in range(int(input())):
    players = [input().split() for _ in range(int(input()))]
    print(max(players, key=lambda x: int(x[0]))[1])
