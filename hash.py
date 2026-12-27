1
# import sys
# def main():
#     input_data = sys.stdin.read().split()
#     if not input_data:
#         return
#     n = int(input_data[0])
#     names = input_data[1:] 
#     counts = {}
#     out = []
#     for name in names:
#         if name in counts:
#             counts[name] += 1
#             out.append(f"{name}{counts[name] - 1}")
#         else:
#             counts[name] = 1
#             out.append("OK")
#     sys.stdout.write('\n'.join(out) + '\n')

# if __name__ == '__main__':
#     main()

2
# import sys

# def main():
#     input_data = sys.stdin.read().split()
#     if not input_data:
#         return
    
#     t = int(input_data[0])
#     idx = 1
#     out = []
    
#     for _ in range(t):
#         n = int(input_data[idx])
#         idx += 1
        
#         freq = {}
#         ans = 0
#         for i in range(1, n + 1):
#             val = int(input_data[idx]) - i
#             idx += 1
#             if val in freq:
#                 ans += freq[val]
#                 freq[val] += 1
#             else:
#                 freq[val] = 1
#         out.append(str(ans))
        
#     sys.stdout.write('\n'.join(out) + '\n')

# if __name__ == '__main__':
#     main()

3
# import sys

# def solve():
#     input_data = sys.stdin.read().split()
#     if not input_data:
#         return
#     t = int(input_data[0])
#     idx = 1
#     out = []
#     MOD1 = 10**9 + 7
#     MOD2 = 10**9 + 9
#     P = 313
#     for _ in range(t):
#         n = int(input_data[idx])
#         s = input_data[idx + 1]
#         idx += 2
#         pow1 = [1] * (n + 1)
#         pow2 = [1] * (n + 1)
#         for i in range(1, n + 1):
#             pow1[i] = (pow1[i - 1] * P) % MOD1
#             pow2[i] = (pow2[i - 1] * P) % MOD2
#         pref1 = [0] * (n + 1)
#         pref2 = [0] * (n + 1)
#         for i in range(n):
#             pref1[i + 1] = (pref1[i] * P + ord(s[i])) % MOD1
#             pref2[i + 1] = (pref2[i] * P + ord(s[i])) % MOD2

#         def get_hash(l, r):
#             if l > r:
#                 return (0, 0)
#             h1 = (pref1[r + 1] - pref1[l] * pow1[r - l + 1]) % MOD1
#             h2 = (pref2[r + 1] - pref2[l] * pow2[r - l + 1]) % MOD2
#             return (h1, h2)

#         seen = set()
#         for i in range(n - 1):
#             h1_left, h2_left = get_hash(0, i - 1)
#             h1_right, h2_right = get_hash(i + 2, n - 1)
#             len_right = n - i - 2
#             total_h1 = (h1_left * pow1[len_right] + h1_right) % MOD1
#             total_h2 = (h2_left * pow2[len_right] + h2_right) % MOD2
#             seen.add((total_h1, total_h2))
#         out.append(str(len(seen)))
#     sys.stdout.write('\n'.join(out) + '\n')

# if __name__ == '__main__':
#     solve()

4
import sys
from collections import defaultdict

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    m = int(input_data[1])    
    MOD1 = 10**9 + 7
    MOD2 = 10**9 + 9
    P = 313  
    dict_hashes = defaultdict(set)
    idx = 2
    for _ in range(n):
        s = input_data[idx]
        idx += 1
        L = len(s)    
        h1 = 0
        h2 = 0
        for char in s:
            h1 = (h1 * P + ord(char)) % MOD1
            h2 = (h2 * P + ord(char)) % MOD2
        dict_hashes[L].add((h1, h2))
        
    max_len = 600005
    pow1 = [1] * max_len
    pow2 = [1] * max_len
    for i in range(1, max_len):
        pow1[i] = (pow1[i-1] * P) % MOD1
        pow2[i] = (pow2[i-1] * P) % MOD2

    out = []
    for _ in range(m):
        q = input_data[idx]
        idx += 1
        L = len(q)    
        if L not in dict_hashes:
            out.append("NO")
            continue  
        h1_q = 0
        h2_q = 0
        for char in q:
            h1_q = (h1_q * P + ord(char)) % MOD1
            h2_q = (h2_q * P + ord(char)) % MOD2
        
        found = False
        for j in range(L):
            orig_char = q[j]
            mult1 = pow1[L - 1 - j]
            mult2 = pow2[L - 1 - j]        
            for c in ('a', 'b', 'c'):
                if c == orig_char:
                    continue
                
                diff = ord(c) - ord(orig_char)
                new_h1 = (h1_q + diff * mult1) % MOD1
                new_h2 = (h2_q + diff * mult2) % MOD2
                
                if (new_h1, new_h2) in dict_hashes[L]:
                    found = True
                    break
            if found:
                break
        
        if found:
            out.append("YES")
        else:
            out.append("NO")
            
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()