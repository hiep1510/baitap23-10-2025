def solution(arr, N):
    visited = [False] * N
    min_energy = [float('inf')]

    def dfs(current, count, energy):
        if count == N and current == 0:
            min_energy[0] = min(min_energy[0], energy)
            return
        if energy >= min_energy[0]:
            return
        for next_room in range(N):
            if arr[current][next_room] != 0:
                if not visited[next_room] or (count == N and next_room == 0):
                    visited[next_room] = True
                    dfs(next_room, count + 1, energy + arr[current][next_room])
                    visited[next_room] = False

    visited[0] = True
    dfs(0, 1, 0)
    return min_energy[0]


# --- Nhập dữ liệu ---
N = int(input("Nhập số phòng N: "))
print("Nhập ma trận tiêu hao thể lực (N dòng, mỗi dòng N số):")
arr = [list(map(int, input().split())) for _ in range(N)]

print("Thể lực tối thiểu Jongil cần tiêu hao là:", solution(arr, N))
