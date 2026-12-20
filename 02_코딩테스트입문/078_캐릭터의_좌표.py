def solution(keyinput, board):
    x, y = 0, 0
    for di in keyinput:
        nx, ny = x, y
        if di == 'left': nx -= 1
        elif di == 'right': nx += 1
        elif di == 'up': ny += 1
        elif di == 'down': ny -= 1
        
        if abs(nx) > (board[0]//2) or abs(ny) > (board[1]//2): continue
        x, y = nx, ny
        
    return [x, y]