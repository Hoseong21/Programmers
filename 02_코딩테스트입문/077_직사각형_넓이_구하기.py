def solution(dots):
    x1, x2, x3, x4 = dots[0][0], dots[1][0], dots[2][0], dots[3][0]
    y1, y2, y3, y4 = dots[0][1], dots[1][1], dots[2][1], dots[3][1]
    x = max(x1, x2, x3, x4) - min(x1, x2, x3, x4)
    y = max(y1, y2, y3, y4) - min(y1, y2, y3, y4)
    return x*y