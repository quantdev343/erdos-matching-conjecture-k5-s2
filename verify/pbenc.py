"""Own pseudo-Boolean encoding: sum_i w_i*x_i >= K via a column-compression
(Wallace/Dadda style) adder network with full Tseitin equivalences, followed by a
ripple comparator. All auxiliary variables are functionally determined by the
inputs, so: CNF satisfiable  <=>  exists x with sum w_i x_i >= K (and other clauses).
"""


class CNF:
    def __init__(self, nvars=0):
        self.nv = nvars
        self.clauses = []

    def new(self):
        self.nv += 1
        return self.nv

    def add(self, c):
        self.clauses.append(list(c))

    def write_dimacs(self, path):
        with open(path, "w", newline="\r\n") as f:
            f.write(f"p cnf {self.nv} {len(self.clauses)}\n")
            for c in self.clauses:
                f.write(" ".join(map(str, c)) + " 0\n")


def xor3(cnf, a, b, c):
    s = cnf.new()
    # s <-> a^b^c : forbid each of the 8 rows where s != parity
    for va in (0, 1):
        for vb in (0, 1):
            for vc in (0, 1):
                par = va ^ vb ^ vc
                lits = [(-a if va else a), (-b if vb else b), (-c if vc else c)]
                cnf.add(lits + [s if par else -s])
    return s


def maj3(cnf, a, b, c):
    m = cnf.new()
    for x, y in ((a, b), (a, c), (b, c)):
        cnf.add([-x, -y, m])
        cnf.add([x, y, -m])
    return m


def xor2(cnf, a, b):
    s = cnf.new()
    cnf.add([-a, -b, -s]); cnf.add([a, b, -s])
    cnf.add([a, -b, s]); cnf.add([-a, b, s])
    return s


def and2(cnf, a, b):
    m = cnf.new()
    cnf.add([-m, a]); cnf.add([-m, b]); cnf.add([-a, -b, m])
    return m


def or2(cnf, a, b):
    m = cnf.new()
    cnf.add([m, -a]); cnf.add([m, -b]); cnf.add([a, b, -m])
    return m


def weighted_sum_bits(cnf, terms):
    """terms: list of (literal, positive int weight). Returns list of output bit
    literals (LSB first), None meaning constant 0."""
    buckets = {}
    for lit, w in terms:
        p = 0
        while w:
            if w & 1:
                buckets.setdefault(p, []).append(lit)
            w >>= 1
            p += 1
    out = []
    p = 0
    while buckets and p <= max(buckets):
        col = buckets.get(p, [])
        i = 0
        while len(col) - i >= 3:
            a, b, c = col[i], col[i + 1], col[i + 2]
            i += 3
            col.append(xor3(cnf, a, b, c))
            buckets.setdefault(p + 1, []).append(maj3(cnf, a, b, c))
        if len(col) - i == 2:
            a, b = col[i], col[i + 1]
            i += 2
            col.append(xor2(cnf, a, b))
            buckets.setdefault(p + 1, []).append(and2(cnf, a, b))
        rem = col[i:]
        assert len(rem) <= 1
        out.append(rem[0] if rem else None)
        p += 1
    return out


def assert_geq(cnf, bits, K):
    """Assert (number with bits) >= K."""
    if K <= 0:
        return
    m = len(bits)
    if K >= (1 << m):
        cnf.add([])  # impossible
        return
    TRUE, FALSE = "T", "F"
    ge = TRUE
    for i in range(m):
        s = bits[i] if bits[i] is not None else FALSE
        if (K >> i) & 1:
            # ge = s AND ge
            if s == FALSE or ge == FALSE:
                ge = FALSE
            elif s == TRUE:
                pass
            elif ge == TRUE:
                ge = s
            else:
                ge = and2(cnf, s, ge)
        else:
            # ge = s OR ge
            if s == TRUE or ge == TRUE:
                ge = TRUE
            elif s == FALSE:
                pass
            elif ge == FALSE:
                ge = s
            else:
                ge = or2(cnf, s, ge)
    if ge == FALSE:
        cnf.add([])
    elif ge != TRUE:
        cnf.add([ge])
