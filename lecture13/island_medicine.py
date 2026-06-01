import sys
from collections import deque

def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    idx = 0
    out = []

    while idx < len(data):
        M = int(data[idx])
        N = int(data[idx + 1])
        idx += 2
        if M == 0 and N == 0:
            break

        grid = []
        for _ in range(M):
            grid.append(data[idx])
            idx += 1

        # 寻找起点 '@' 和终点 '*'
        start = end = None
        for i in range(M):
            for j in range(N):
                if grid[i][j] == '@':
                    start = (i, j)
                elif grid[i][j] == '*':
                    end = (i, j)

        # BFS
        visited = [[False] * N for _ in range(M)]
        q = deque()
        q.append((start[0], start[1], 1))  # 起点算作1步
        visited[start[0]][start[1]] = True
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        ans = -1

        while q:
            x, y, dist = q.popleft()
            if (x, y) == end:
                ans = dist
                break
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                if 0 <= nx < M and 0 <= ny < N and not visited[nx][ny] and grid[nx][ny] != '#':
                    visited[nx][ny] = True
                    q.append((nx, ny, dist + 1))

        out.append(str(ans))

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()