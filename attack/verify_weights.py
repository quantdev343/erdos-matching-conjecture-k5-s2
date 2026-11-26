"""Brute-force check of the weights w_n(B) = #{A in C([n],k): B*(A) = B}, B*(A)_i = min(a_i, m-k+i),
and that B*(A) is a k-subset of [m] with B*(A) <= A componentwise."""
from itertools import combinations
from collections import Counter
from emc_model import build, weights

for k, ns in [(3, range(9, 20)), (4, range(12, 22)), (5, range(15, 25)), (6, range(18, 29))]:
    m = 3 * k
    sets = build(k)[0] if k < 6 else list(combinations(range(1, m + 1), k))
    for n in ns:
        cnt = Counter()
        for A in combinations(range(1, n + 1), k):
            B = tuple(min(a, m - k + i + 1) for i, a in enumerate(A))
            assert all(B[i] < B[i + 1] for i in range(k - 1)) and B[-1] <= m
            assert all(b <= a for a, b in zip(A, B))
            cnt[B] += 1
        w = weights(sets, k, n)
        assert all(cnt[B] == wi for B, wi in zip(sets, w)), (k, n)
    print("weights ok k =", k)
