def solution(sides):
    cnt = 0
    for x in range(1, sum(sides)):
        new_sides = sides + [x]
        if (max(new_sides) < sum(new_sides) - max(new_sides)):
            cnt += 1
    return cnt