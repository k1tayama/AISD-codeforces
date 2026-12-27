1 
# import sys
# import numpy as np

# def main():
#     data = sys.stdin.buffer.read().split()
#     n = int(data[0])
#     vals = list(map(int, data[1:1 + 4 * n]))
#     x = np.array(vals[0:2 * n:2], dtype=np.int64)
#     y = np.array(vals[1:2 * n:2], dtype=np.int64)
#     c = np.array(vals[2 * n:3 * n], dtype=np.int64)
#     k = np.array(vals[3 * n:4 * n], dtype=np.int64)
#     INF = 1 << 62
#     min_e = c.copy()
#     parent = np.full(n, n, dtype=np.int64)
#     used = np.zeros(n, dtype=bool)
#     total = 0
#     stations = []
#     edges = []
#     for _ in range(n):
#         v = int(np.argmin(min_e))
#         total += int(min_e[v])
#         p = int(parent[v])
#         if p == n:
#             stations.append(v + 1)
#         else:
#             edges.append((p + 1, v + 1))
#         used[v] = True
#         min_e[v] = INF
#         w = (k[v] + k) * (np.abs(x - x[v]) + np.abs(y - y[v]))
#         w[used] = INF
#         upd = w < min_e
#         min_e[upd] = w[upd]
#         parent[upd] = v
#     out = [str(total), str(len(stations)), ' '.join(map(str, stations)), str(len(edges))]
#     out += [f"{a} {b}" for a, b in edges]
#     sys.stdout.write('\n'.join(out) + '\n')

# main()

2
# import sys
# from collections import deque

# def main():
#     data = sys.stdin.buffer.read().split()
#     n = int(data[0])
#     names = data[1:1 + n]
#     adj = [set() for _ in range(26)]
#     indeg = [0] * 26
#     for i in range(n - 1):
#         a, b = names[i], names[i + 1]
#         m = min(len(a), len(b))
#         j = 0
#         while j < m and a[j] == b[j]:
#             j += 1
#         if j == m:
#             if len(a) > len(b):
#                 print("Impossible")
#                 return
#         else:
#             u, v = a[j] - 97, b[j] - 97
#             if v not in adj[u]:
#                 adj[u].add(v)
#                 indeg[v] += 1
#     q = deque(i for i in range(26) if indeg[i] == 0)
#     order = []
#     while q:
#         u = q.popleft()
#         order.append(u)
#         for v in adj[u]:
#             indeg[v] -= 1
#             if indeg[v] == 0:
#                 q.append(v)
#     if len(order) < 26:
#         print("Impossible")
#     else:
#         print(''.join(chr(97 + i) for i in order))

# main()

3
# import sys

# def main():
#     data = sys.stdin.buffer.read().split()
#     pos = 0
#     n = int(data[pos]); pos += 1
#     cost = list(map(int, data[pos:pos + n])); pos += n
#     m = int(data[pos]); pos += 1
#     g = [[] for _ in range(n)]
#     rg = [[] for _ in range(n)]
#     for _ in range(m):
#         u = int(data[pos]) - 1; v = int(data[pos + 1]) - 1; pos += 2
#         g[u].append(v)
#         rg[v].append(u)
#     used = bytearray(n)
#     order = []
#     for s in range(n):
#         if used[s]:
#             continue
#         stack = [s]
#         while stack:
#             v = stack.pop()
#             if v < 0:
#                 order.append(~v)
#                 continue
#             if used[v]:
#                 continue
#             used[v] = 1
#             stack.append(~v)
#             for w in g[v]:
#                 if not used[w]:
#                     stack.append(w)
#     MOD = 10 ** 9 + 7
#     seen = bytearray(n)
#     total = 0
#     ways = 1
#     for s in reversed(order):
#         if seen[s]:
#             continue
#         seen[s] = 1
#         stack = [s]
#         mn = 1 << 62
#         cnt = 0
#         while stack:
#             v = stack.pop()
#             cv = cost[v]
#             if cv < mn:
#                 mn = cv
#                 cnt = 1
#             elif cv == mn:
#                 cnt += 1
#             for w in rg[v]:
#                 if not seen[w]:
#                     seen[w] = 1
#                     stack.append(w)
#         total += mn
#         ways = ways * cnt % MOD
#     sys.stdout.write(f"{total} {ways}\n")

# main()

4
# import sys

# def main():
#     data = sys.stdin.buffer.read().split()
#     pos = 0
#     n = int(data[pos]); m = int(data[pos + 1]); s = int(data[pos + 2]) - 1; pos += 3
#     g = [[] for _ in range(n)]
#     rg = [[] for _ in range(n)]
#     for _ in range(m):
#         u = int(data[pos]) - 1
#         v = int(data[pos + 1]) - 1; pos += 2
#         g[u].append(v)
#         rg[v].append(u)
#     reach = bytearray(n)
#     reach[s] = 1
#     stack = [s]
#     while stack:
#         v = stack.pop()
#         for w in g[v]:
#             if not reach[w]:
#                 reach[w] = 1
#                 stack.append(w)
#     used = bytearray(n)
#     order = []
#     for start in range(n):
#         if reach[start] or used[start]:
#             continue
#         stack = [start]
#         while stack:
#             v = stack.pop()
#             if v < 0:
#                 order.append(~v)
#                 continue
#             if used[v]:
#                 continue
#             used[v] = 1
#             stack.append(~v)
#             for w in g[v]:
#                 if not reach[w] and not used[w]:
#                     stack.append(w)
#     comp = [-1] * n
#     cid = 0
#     for start in reversed(order):
#         if comp[start] != -1:
#             continue
#         comp[start] = cid
#         stack = [start]
#         while stack:
#             v = stack.pop()
#             for w in rg[v]:
#                 if not reach[w] and comp[w] == -1:
#                     comp[w] = cid
#                     stack.append(w)
#         cid += 1
#     has_in = bytearray(cid)
#     for u in range(n):
#         if reach[u]:
#             continue
#         for v in g[u]:
#             if not reach[v] and comp[u] != comp[v]:
#                 has_in[comp[v]] = 1
#     print(sum(1 for i in range(cid) if not has_in[i]))

