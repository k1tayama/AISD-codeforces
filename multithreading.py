1

# import threading
# import time
# import numpy as np

# N = 5_000_000
# L = -1000
# R = 1000
# THREAD_COUNTS = [1, 2, 4, 8]


# def process_part(part):
#     total = int(part.sum())
#     mn = int(part.min())
#     mx = int(part.max())
#     cnt = int(np.count_nonzero((part >= L) & (part <= R)))
#     return total, mn, mx, cnt


# def sequential(a):
#     return process_part(a)


# def parallel(a, num_threads):
#     n = len(a)
#     num_threads = min(num_threads, n)
#     step = (n + num_threads - 1) // num_threads
#     results = [None] * num_threads

#     def worker(idx, lo, hi):
#         results[idx] = process_part(a[lo:hi])

#     threads = []
#     for i in range(num_threads):
#         lo = i * step
#         hi = min(lo + step, n)
#         t = threading.Thread(target=worker, args=(i, lo, hi))
#         threads.append(t)
#         t.start()
#     for t in threads:
#         t.join()
#     total = 0
#     mn = results[0][1]
#     mx = results[0][2]
#     cnt = 0
#     for s, p_mn, p_mx, c in results:
#         total += s
#         mn = min(mn, p_mn)
#         mx = max(mx, p_mx)
#         cnt += c
#     return total, mn, mx, cnt


# def main():
#     rng = np.random.default_rng(42)
#     a = rng.integers(-10**6, 10**6 + 1, size=N, dtype=np.int64)
#     t0 = time.perf_counter()
#     ref = sequential(a)
#     t_seq = time.perf_counter() - t0
#     print(f"Размер массива: {N}, диапазон [{L}, {R}]")
#     print(f"Последовательно: {t_seq:.4f} с")
#     print(f"Сумма: {ref[0]}, минимум: {ref[1]}, максимум: {ref[2]}, в диапазоне: {ref[3]}")
#     print(f"{'Потоки':>6} {'Время, с':>10} {'Ускорение':>10} {'Совпадает':>10}")
#     for k in THREAD_COUNTS:
#         t0 = time.perf_counter()
#         res = parallel(a, k)
#         dt = time.perf_counter() - t0
#         print(f"{k:>6} {dt:>10.4f} {t_seq / dt:>10.2f} {str(res == ref):>10}")


# if __name__ == "__main__":
#     main()

2
# import threading
# import time
# import numpy as np

# SIZES = [100, 300, 500]
# THREAD_COUNTS = [1, 2, 4, 8]


# def matmul_sequential(a, b):
#     return a @ b


# def matmul_parallel(a, b, num_threads):
#     n = len(a)
#     num_threads = min(num_threads, n)
#     step = (n + num_threads - 1) // num_threads
#     c = np.empty((n, n), dtype=a.dtype)

#     def worker(lo, hi):
#         c[lo:hi] = a[lo:hi] @ b

#     threads = []
#     for i in range(num_threads):
#         lo = i * step
#         hi = min(lo + step, n)
#         t = threading.Thread(target=worker, args=(lo, hi))
#         threads.append(t)
#         t.start()
#     for t in threads:
#         t.join()
#     return c


# def main():
#     rng = np.random.default_rng(42)
#     for n in SIZES:
#         a = rng.integers(0, 10, size=(n, n), dtype=np.int64)
#         b = rng.integers(0, 10, size=(n, n), dtype=np.int64)
#         t0 = time.perf_counter()
#         ref = matmul_sequential(a, b)
#         t_seq = time.perf_counter() - t0
#         print(f"Матрицы {n} x {n}")
#         print(f"Последовательно: {t_seq:.4f} с")
#         print(f"{'Потоки':>6} {'Время, с':>10} {'Ускорение':>10} {'Совпадает':>10}")
#         for k in THREAD_COUNTS:
#             t0 = time.perf_counter()
#             c = matmul_parallel(a, b, k)
#             dt = time.perf_counter() - t0
#             ok = np.array_equal(c, ref)
#             print(f"{k:>6} {dt:>10.4f} {t_seq / dt:>10.2f} {str(ok):>10}")
#         print()


# if __name__ == "__main__":
#     main()

3
import math
import threading
import time
import numpy as np

LIMITS = [1_000_000, 5_000_000, 10_000_000]
THREAD_COUNTS = [1, 2, 4, 8]


def base_primes(limit):
    if limit < 2:
        return []
    flags = [True] * (limit + 1)
    flags[0] = flags[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            for m in range(p * p, limit + 1, p):
                flags[m] = False
    return [i for i in range(2, limit + 1) if flags[i]]


def sieve_sequential(n):
    if n < 2:
        return 0
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[0] = is_prime[1] = False
    for p in range(2, math.isqrt(n) + 1):
        if is_prime[p]:
            is_prime[p * p::p] = False
    return int(np.count_nonzero(is_prime))


def count_segment(lo, hi, primes):
    if hi < lo:
        return 0
    seg = np.ones(hi - lo + 1, dtype=bool)
    for p in primes:
        pp = p * p
        if pp > hi:
            break
        start = pp if pp >= lo else ((lo + p - 1) // p) * p
        seg[start - lo::p] = False
    return int(np.count_nonzero(seg))


def sieve_parallel(n, num_threads):
    if n < 2:
        return 0
    primes = base_primes(math.isqrt(n))
    amount = n - 1
    num_threads = min(num_threads, amount)
    step = (amount + num_threads - 1) // num_threads
    results = [0] * num_threads

    def worker(idx, lo, hi):
        results[idx] = count_segment(lo, hi, primes)

    threads = []
    for i in range(num_threads):
        lo = 2 + i * step
        hi = min(lo + step - 1, n)
        t = threading.Thread(target=worker, args=(i, lo, hi))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return sum(results)


def main():
    for n in LIMITS:
        t0 = time.perf_counter()
        ref = sieve_sequential(n)
        t_seq = time.perf_counter() - t0
        print(f"N = {n}")
        print(f"Последовательное решето: {t_seq:.4f} с, простых: {ref}")
        print(f"{'Потоки':>6} {'Время, с':>10} {'Ускорение':>10} {'Совпадает':>10}")
        for k in THREAD_COUNTS:
            t0 = time.perf_counter()
            cnt = sieve_parallel(n, k)
            dt = time.perf_counter() - t0
            print(f"{k:>6} {dt:>10.4f} {t_seq / dt:>10.2f} {str(cnt == ref):>10}")
        print()


if __name__ == "__main__":
    main()