from bisect import bisect_left, bisect_right
from collections import defaultdict
from sys import stdin

input = stdin.readline


if __name__ == '__main__':
    s = input().strip()
    positions = defaultdict(list)

    for index, char in enumerate(s):
        positions[char].append(index)

    answers = []
    for _ in range(int(input())):
        char, left, right = input().split()
        indices = positions[char]

        start = bisect_left(indices, int(left))
        end = bisect_right(indices, int(right))
        answers.append(str(end - start))

    print('\n'.join(answers))
