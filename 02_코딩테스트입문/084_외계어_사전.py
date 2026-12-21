def solution(spell, dic):
    for st in dic:
        if set(spell) == set(st):
            return 1
        else:
            continue
    return 2