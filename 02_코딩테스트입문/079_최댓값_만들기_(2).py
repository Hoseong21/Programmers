def solution(numbers):
    answer = None
    for i in range(len(numbers)-1):
        for j in range(i+1, len(numbers)):
            if answer is None or numbers[i]*numbers[j] > answer:
                answer = numbers[i]*numbers[j]
    return answer