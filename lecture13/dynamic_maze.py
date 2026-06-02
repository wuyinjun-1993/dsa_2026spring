import sys
from collections import deque

def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    T = int(next(it))
    out = []

    for _ in range(T):
        R = int(next(it))
        C = int(next(it))
        K = int(next(it))
        grid = []
        sr = sc = er = ec = -1
        for i in range(R):
            row = list(next(it))
            grid.append(row)
            for j, ch in enumerate(row):
                if ch == 'S':
                    sr, sc = i, j
                elif ch == 'E':
                    er, ec = i, j

        # visited[r][c][time % K]
        visited = [[[False] * K for _ in range(C)] for __ in range(R)]
        q = deque()
        q.append((sr, sc, 0))
        visited[sr][sc][0] = True
        ans = -1

        while q:
            r, c, t = q.popleft()
            # 到达出口
            if r == er and c == ec:
                ans = t
                break

            nt = t + 1
            n_mod = nt % K
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < R and 0 <= nc < C:
                    # 若为石头，只有新时间是 K 的倍数才能进入
                    if grid[nr][nc] == '#' and n_mod != 0:
                        continue
                    if not visited[nr][nc][n_mod]:
                        visited[nr][nc][n_mod] = True
                        q.append((nr, nc, nt))

        out.append(str(ans) if ans != -1 else "Oop!")

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()