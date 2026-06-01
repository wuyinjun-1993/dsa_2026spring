import heapq

t = int(input().strip())  # 测试数据组数
for _ in range(t):
    n = int(input().strip())  # 外部节点个数
    weights = list(map(int, input().strip().split()))
    # 构建小顶堆
    heapq.heapify(weights)
    ans = 0
    # 每次合并最小的两个节点
    while len(weights) > 1:
        a = heapq.heappop(weights)
        b = heapq.heappop(weights)
        s = a + b
        ans += s
        heapq.heappush(weights, s)
    print(ans)