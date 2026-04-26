
import sys
data = sys.stdin.buffer.read().split()
it = iter(data)
R = int(next(it))
N = int(next(it))
diff = [0] * (R + 2)
rects = []
for _ in range(N):
    L = int(next(it))
    T = int(next(it))
    W = int(next(it))
    H = int(next(it))
    rects.append((L, T, W, H))
    diff[L] += H
    diff[L + W] -= H
    

diff = [0]*(R+2)
for L,T,W,H in rects:
    diff[L] += H
    diff[L+W] -= H

h = [0]*R
cur = 0
for i in range(R):
    cur += diff[i]
    h[i] = cur

prefix = [0]*(R+1)
for i in range(R):
    prefix[i+1] = prefix[i] + h[i]

total = prefix[R]
best_k = -1
best_diff = None
for k in range(R+1):
    left = prefix[k]
    diff_val = 2*left - total
    if diff_val >= 0:
        if best_diff is None or diff_val < best_diff:
            best_diff = diff_val
            best_k = k
        elif diff_val == best_diff and k > best_k:
            best_k = k
print(best_k)