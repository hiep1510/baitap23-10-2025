def solution(board):
    n = 10
    visited = [[False]*n for _ in range(n)]

    def dfs(x, y, cells):
        visited[x][y] = True
        cells.append((x, y))
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x+dx, y+dy
            if 0 <= nx < n and 0 <= ny < n and not visited[nx][ny] and board[nx][ny] == 1:
                dfs(nx, ny, cells)

    for i in range(n):
        for j in range(n):
            if board[i][j] == 1 and not visited[i][j]:
                cells = []
                dfs(i, j, cells)
                rows = [x for x, _ in cells]
                cols = [y for _, y in cells]
                h = max(rows) - min(rows) + 1
                w = max(cols) - min(cols) + 1

                for x in range(min(rows), max(rows)+1):
                    for y in range(min(cols), max(cols)+1):
                        if board[x][y] != 1:
                            return 0
                if h != w or h < 2:
                    return 0
    return 1


# --- Nhập dữ liệu ---
print("Nhập ma trận 10x10 (0 hoặc 1, mỗi dòng 10 số):")
board = [list(map(int, input().split())) for _ in range(10)]

print("Kết quả:", solution(board))
