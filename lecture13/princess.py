import sys
import heapq

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    m = int(next(it))
    n = int(next(it))
    t = int(next(it))
    
    maze = []
    for _ in range(m):
        maze.append(list(next(it).strip()))
    
    # 定位起点和终点
    start = end = None
    for i in range(m):
        for j in range(n):
            if maze[i][j] == '*':
                start = (i, j)
            elif maze[i][j] == '+':
                end = (i, j)
    if start is None or end is None:
        print(0)
        return
    
    # 如果初始血量<=0，直接失败
    if t <= 0:
        print(0)
        return
    
    # Dijkstra 求最小伤害
    INF = 10**9
    dist = [[INF] * n for _ in range(m)]
    sx, sy = start
    dist[sx][sy] = 0
    heap = [(0, sx, sy)]  # (累计伤害, x, y)
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while heap:
        d, x, y = heapq.heappop(heap)
        if d != dist[x][y]:
            continue
        # 到达公主，直接返回
        if (x, y) == end:
            print(t - d)
            return
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < m and 0 <= ny < n:
                cell = maze[nx][ny]
                if cell == '#':
                    continue
                # 伤害：路、起点、公主为0；怪物为数字
                if cell == '.' or cell == '*' or cell == '+':
                    cost = 0
                else:  # 数字1-9
                    cost = int(cell)
                
                nd = d + cost
                # 血量必须始终保持 >0，所以伤害不能达到或超过初始血量
                if nd < t and nd < dist[nx][ny]:
                    dist[nx][ny] = nd
                    heapq.heappush(heap, (nd, nx, ny))
    
    # 无法到达
    print(0)

if __name__ == "__main__":
    solve()