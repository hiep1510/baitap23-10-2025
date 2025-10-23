def solution(arr, N):
    count = {}
    for x in arr:
        count[x] = count.get(x, 0) + 1
    max_vote = max(count.values())
    candidates = [k for k, v in count.items() if v == max_vote]
    return max(candidates)


# --- Nhập dữ liệu ---
N = int(input("Nhập số người tham gia (N): "))
arr = list(map(int, input(f"Nhập {N} mã số loại sốt được chọn (cách nhau bởi khoảng trắng): ").split()))

# --- Gọi hàm và in kết quả ---
print("Loại sốt được yêu thích nhất là:", solution(arr, N))
