def solution(order):
    cnt = 0
    for ch in str(order):
        if ch in '369':
            cnt += 1
    return cnt