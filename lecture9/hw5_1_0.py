import sys
from array import array

def solve_mem_optimized_no_diff():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    R = int(next(it))
    N = int(next(it))
    
    # 使用 array('q') 代替 list，内存降至 8 MB 每个
    # height = array('q', [0]) * R   # 每个单位区间 [i, i+1) 的总高度
    height = [0]*R
    
    for _ in range(N):
        L = int(next(it))
        T = int(next(it))
        W = int(next(it))
        H = int(next(it))
        # 直接遍历矩形覆盖的每个单位区间
        for x in range(L, L + W):
            height[x] += H
    
    # 计算前缀和（也可以边计算边找最优，不需要存储整个 prefix）
    total = 0
    left = 0
    best_diff = None
    best_k = -1
    
    # 先计算总面积（也可以和下面合并，但为了清晰分两步）
    # 实际上可以一次扫描完成：一边累加 left，一边记录 diff_val
    # 但需要 total，所以先扫一次求 total
    for h in height:
        total += h
    
    # 第二次扫描找最优 k
    for i in range(R):
        left += height[i]          # left = prefix[i+1]
        k = i + 1
        diff_val = 2 * left - total
        if diff_val >= 0:
            if best_diff is None or diff_val < best_diff:
                best_diff = diff_val
                best_k = k
            elif diff_val == best_diff and k > best_k:
                best_k = k
    
    # 注意 k=0 的情况（left=0） diff_val = -total <0，不会成为答案，故忽略
    print(best_k)

if __name__ == "__main__":
    solve_mem_optimized_no_diff()