# main()

5
# import sys
# import numpy as np

# MOD = 998244353

# def main():
#     data = sys.stdin.buffer.read().split()
#     t = int(data[0])
#     ns = list(map(int, data[1:1 + t]))
#     nmax = max(ns)
#     L = nmax // 2 + 1
#     inv = [0] * (2 * L + 2)
#     inv[1] = 1
#     for i in range(2, 2 * L + 2):
#         inv[i] = -(MOD // i) * inv[MOD % i] % MOD
#     u = [1] * L
#     c = 1
#     for m in range(1, L):
#         c = c * (2 * m - 1) % MOD * inv[2 * m] % MOD
#         u[m] = c * c % MOD
#     revs = {}
#     tws = {}
#     itws = {}

#     def get_rev(n):
#         if n not in revs:
#             lg = n.bit_length() - 1
#             idx = np.arange(n, dtype=np.int64)
#             r = np.zeros(n, dtype=np.int64)
#             for i in range(lg):
#                 r |= ((idx >> i) & 1) << (lg - 1 - i)
#             revs[n] = r
#         return revs[n]

#     def get_tw(h, invflag):
#         d = itws if invflag else tws
#         if h not in d:
#             w = pow(3, (MOD - 1) // (2 * h), MOD)
#             if invflag:
#                 w = pow(w, MOD - 2, MOD)
#             arr = np.ones(h, dtype=np.int64)
#             l = 1
#             while l < h:
#                 step = pow(w, l, MOD)
#                 take = min(l, h - l)
#                 arr[l:l + take] = arr[:take] * step % MOD
#                 l += take
#             d[h] = arr
#         return d[h]

#     def ntt(a, invflag=False):
#         n = len(a)
#         a = a[get_rev(n)]
#         h = 1
#         while h < n:
#             w = get_tw(h, invflag)
#             b = a.reshape(-1, 2 * h)
#             uu = b[:, :h]
#             vv = b[:, h:] * w % MOD
#             xx = (uu + vv) % MOD
#             yy = (uu - vv) % MOD
#             b[:, :h] = xx
#             b[:, h:] = yy
#             h <<= 1
#         if invflag:
#             a = a * pow(n, MOD - 2, MOD) % MOD
#         return a

#     f = np.array(u, dtype=np.int64)
#     g = np.array([1], dtype=np.int64)
#     k = 1
#     while k < L:
#         target = min(2 * k, L)
#         size = 1
#         while size < target + 2 * k:
#             size <<= 1
#         fa = np.zeros(size, dtype=np.int64)
#         fa[:target] = f[:target]
#         ga = np.zeros(size, dtype=np.int64)
#         ga[:k] = g
#         F = ntt(fa)
#         G = ntt(ga)
#         H = F * G % MOD
#         H = H * G % MOD
#         h = ntt(H, True)
#         ng = np.zeros(target, dtype=np.int64)
#         ng[:k] = g
#         ng[k:target] = (-h[k:target]) % MOD
#         g = ng
#         k = target
#     C = np.cumsum(g) % MOD
#     kk = np.arange(nmax + 1, dtype=np.int64) >> 1
#     E = np.cumsum(C[kk]) % MOD
#     sys.stdout.write('\n'.join(str(int(E[n])) for n in ns) + '\n')

# main()

6
import sys

def main():
    data = sys.stdin.buffer.read().split()
    m = int(data[0])
    ids = {}
    names = []
    edges = []
    for i in range(m):
        a, b = data[1 + 2 * i], data[2 + 2 * i]
        if a not in ids:
            ids[a] = len(names)
            names.append(a)
        if b not in ids:
            ids[b] = len(names)
            names.append(b)
        edges.append((ids[a], ids[b]))
    n = len(names)
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    full = (1 << n) - 1
    out = [str(n)]
    for x in range(n):
        planes = []
        z = adj[x]
        while z:
            lb = z & -z
            zi = lb.bit_length() - 1
            z ^= lb
            carry = adj[zi]
            i = 0
            while carry:
                if i == len(planes):
                    planes.append(carry)
                    break
                t = planes[i] & carry
                planes[i] ^= carry
                carry = t
                i += 1
        cand = full ^ adj[x] ^ (1 << x)
        for i in range(len(planes) - 1, -1, -1):
            t = cand & planes[i]
            if t:
                cand = t
        out.append(names[x].decode() + ' ' + str(bin(cand).count('1')))
    sys.stdout.write('\n'.join(out) + '\n')

main()