def solution(N, M, area, C):
    board = [[0] * N for _ in range(N)]
    for r1, c1, r2, c2, color in area:
        for i in range(r1, r2 + 1):
            for j in range(c1, c2 + 1):
                if board[i][j] == 0:
                    board[i][j] = color
                elif board[i][j] != color and board[i][j] != 3:
                    board[i][j] = 3
    return sum(row.count(C) for row in board)


# --- Nhập dữ liệu ---
N = int(input("Nhập kích thước lưới N: "))
M = int(input("Nhập số vùng màu M: "))
area = []
for i in range(M):
    print(f"Nhập thông tin vùng {i+1} (r1 c1 r2 c2 color): ", end="")
    vals = list(map(int, input().split()))
    area.append(vals)
C = int(input("Nhập màu cần đếm (1=đỏ, 2=xanh, 3=xám): "))

# --- Kết quả ---
print("Số ô có màu", C, "là:", solution(N, M, area, C))
