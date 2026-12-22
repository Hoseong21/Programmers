def solution(my_str, n):
    result = []
    for i in range(0, len(my_str), n):
        sub_str = my_str[i:n+i]
        result.append(sub_str)
    return result