import sys
import heapq

def solve() -> None:
    data = sys.stdin.read().strip().split()
    it = iter(data)
    out = []

    while True:
        try:
            N = int(next(it))
        except StopIteration:
            break
        if N == 0:
            break
        M = int(next(it))

        # 邻接表
        adj = [[] for _ in range(N + 1)]
        for _ in range(M):
            a = int(next(it))
            b = int(next(it))
            d = int(next(it))
            adj[a].append((b, d))
            adj[b].append((a, d))

        # 1. Dijkstra 从家 (2) 出发求所有最短路
        INF = 10 ** 18
        dist = [INF] * (N + 1)
        dist[2] = 0
        pq = [(0, 2)]
        while pq:
            d, u = heapq.heappop(pq)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heapq.heappush(pq, (nd, v))

        # 2. DP 计数合法路径数
        dp = [-1] * (N + 1)
        dp[2] = 1
        sys.setrecursionlimit(2000)  # N ≤ 1000

        def dfs(u: int) -> int:
            if dp[u] != -1:
                return dp[u]
            total = 0
            for v, w in adj[u]:
                if dist[v] < dist[u]:
                    total += dfs(v)
            dp[u] = total
            return total

        out.append(str(dfs(1)))

    sys.stdout.write("\n".join(out))

if __name__ == "__main__":
    solve()