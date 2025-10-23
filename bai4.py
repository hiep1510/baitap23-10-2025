def solution(arr, N, M):
    sums = []
    for i in range(N - M + 1):
        s = sum(arr[i:i + M])
        sums.append(s)
    return max(sums) - min(sums)


# --- Nhập dữ liệu ---
N = int(input("Nhập số lượng phần tử N: "))
M = int(input("Nhập số phần tử liên tiếp M: "))
arr = list(map(int, input(f"Nhập {N} số nguyên cách nhau bởi khoảng trắng: ").split()))

# --- Gọi hàm và in kết quả ---
result = solution(arr, N, M)
print("Chênh lệch giữa tổng lớn nhất và nhỏ nhất là:", result)
