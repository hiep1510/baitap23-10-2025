def solution(arr, N, M):
    
    for i in range(N - 1):
        min_idx = i
        for j in range(i + 1, N):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

    total = 0
    for i in range(1, N):
        if i % M == 0:
            total += arr[i]
    return total



N = int(input("Nhập số lượng phần tử N: "))
M = int(input("Nhập giá trị M: "))
arr = list(map(int, input(f"Nhập {N} số tự nhiên, cách nhau bởi khoảng trắng: ").split()))

result = solution(arr, N, M)
print("Kết quả:", result)
