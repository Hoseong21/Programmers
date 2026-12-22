def solution(array):
    answer = []
    for i, x in enumerate(array):
        if x == max(array):
            answer.append(x)
            answer.append(i)
    return answer