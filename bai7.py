import math

def solution(arr, N):
    gcd_list = [math.gcd(a, b) for a, b in arr]
    result = gcd_list[0]
    for g in gcd_list[1:]:
        result = math.gcd(result, g)
    return result


# --- Nhập dữ liệu ---
N = int(input("Nhập số cặp số N: "))
arr = []
for i in range(N):
    a, b = map(int, input(f"Nhập cặp số thứ {i+1} (a b): ").split())
    arr.append([a, b])

# --- Gọi hàm và in kết quả ---
print("Ước số chung lớn nhất giữa các cặp là:", solution(arr, N))
