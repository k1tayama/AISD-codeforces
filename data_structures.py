1

# import sys

# def main():
#     input_data = sys.stdin.read().split()
#     if not input_data:
#         return
#     n = int(input_data[0])
#     v = [0] + [int(x) for x in input_data[1:n+1]]
#     m = int(input_data[n+1])
#     pref1 = [0] * (n + 1)
#     for i in range(1, n + 1):
#         pref1[i] = pref1[i-1] + v[i]   
#     v_sorted = [0] + sorted(v[1:])
#     pref2 = [0] * (n + 1)
#     for i in range(1, n + 1):
#         pref2[i] = pref2[i-1] + v_sorted[i]     
#     out = []
#     idx = n + 2
#     for _ in range(m):
#         type = int(input_data[idx])
#         l = int(input_data[idx+1])
#         r = int(input_data[idx+2])
#         idx += 3
#         if type == 1:
#             out.append(str(pref1[r] - pref1[l-1]))
#         else:
#             out.append(str(pref2[r] - pref2[l-1]))       
#     sys.stdout.write('\n'.join(out) + '\n')

# if __name__ == '__main__':
#     main()

2
# import sys

# def main():
#     input_data = sys.stdin.read().split()
#     if not input_data:
#         return
#     n = int(input_data[0])
#     t = int(input_data[1])
#     a = [int(x) for x in input_data[2:n+2]]
#     max_len = 0
#     current_sum = 0
#     left = 0
#     for right in range(n):
#         current_sum += a[right]
#         while current_sum > t and left <= right:
#             current_sum -= a[left]
#             left += 1
#         current_len = right - left + 1
#         if current_len > max_len:
#             max_len = current_len     
#     sys.stdout.write(str(max_len) + '\n')

# if __name__ == '__main__':
#     main()

3
# import sys

# def main():
#     input_data = sys.stdin.read().split()
#     if not input_data:
#         return
#     n = int(input_data[0])
#     m = int(input_data[1])
#     size = 1 << n
#     tree = [0] * (2 * size)
    
#     for i in range(size):
#         tree[size + i] = int(input_data[2 + i])
        
#     for i in range(size - 1, 0, -1):
#         level = n - (i.bit_length() - 1)
#         if level % 2 == 1:
#             tree[i] = tree[2 * i] | tree[2 * i + 1]
#         else:
#             tree[i] = tree[2 * i] ^ tree[2 * i + 1]
            
#     out = []
#     idx = 2 + size
#     for _ in range(m):
#         p = int(input_data[idx])
#         b = int(input_data[idx+1])
#         idx += 2
        
#         pos = size + p - 1
#         tree[pos] = b
#         pos //= 2
#         while pos > 0:
#             level = n - (pos.bit_length() - 1)
#             if level % 2 == 1:
#                 tree[pos] = tree[2 * pos] | tree[2 * pos + 1]
#             else:
#                 tree[pos] = tree[2 * pos] ^ tree[2 * pos + 1]
#             pos //= 2
#         out.append(str(tree[1]))
        
#     sys.stdout.write('\n'.join(out) + '\n')

# if __name__ == '__main__':
#     main()

4
import sys

sys.setrecursionlimit(300000)
def main():
    input_data = sys.stdin.buffer.read().split()
    if not input_data:
        return
    
    it = iter(input_data)
    n = int(next(it))
    m = int(next(it))
    
    a = [0] * (n + 1)
    b = [0] * (n + 1)
    pos_a = [0] * (n + 1)
    pos_b = [0] * (n + 1)
    
    for i in range(1, n + 1):
        val = int(next(it))
        a[i] = val
        pos_a[val] = i
        
    for i in range(1, n + 1):
        val = int(next(it))
        b[i] = val
        pos_b[val] = i
        
    kx = [0] * (n + 1)
    ky = [0] * (n + 1)
    mn_x = [0] * (n + 1)
    mx_x = [0] * (n + 1)
    mn_y = [0] * (n + 1)
    mx_y = [0] * (n + 1)
    sz = [0] * (n + 1)
    lc = [0] * (n + 1)
    rc = [0] * (n + 1)
    parent = [0] * (n + 1)
    node_of_val = [0] * (n + 1)
    
    for i in range(1, n + 1):
        kx[i] = pos_a[i]
        ky[i] = pos_b[i]
        node_of_val[i] = i
        
    pts = list(range(1, n + 1))
    
    def push_up(u):
        mn_x[u] = mx_x[u] = kx[u]
        mn_y[u] = mx_y[u] = ky[u]
        sz[u] = 1
        l = lc[u]
        if l:
            if mn_x[l] < mn_x[u]: mn_x[u] = mn_x[l]
            if mx_x[l] > mx_x[u]: mx_x[u] = mx_x[l]
            if mn_y[l] < mn_y[u]: mn_y[u] = mn_y[l]
            if mx_y[l] > mx_y[u]: mx_y[u] = mx_y[l]
            sz[u] += sz[l]
        r = rc[u]
        if r:
            if mn_x[r] < mn_x[u]: mn_x[u] = mn_x[r]
            if mx_x[r] > mx_x[u]: mx_x[u] = mx_x[r]
            if mn_y[r] < mn_y[u]: mn_y[u] = mn_y[r]
            if mx_y[r] > mx_y[u]: mx_y[u] = mx_y[r]
            sz[u] += sz[r]

    def build(l, r, depth):
        if l > r:
            return 0
        mid = (l + r) // 2
        if depth == 0:
            pts[l:r+1] = sorted(pts[l:r+1], key=lambda i: kx[i])
        else:
            pts[l:r+1] = sorted(pts[l:r+1], key=lambda i: ky[i])
            
        u = pts[mid]
        l_child = build(l, mid - 1, 1 - depth)
        r_child = build(mid + 1, r, 1 - depth)
        lc[u] = l_child
        rc[u] = r_child
        if l_child:
            parent[l_child] = u
        if r_child:
            parent[r_child] = u
        push_up(u)
        return u

    def update(val, new_y):
        u = node_of_val[val]
        ky[u] = new_y
        while u:
            push_up(u)
            u = parent[u]

    def query(u, x1, x2, y1, y2):
        if not u:
            return 0
        if x1 <= mn_x[u] and mx_x[u] <= x2 and y1 <= mn_y[u] and mx_y[u] <= y2:
            return sz[u]
        if x2 < mn_x[u] or mx_x[u] < x1 or y2 < mn_y[u] or mx_y[u] < y1:
            return 0
        res = 0
        if x1 <= kx[u] <= x2 and y1 <= ky[u] <= y2:
            res += 1
        res += query(lc[u], x1, x2, y1, y2)
        res += query(rc[u], x1, x2, y1, y2)
        return res

    root = build(0, n - 1, 0)
    
    out = []
    for _ in range(m):
        type = int(next(it))
        if type == 1:
            la = int(next(it))
            ra = int(next(it))
            lb = int(next(it))
            rb = int(next(it))
            out.append(str(query(root, la, ra, lb, rb)))
        else:
            x = int(next(it))
            y = int(next(it))
            
            pos_b[x], pos_b[y] = pos_b[y], pos_b[x]
            update(x, pos_b[x])
            update(y, pos_b[y])
            
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()