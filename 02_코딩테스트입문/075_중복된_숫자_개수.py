def solution(array, n):
    cnt = 0
    for x in array:
        if n == x:
            cnt += 1
    return cnt