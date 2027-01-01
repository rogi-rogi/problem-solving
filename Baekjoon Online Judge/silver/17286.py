from itertools import permutations
from math import dist


yumi = tuple(map(int, input().split()))
people = [tuple(map(int, input().split())) for _ in range(3)]

answer = float('inf')

for a, b, c in permutations(people):
    distance = dist(yumi, a) + dist(a, b) + dist(b, c)
    answer = min(answer, distance)

print(int(answer))
