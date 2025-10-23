def solution(arr, N, J):
    candies = J
    i = 0
    while candies > 0:
        want = arr[i]
        if candies - want <= 0:
            return i + 1
        candies -= want
        i = (i + 1) % N


# --- Nhập dữ liệu ---
N = int(input("Nhập số lượng em nhỏ (N): "))
J = int(input("Nhập tổng số kẹo (J): "))
arr = list(map(int, input(f"Nhập {N} số lượng kẹo mỗi em muốn nhận: ").split()))

# --- Gọi hàm ---
print("Em nhỏ cuối cùng nhận được kẹo là em số:", solution(arr, N, J))
