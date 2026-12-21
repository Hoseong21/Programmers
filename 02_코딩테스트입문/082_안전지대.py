def solution(board):
    answer = 0
    n = len(board)
    danger = [[0]*n for _ in range(n)]
    
    for x in range(n):
        for y in range(n):
            if board[x][y] == 1:
                x1, x2 = max(0, x-1), min(n-1, x+1)
                y1, y2 = max(0, y-1), min(n-1, y+1)
                
                for row in range(x1, x2+1):
                    for col in range(y1, y2+1):
                        danger[row][col] = 1
                
    for i in range(n):
        for j in range(n):
            if danger[i][j] == 0:
                answer += 1
    return answer