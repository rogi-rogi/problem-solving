from sys import stdin


input = stdin.readline

def find_direction(board, top, left, size):
    bottom = top + size - 1
    right = left + size - 1

    candidates = [
        (top, left + 1, "UL"),
        (top, right - 1, "UR"),
        (bottom, left + 1, "DL"),
        (bottom, right - 1, "DR"),
        (top + 1, left, "LU"),
        (bottom - 1, left, "LD"),
        (top + 1, right, "RU"),
        (bottom - 1, right, "RD"),
    ]
    
    for row, col, direction in candidates:
        if board[row][col] == ".":
            return direction
            
            
if __name__ == "__main__":
    N = int(input())
    board = [input().strip() for _ in range(N)]
    answer = []

    skip = [{} for _ in range(N)]
    for row in range(N):
        col = 0
        while col < N:
            if col in skip[row]:
                col = skip[row][col]
                continue
            if board[row][col] == ".":
                col += 1
                continue
            
            size = 5
            while col + size < N and board[row][col + size] == "#":
                size += 4
            c_row = row + size // 2 + 1
            c_col = col + size // 2 + 1
            answer.append((c_row, c_col, size, find_direction(board, row, col, size)))
            
            next_col = col + size
            for r in range(row + 1, row + size):
                skip[r][col] = next_col
            col = next_col
            
    lines = [str(len(answer))]
    for row, col, size, direction in sorted(answer):
        lines.append(f"{row} {col} {size} {direction}")
    
    print(*lines, sep='\n')
