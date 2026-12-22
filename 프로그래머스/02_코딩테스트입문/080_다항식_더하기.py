def solution(polynomial):
    answer = []
    a, b = 0, 0
    for ch in polynomial.split():
        if ch == 'x':
            a += 1
        elif 'x' in ch and ch != 'x':
            a += int(ch[:-1])
        elif ch.isdigit():
            b += int(ch)
        else:
            continue
    if a != 0:
        answer.append('x' if a == 1 else f"{a}x")
    if b != 0:
        answer.append(f"{b}")
    return " + ".join(answer)