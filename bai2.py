def solution(N, M, watering_can):
    garden = [[0] * N for _ in range(N)]

  
    for r, c, power in watering_can:
        garden[r][c] = 1  


        for i in range(1, power + 1):
            
            if r - i >= 0:
                garden[r - i][c] = 1
            
            if r + i < N:
                garden[r + i][c] = 1
            
            if c - i >= 0:
                garden[r][c - i] = 1
            
            if c + i < N:
                garden[r][c + i] = 1

    
    dry_count = sum(row.count(0) for row in garden)
    return dry_count

N = int(input("Nhập kích thước khu vườn N: "))
M = int(input("Nhập số lượng vòi phun M: "))

watering_can = []
print("Nhập thông tin từng vòi phun (r c power):")
for i in range(M):
    r, c, power = map(int, input(f"Vòi {i+1}: ").split())
    watering_can.append([r, c, power])

# --- Gọi hàm và in kết quả ---
result = solution(N, M, watering_can)
print("Số ô không được tưới nước là:", result)
