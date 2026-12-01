def solution(s1, s2):
    cnt = 0
    for ch in s1:
        for st in s2:
            if ch == st:
                cnt += 1
    return cnt