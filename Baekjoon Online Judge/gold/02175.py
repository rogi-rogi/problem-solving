from itertools import combinations


def area(points):
    result = 0
    
    for i in range(len(points)):
        x1, y1 = points[i - 1]
        x2, y2 = points[i]
        result += x1 * y2 - x2 * y1
    return abs(result) / 2
    
    
if __name__ == '__main__':
    line = [*map(int, input().split())]
    vertices = [(line[i], line[i + 1]) for i in range(0, 8, 2)]
    points = []
    
    for i in range(4):
        x1, y1 = vertices[i]
        x2, y2 = vertices[(i + 1) % 4]
        points.append((x1, y1))
        points.append(((x1 + x2) / 2, (y1 + y2) / 2))
        
    total = area(vertices)
    diff = float('inf')
    for i, j in combinations(range(8), 2):
        a = area(points[i:j + 1])
        b = total - a
        
        if a == 0 or b == 0:
            continue
        
        if abs(a - b) < diff:
            diff = abs(a - b)
            answer = sorted([a, b])
            
    print(*answer)
