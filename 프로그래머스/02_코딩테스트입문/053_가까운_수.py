def solution(array, n):
    nearest = array[0]
    for i in range(1, len(array)):
        if abs(n-array[i]) < abs(n - nearest):
            nearest = array[i]
        elif abs(n-array[i]) == abs(n - nearest):
            nearest = min(array[i], nearest)
        else:
            continue
    return nearest