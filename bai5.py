def solution(board):
    n = 5
    averages = []

    for i in range(n):
        averages.append(sum(board[i]) // n)

    for j in range(n):
        col_sum = sum(board[i][j] for i in range(n))
        averages.append(col_sum // n)

    main_diag = sum(board[i][i] for i in range(n)) // n
    sub_diag = sum(board[i][n - 1 - i] for i in range(n)) // n

    averages.append(main_diag)
    averages.append(sub_diag)

    return max(averages) + min(averages)


# --- Nhập dữ liệu ---
print("Nhập ma trận 5x5 (5 dòng, mỗi dòng 5 số cách nhau bởi khoảng trắng):")
board = [list(map(int, input().split())) for _ in range(5)]

print("Tổng của giá trị trung bình lớn nhất và nhỏ nhất là:", solution(board))
