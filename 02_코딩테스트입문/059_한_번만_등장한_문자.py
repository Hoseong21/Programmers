def solution(s):
    answer = ''
    for ch in s:
        if (ch not in answer) and (s.count(ch) == 1):
            answer += ch
    return ''.join(sorted(answer))