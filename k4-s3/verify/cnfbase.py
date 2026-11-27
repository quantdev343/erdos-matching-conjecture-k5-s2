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
        with open(path, "w") as f:
            f.write(f"p cnf {self.nv} {len(self.clauses)}\n")
            for c in self.clauses:
                f.write(" ".join(map(str, c)) + " 0\n")

