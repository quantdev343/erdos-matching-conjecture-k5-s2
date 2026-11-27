from math import factorial
from emcv2 import partitions
c = 0; seen = set()
for P in partitions(4, 3):
    c += 1
    key = frozenset(P)
    assert len(key) == 4 and sorted(x for B in P for x in B) == list(range(1, 17))
print("partitions of [16] into 4 4-sets:", c, "formula", factorial(16)//(factorial(4)**4*factorial(4)))
# uniqueness check on a smaller case k=3,s=3 (m=12) and k=2,s=3
for k, s in [(2, 3), (3, 3), (2, 2), (3, 2)]:
    L = [frozenset(P) for P in partitions(k, s)]
    m = k*(s+1)
    print(k, s, len(L), len(set(L)), factorial(m)//(factorial(k)**(s+1)*factorial(s+1)))
