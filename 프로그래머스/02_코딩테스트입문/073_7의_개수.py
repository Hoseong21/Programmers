def solution(array):
    cnt = 0
    for x in array:
        for ch in str(x):
            if ch == '7':
                cnt += 1
    return cnt