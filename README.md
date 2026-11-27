# The Erdős Matching Conjecture: the cases $k=5$, $s=2$ and $k=4$, $s=3$, settled for every $n$

**Source.** P. Erdős, *A problem on independent r-tuples*, Ann. Univ. Sci. Budapest. 8 (1965); listed as [erdosproblems #1020](https://www.erdosproblems.com/1020). On that page $r$ is our $k$, and the site's $k$ is our $s+1$.

**The conjecture (EMC).** Let $m(n,k,s)$ be the largest size of a family $\mathcal F\subseteq\binom{[n]}{k}$ with no $s+1$ pairwise disjoint members. For $n\ge k(s+1)$,

$$m(n,k,s)=\max\left\lbrace \binom nk-\binom{n-s}k,\ \binom{k(s+1)-1}k\right \rbrace .$$

The two terms are attained by the **star** (all $k$-sets meeting $[s]$) and the **clique** $\binom{[k(s+1)-1]}{k}$.

**The case here: $k=5$, $s=2$.** These are families of 5-subsets of $[n]$ with no 3 pairwise disjoint members. The conjectured values are:
- $n=15$: $\binom{14}{5}=2002$.
- $n\ge16$: $\binom n5-\binom{n-2}5$. The star term already wins at $n=16$ ($2366>2002$).

## Status before this work

| $n$ | status | reference |
|---|---|---|
| $\le 14$ | trivial | $n<k(s+1)$: then $\binom{[n]}{5}$ itself has no 3 disjoint members |
| $15$ | proved | Kleitman 1968, J. Combin. Theory 5, 157–163 (the case $n=k(s+1)$) |
| $16,\dots,22$ | **open** | |
| $\ge 23$ | proved | Frankl, *Improved bounds for Erdős' Matching Conjecture*, JCTA 120 (2013): $n\ge(2s+1)k-s=23$ |

None of the other known ranges reaches $k=5$, $s=2$, $16\le n\le 22$:
- **Frankl, Israel J. Math. 222 (2017) 421–430**, doi:10.1007/s11856-017-1595-7. As quoted in Kolupaev–Kupavskii, it needs $s>k$ and $(s+1)k\le n<(s+1)(k+k^{-2k-1}/2)$, so it does not apply.
- **Kolupaev–Kupavskii**, Discrete Math. 346 (2023) 113304, arXiv:2206.01526. It needs $s>101k^3$.
- **Frankl–Kupavskii**, JCTB 157 (2022) 366–400, arXiv:1806.08855. It gives $n\ge\frac53sk-\frac23s$, but only for $s\ge s_0$, with $s_0$ not explicit.
- **Frankl–Kupavskii**, arXiv:1607.06126 (JCTB 2019). Its range $n\ge(2+o(1))sk$ has an $o(1)$ that is not explicit.
- **Cao–Liu–Zhang**, arXiv:2608.19118, and **Chi–Sun–Wang**, arXiv:2610.16203 (both 2026). Both need $s$ sufficiently large.
- **Martin–Patkós**, arXiv:2404.12971. It treats $n\in\lbrace sk,sk+1 \rbrace$ with $k\to\infty$.
- **Huang–Loh–Sudakov** (CPC 2012), **Bollobás–Daykin–Erdős** (1976) and **Frankl–Łuczak–Mieczkowska** (EJC 2012) are weaker than $n\ge23$ here.
- The $k=3$ papers (Frankl–Rödl–Ruciński, Łuczak–Mieczkowska, Frankl 2017) and the $k=4$ papers of 2026 (Frankl–Lu–Ma–Wu, Hou–Hu–Liu) are about other $k$.
- **Mishra, *Erdős Matching (Conjecture) Theorem*, arXiv:2602.01471** claimed a proof for all $k,s,n$. It is **not a valid proof**:
  - a concrete error in its Lemma 4 was posted on the erdosproblems #1020 forum (Feb 2026), with a counterexample to the paper's algorithm at $n=6$, $k=2$, $s=3$;
  - the paper is withdrawn, and the v6 comment says there is a major error the author cannot fix.

Searches were made on 2026-11-26 using web search plus arXiv abstract and HTML pages. Paywalled journal versions were not read. A short or obscure note proving the case could have been missed. Details: [`attack/LITERATURE.md`](attack/LITERATURE.md) and §5 of [`verify/VERIFY.md`](verify/VERIFY.md).

## Result

> **Theorem (computer-proved).** For every $16\le n\le 22$,
> $$m(n,5,2)=\binom n5-\binom{n-2}5 .$$
> Together with Kleitman ($n=15$) and Frankl 2013 ($n\ge23$), the Erdős Matching Conjecture holds for $k=5$, $s=2$ and **all** $n$.

| $n$ | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|
| $m(n,5,2)$ | 2366 | 3185 | 4200 | 5440 | 6936 | 8721 | 10830 |

- The lower bound is the star of $\lbrace 1,2 \rbrace$: every member meets $\lbrace 1,2 \rbrace$, so no 3 members are pairwise disjoint.
- The upper bound, for each $n$, is a DRAT refutation that drat-trim checks (`s VERIFIED`).
- There are two upper-bound certificates per $n$, from **two independently written pipelines** (see below).

**Secondary result: $k=4$, $s=2$, $n=13,\dots,17$.** The same method gives $m(n,4,2)=\binom n4-\binom{n-2}4$ for $n=13..17$, with values 385, 506, 650, 819 and 1015. Both pipelines certify these.
- With Kleitman ($n=12$) and Frankl 2013 ($n\ge(2s+1)k-s=18$), this would close $k=4$, $s=2$ for all $n$.
- **Caveat.** Two 2026 papers treat $k=4$: Frankl–Lu–Ma–Wu, arXiv:2602.19230, and Hou–Hu–Liu, arXiv:2605.26060.
  - They were reported to need $n\ge n_0$ or large $s$.
  - We did not read them in full. We have **not** ruled out that they already cover $n=13..17$.
  - So for $k=4$ we claim only the certificates, not novelty.

## Second full case: $k=4$, $s=3$ (no 4 pairwise disjoint 4-sets)

> **Theorem (computer-proved).** For every $17\le n\le 24$,
> $$m(n,4,3)=\binom n4-\binom{n-3}4 .$$
> Kleitman covers $n=16$ and Frankl 2013 covers $n\ge(2s+1)k-s=25$. So the Erdős Matching Conjecture holds for $k=4$, $s=3$ and **all** $n$.

| $n$ | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---|---|---|---|---|---|---|---|
| $m(n,4,3)$ | 1379 | 1695 | 2056 | 2465 | 2925 | 3439 | 4010 | 4641 |

**Method.** The same reduction, re-proved for general $(k,s)$ with $m=k(s+1)$:
- shifting;
- a shifted family has $s+1$ disjoint members iff $s+1$ of its members partition $[m]$;
- projection into $\binom{[m]}{k}$ with fibre weights $\binom{n-m+t}{t}$.

The encoding has 1820 set variables and all 2,627,625 partitions of $[16]$ into four 4-sets.

**Verification.** There are two independently written pipelines:
- [`k4-s3/attack/`](k4-s3/attack/): the first pipeline;
- [`k4-s3/verify/`](k4-s3/verify/): the independent pipeline, whose code was written before looking at the first.

Each pipeline:
- gives drat-trim-verified UNSAT certificates for every $n=17..24$;
- reproduces Kleitman ($n=16$) and Frankl ($n=25,26$) exactly;
- has an exact ILP that agrees for every $n=16..26$.

There are also two cross-checks at $n=17$:
- an **unreduced** SAT model over all of $\binom{[17]}{4}$, drat-trim verified;
- a direct MILP over all 44,669,625 four-matchings of $[17]$.

The independent pipeline also ran drat-trim on the first pipeline's certificates and audited its CNFs clause by clause.

**Files.**
- Shipped: the small proofs ($n=20..24$, gzipped), every drat-trim log, and full sha256 tables.
- Not shipped: the CNFs (about 100 MB each) and the $n=17..19$ proofs. The generators are deterministic: `make_cnf.py` reproduces the CNFs byte for byte, which was confirmed for $n=20$ and $24$.

**Literature.**
- The 2026 $k=4$ papers do not reach $s=3$ at small $n$:
  - arXiv:2602.19230 needs $n\ge 10^{10^7}$;
  - arXiv:2605.26060 needs $s\ge 6004$.
- Frankl 2017 gives only $n=16$ here.

**Partial result for $k=6$, $s=2$** (not complete). Certificates exist for $n=20,21,23,24,25,27$. $n=19$ resisted every attempt, so this case stays **open**.

## Human proof for $n\ge 20$ (and a lemma for every $k$)

The computer certificates are not the only evidence. [`human/PROOF.md`](human/PROOF.md), about 5 pages, gives a **human-readable proof of the $k=5$, $s=2$ case for every $n\ge 20$**. It does not use Frankl 2013. Its only external inputs are the shifting lemma and Kleitman's averaging bound at $n=3k$.

| $n$ | how it is proved |
|---|---|
| 15 | Kleitman 1968 |
| 16, 17, 18 | the SAT/DRAT certificates above |
| 19 | a small exact LP certificate (about 7k rational multipliers), checked by two independent programs: `human/check_certs.py` and `human/review/my_cert_check.py` |
| $\ge 20$ | **human proof** (`human/PROOF.md`) |

- **Theorem B (any $k$, $n\ge 3k+1$).** If every member of the shifted trace containing $3k$ meets $\lbrace 1,2\rbrace$, then the family satisfies EMC. The proof is a double count over partition triples that separate 1 and 2.
- **The remaining case**, where some member avoids $\lbrace 1,2\rbrace$ and contains $3k$, is handled by a stability chain:
  - Kleitman's bound at levels $k=3,4,5$;
  - a Katona-circle bound for cross-intersecting families;
  - Theorem B at lower levels.
  - The chain closes for $n\ge 20$.
- The extension to general $k$ is **not** claimed. The chain should give some threshold $n_0(k)$, but this is not proved.

**Independent review:** [`human/review/INDEPENDENT_REVIEW.md`](human/review/INDEPENDENT_REVIEW.md). The reviewer re-derived every lemma and found no error, then re-checked the $n=19$ certificate with separately written code. Re-run the checks:

```sh
cd human
python verify_numbers.py
python check_certs.py certs_n19.json certs_n19_B.json
cd review && python my_cert_check.py ../certs_n19.json ../certs_n19_B.json
```

## The reduction (what the certificates rely on)

Notation: $k$-sets are sorted tuples $A=(a_1<\dots<a_k)$, and $B\le A$ means $b_i\le a_i$ for all $i$. Here $s=2$, so "no 3 pairwise disjoint members" means $\nu(\mathcal F)\le 2$. We write $m=3k$; for $k=5$, $m=15$.

**Lemma 1 (shifting is WLOG).** If $\nu(\mathcal F)\le 2$, there is a family $\mathcal F'$ with $|\mathcal F'|=|\mathcal F|$, $\nu(\mathcal F')\le2$ that is a down-set: $A\in\mathcal F'$ and $B\le A$ imply $B\in\mathcal F'$.

*Proof.*
1. For $i<j$, Frankl's shift $S_{ij}$ replaces $A$ by $A-j+i$ when $j\in A$, $i\notin A$ and $A-j+i\notin\mathcal F$. It is injective, so $|S_{ij}(\mathcal F)|=|\mathcal F|$.
2. **$\nu$ does not increase.** Let $A_1,\dots,A_{s+1}$ be pairwise disjoint in $S_{ij}(\mathcal F)$.
   - A new member contains $i$, so at most one $A_l$ is new, say $A_1=A_1'-j+i$ with $A_1'\in\mathcal F$.
   - If no other $A_l$ contains $j$, then $A_1',A_2,\dots$ are pairwise disjoint in $\mathcal F$.
   - Otherwise $j\in A_2\in\mathcal F$ and $i\notin A_2$. $A_2$ was not moved, so $A_2-j+i\in\mathcal F$. Then $A_1',\ A_2-j+i,\ A_3,\dots$ are pairwise disjoint in $\mathcal F$.
3. $\sum_{A}\sum_{a\in A}a$ drops with every nontrivial shift, so shifting terminates, at a family with $S_{ij}(\mathcal F)=\mathcal F$ for all $i<j$.
4. **Such a fixed point is a down-set.** Let $B\le A$, $B\ne A$, and let $i$ be the first index with $b_i<a_i$. Then $a_i-1\notin A$, and $A'=A-a_i+(a_i-1)$ is in $\mathcal F$ with $B\le A'$. Induct on $\sum a_i$. ∎

This also shows that the down-set property is generated by the *elementary* steps $x_A\to x_{A-e_i}$, which is all the CNFs encode.

**Lemma 2 (disjoint triples can be pushed into $[3k]$).** A shifted $\mathcal F$ has 3 pairwise disjoint members iff $G:=\mathcal F\cap\binom{[3k]}k$ contains 3 members partitioning $[3k]$.

*Proof.*
1. Let $A_1,A_2,A_3$ be pairwise disjoint with union $U$, and let $\varphi:U\to[3k]$ be the order-preserving bijection.
2. The $r$-th smallest $u\in U$ is $\ge r$, so $\varphi(u)\le u$.
3. $\varphi$ is monotone, so $\varphi(A_l)\le A_l$ coordinatewise, and hence $\varphi(A_l)\in\mathcal F$.
4. The three images partition $[3k]$. The converse is trivial. ∎

**Lemma 3 (projection and fibre weights).** Put $B^*(A)=(\min(a_i,2k+i))_i$. Then:
- $B^*(A)$ is a $k$-subset of $[3k]$ with $B^*(A)\le A$. So $A\in\mathcal F\Rightarrow B^*(A)\in G$ for shifted $\mathcal F$.
- Call coordinate $i$ of $B$ **saturated** if $b_i=2k+i$. The saturated coordinates form a suffix; let $t=t(B)$ be their number. Then
  $$w_n(B):=\operatorname{card}\lbrace A\in\tbinom{[n]}k: B^*(A)=B \rbrace =\binom{n-3k+t}{t}.$$
  For $k=5$ this is $\binom{n-15+t}{t}$, $t\in\lbrace 0,\dots,5 \rbrace$.

*Proof.*
1. **$B^*(A)$ is strictly increasing.** If $a_{i+1}\le 2k+i+1$, then $a_i\le 2k+i$ and both coordinates are unchanged. Otherwise coordinate $i+1$ equals $2k+i+1>$ coordinate $i$.
2. **Saturated coordinates form a suffix.** If $b_i=2k+i$, then $2k+i<b_{i+1}\le 2k+i+1$.
3. **The fibre.** $A$ is in the fibre of $B$ iff $a_i=b_i$ on the $k-t$ unsaturated coordinates, and the last $t$ coordinates form any $t$-subset of $\lbrace 3k-t+1,\dots,n \rbrace$. These automatically exceed $b_{k-t}\le 3k-t-1$. ∎

With $j=k-t$ this is the formula $\binom{n-2k-j}{k-j}$ used in [`attack/emc_model.py`](attack/emc_model.py).

**Consequence.** For shifted $\mathcal F$ with $\nu\le2$,
$$|\mathcal F|=\sum_{B\in G}\operatorname{card}\lbrace A\in\mathcal F:B^*(A)=B \rbrace \le\sum_{B\in G}w_n(B).$$
Here $G$ is a down-set of $\binom{[3k]}k$ that contains no partition of $[3k]$ into 3 members. So EMC at $(k,n,s=2)$ follows from:

> **(★)** every down-set $G\subseteq\binom{[15]}5$ with no 3-partition of $[15]$ has $\sum_{B\in G}w_n(B)\le T_n:=\binom n5-\binom{n-2}5$.

- The bound is **attained**. The star of $\lbrace 1,2 \rbrace$ has trace $\lbrace B:b_1\le2 \rbrace$ (1716 sets), which is shifted and has no 3-partition. Its weight is exactly $T_n$.
- For $n\ge16$, the optimal trace has $|G|=1716$, which is the star trace. This holds for pipeline B's SAT models at threshold $T_n$ and for pipeline A's MaxSAT optima.
- One 3003-variable model covers every $n$; only the weights $w_n$ change.

## The encodings

Both pipelines decide "is there $G$ violating (★)?", i.e. $\sum w_n(B)x_B\ge T_n+1$, and need **UNSAT**.

The common part:
- **Variables.** One variable $x_B$ for each of the 3003 sets $B\in\binom{[15]}5$, numbered in lexicographic order.
- **Down-set clauses.** $\neg x_A\lor x_{A-e_i}$ for the 10010 elementary steps.
- **Partition clauses.** $\neg x_A\lor\neg x_B\lor\neg x_C$ for all 126126 partitions of $[15]$.

The pseudo-Boolean constraint differs between the pipelines.

**Pipeline A, original** ([`attack/`](attack/); [`make_cnf.py`](attack/make_cnf.py) and [`emc_model.py`](attack/emc_model.py)).
- **Totalizers.** The sets are grouped by $t(B)$, so all sets in a group have equal weight. Each group gets a generalized totalizer, with node variable $o_v$ meaning "sum below this node $\ge v$" and leaves capped at $T+1$.
- **Merge.** The groups are chain-merged with cap $T+1$, using only "downward" clauses: $\neg o^N_{\mathrm{succ}(a+b)}\lor o^L_{\mathrm{succ}(a)}\lor o^R_{\mathrm{succ}(b)}$, plus order clauses $o_{v'}\to o_v$.
- **Root.** A unit clause $o_{T+1}$.

**Pipeline B, independent verifier** ([`verify/`](verify/); [`emcv.py`](verify/emcv.py), [`model.py`](verify/model.py) and [`pbenc2.py`](verify/pbenc2.py)). It was written from scratch, before reading pipeline A's code.
- **Encoding 2** (main).
  - Each equal-weight group goes through a Batcher odd–even merge sorting network, with only the downward comparator clauses $hi\to a\lor b$, $lo\to a$, $lo\to b$.
  - The groups are then merged by value-set nodes, heaviest group first, capped at $K=T+1$.
- **Encoding 1** ([`pbenc.py`](verify/pbenc.py)). A column-compression adder network with full Tseitin equivalences, followed by a ripple comparator. It is sound and complete, but propagates poorly. It was used for $k=3$, $k=4$ and for a second $n=22$ certificate.

**Why UNSAT implies (★).**
- In both PB encodings every clause is true under the intended meaning of its auxiliary variables ("this node's sum is $\ge v$", "at least $i$ inputs are true").
- So any real $G$ with weight $\ge T+1$ extends to a satisfying assignment.
- Hence UNSAT means (★) holds. This soundness direction is the only one the proof needs.
- Completeness was also tested: SAT at threshold $T$, and the decoded model was re-checked by brute force.

## Certificates

The solver is CaDiCaL 1.9.5 through python-sat 1.9.dev25 (`Solver(name="cd19"/"cadical195", with_proof=True)`). The checker is [drat-trim](https://github.com/marijnheule/drat-trim), `drat-trim.c` from master, sha256 `d834b649f437e091597f5347f259b9f681087f89ca0844d0cee250a1a1a0c2ee`. **Every proof listed below was checked: `s VERIFIED`.**
- Sizes are uncompressed.
- Times are wall-clock seconds on one ordinary desktop core.
- "Shipped" says what is in this repository: both files gzipped, only the DRAT, or neither ("regen"). Full sha256 values are in `attack/certs/sha256.txt` and `verify/certs/sha256.txt`, and also below.

### Pipeline A: $k=5$

| $n$ | $T_n$ | vars | clauses | CNF bytes | solve s | check s | DRAT bytes | core (clauses / lemmas) | shipped |
|---|---|---|---|---|---|---|---|---|---|
| 16 | 2366 | 45843 | 4247441 | 92,518,327 | 37.9 | 55.9 | 139,764,891 | 53025 / 11534 | regen |
| 17 | 3185 | 49938 | 4536211 | 98,830,956 | 25.5 | 33.0 | 80,013,573 | 31016 / 2173 | regen |
| 18 | 4200 | 55013 | 4821471 | 105,058,111 | 11.4 | 14.3 | 43,749,400 | 12653 / 1479 | DRAT |
| 19 | 5440 | 61213 | 5093792 | 110,991,065 | 6.2 | 7.8 | 423,403 | 9306 / 90 | DRAT |
| 20 | 6936 | 68048 | 5344807 | 116,452,787 | 8.6 | 9.7 | 471,773 | 9461 / 80 | DRAT |
| 21 | 8721 | 75903 | 5609071 | 122,199,434 | 8.1 | 8.6 | 493,192 | 6756 / 23 | DRAT |
| 22 | 10830 | 85054 | 5890582 | 128,316,516 | 6.7 | 8.2 | 629,255 | 5863 / 38 | CNF + DRAT |

The first line of `attack/certs/summary.txt` is a stale $n=16$ run from an earlier, weaker encoding, whose files were overwritten. It was also VERIFIED. The valid $n=16$ line is the later one, and its hashes are in the table below.

### Pipeline B: $k=5$ (encoding 2 unless noted)

| $n$ | $T_n$ | vars | clauses | CNF bytes | solve s | check s | DRAT bytes | core (clauses / lemmas) | HiGHS ILP opt | shipped |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 2366 | 163468 | 3836673 | 88,663,020 | 106.2 | 121.4 | 235,507,194 | 121277 / 62265 | 2366 | regen |
| 17 | 3185 | 166188 | 6075835 | 141,159,151 | 51.1 | 70.0 | 214,081,053 | 94193 / 5079 | 3185 | regen |
| 18 | 4200 | 167912 | 7635151 | 179,413,149 | 25.3 | 50.9 | 219,508,805 | 77336 / 583 | 4200 | regen |
| 19 | 5440 | 167421 | 4940772 | 114,513,664 | 12.7 | 12.3 | 961,040 | 64208 / 75 | 5440 | DRAT |
| 20 | 6936 | 172626 | 12690494 | 301,451,049 | 34.6 | 85.2 | 354,707,176 | 59830 / 1608 | 6936 | regen |
| 21 | 8721 | 168288 | 2931554 | 67,718,395 | 8.0 | 8.0 | 275,436 | 63736 / 96 | 8721 | CNF + DRAT |
| 22 | 10830 | 176056 | 11059854 | 261,341,550 | 17.1 | 23.2 | 766,911 | 55466 / 40 | 10830 | DRAT |
| 22 (enc. 1) | 10830 | 9839 | 183898 | 3,709,119 | 37.3 | 119.6 | 104,164,924 | 39653 / 273290 | | CNF + DRAT |

The ILP column is HiGHS (scipy `milp`) on the same reduced problem, with gap 0. It is solver agreement only, not a certificate.

### sha256 of the $k=5$ certificates (uncompressed files)

```
# pipeline A (attack/certs)
4539bc8ba331e7087772b1fa95753703fc6ebeaf2706055195b30d5c7b5c17f6  emc_k5_n16.cnf
f70862fad99d727441b5847ec18a232f464a78eb99717702ce169dd727846c72  emc_k5_n16.drat
c384389e35c1132e28976a27d58cea28a727fe59067db0f1fc4c490eb4e19ce5  emc_k5_n17.cnf
77623ec233adfbfea6aab7f15de5803b16dd1a180bcc17961ce373dc6b523480  emc_k5_n17.drat
3ce4ae011e4446a9efea7e3fefcac0c17bd7dd38719fc3caad57af18ce1590fd  emc_k5_n18.cnf
7841b368bfffed3c678eca80a88c869d08c57f49a1a2befd05bb2c652b059dc6  emc_k5_n18.drat
d18ec3df86716e12e7164983e9dd173fe16964e09b9667c7af070ef386ef3991  emc_k5_n19.cnf
fce429a72884e112429f304fe219abd079de967f7e8d0cd5b08aa70ef113cfc8  emc_k5_n19.drat
d4a12fb0f38c51668646df6ca6f9cd76fe8546c0223ba11c4c3a301b7d33880f  emc_k5_n20.cnf
477d673cf67a041b931a56b640af94d39d1c615155a515f440ad7abdda3b6f66  emc_k5_n20.drat
33fc90ab5ee3e7cb0ceed570cea4e0eefdf09e7e27b8baa7720ceec5148f9e13  emc_k5_n21.cnf
b84c9e31d79dee65538d5e5390b88067be0ef3b8bda46b8b1f9834eecc5b23d7  emc_k5_n21.drat
7007a3920fef5b6fa89eef4d6beb5a2e9db773003a844a1ce0b21cfbd681d4b8  emc_k5_n22.cnf
1f836ef454f0025fe8cb4e04ff086c06e5dde928514cc132f5a398654190a380  emc_k5_n22.drat
# pipeline B (verify/certs)
dbe0d84cece0e56dd68514511131fd88fab84875044596da1eeed7e5aeeff63c  v_k5_n16_e2.cnf
793e3f9e30510165d7289962e84f67646c658341f3fec510da3f905eb74743d7  v_k5_n16_e2.drat
bee181d55c4f4589b112237e6725e9f27fa6ba4a1f07296ef7db34f8bd3ba062  v_k5_n17_e2.cnf
87823e00a713c29e95b4de607a66bb1ca4bd3b954a2337000e87946c1f2c7ead  v_k5_n17_e2.drat
03d02dd7e7e7e63d0f741bcf21e34aa7b05b493210a07ea397ba2f5334140997  v_k5_n18_e2.cnf
92c14a7695b536039c70947cb7cb308137f3253b3861dfc69ccd843b285d4383  v_k5_n18_e2.drat
3043b6f29a533363f5c7bb78ada271b4ba36b3edd4dc55751caa71d4c9e674cf  v_k5_n19_e2.cnf
c95addc2843e8664ce248e9e560d16f2a39af8845c41dfc67ab614b1fb3c836d  v_k5_n19_e2.drat
bc7d527217c0aa5ec344457b50824939c652bb3423a09f2e058d313e8e587c5b  v_k5_n20_e2.cnf
bf4646c5728c7c48fcec228e5523f6898e0566d3951228808f12d07d90886177  v_k5_n20_e2.drat
43277077bc1a2cd3da928af3b7a9654e5d2006983629af863e77a36a847bc50f  v_k5_n21_e2.cnf
dbd50d62dc1f9841725e39cf1956951918f35c397758605bd30afcd9165ebc99  v_k5_n21_e2.drat
a12c00889b994bbb89d115e18266e638c0ba5ae473bda87d0e2256c195301f8b  v_k5_n22_e2.cnf
36257180f13a2640649d82720fff93ba75f7f1c7dadb6f4e037831d631899635  v_k5_n22_e2.drat
2464ead4c6e5b7d5ff2803cf37ef9dcca06e2f2e01d6f809abe55003aee808da  v_k5_n22.cnf
3bc6f56171e63a35210e9e76e3d86f136a06736d685060acd5c60c015491976b  v_k5_n22.drat
```

### $k=4$, $n=13..17$ (both pipelines; all shipped as CNF + DRAT)

| $n$ | $T_n$ | A: vars / clauses | A: DRAT bytes | B (enc. 2): vars / clauses | B: DRAT bytes | B (enc. 1) | ILP |
|---|---|---|---|---|---|---|---|
| 13 | 385 | 5971 / 125876 | 46,078 | 16761 / 121708 | 2,604,357 | VERIFIED (regen) | 385 |
| 14 | 506 | 6455 / 132858 | 45,908 | 17137 / 172587 | 57,229 | VERIFIED (regen) | 506 |
| 15 | 650 | 7031 / 139757 | 17,684 | 17237 / 195421 | 63,611 | VERIFIED (shipped) | 650 |
| 16 | 819 | 7707 / 146632 | 19,834 | 16986 / 87018 | 105,849 | VERIFIED (shipped) | 819 |
| 17 | 1015 | 8491 / 153184 | 23,421 | 17958 / 303876 | 78,528 | VERIFIED (shipped) | 1015 |

Every solve takes under 5 s. The hashes are in the two `sha256.txt` files.

## Validation on known cases

Both pipelines reproduce the known values exactly, and the encodings were tested directly.

| case (known) | check | result |
|---|---|---|
| $k=3$, all $n$ (Frankl) | A: reduced-model MaxSAT optimum, $n=9..14, 20$; threshold UNSAT@$T$ / SAT@$T-1$, $n=9..15$. B: SAT@$T$ + DRAT UNSAT@$T+1$, $n=9..18,20,25,30$ (enc. 1) and $n=9..12,15,20$ (enc. 2) | all equal to EMC; all VERIFIED |
| $k=3$, $n=9..14$; $k=4$, $n=12..15$; $k=5$, $n=15,16$ | **direct model, no trace reduction**: one variable per $k$-subset of $[n]$, shift clauses, a clause per disjoint triple of $[n]$ (A: RC2; B: HiGHS for $k=3$, $n=9..12$ and $k=4$, $n=12,13$) | optimum = EMC, equal to the reduced model ($k=5$, $n=16$: 2,018,016 triple clauses, optimum 2366) |
| $k=4$, $n=12$ (Kleitman), $n=18..20$ (Frankl 2013) | A: MaxSAT + thresholds; B: enc. 1 DRAT ($n=12,18,19,20$), enc. 2 DRAT and ILP ($n=12$) | 330, 1240, 1496, 1785 |
| $k=5$, $n=15$ (Kleitman) | B: enc. 2 DRAT (VERIFIED) + ILP; A: MaxSAT + thresholds | 2002; the SAT model at 2002 is the clique |
| $k=5$, $n=23,24$ (Frankl 2013) | B: enc. 2 DRAT ($n=23$ also enc. 1) + ILP; A: MaxSAT | 13300, 16170 |

Tests of the reduction:
- **Weights.** Brute force over all $A\in\binom{[n]}k$ confirms $w_n(B)$, $B^*(A)\subseteq[3k]$ and $B^*(A)\le A$. A checked $k=3..6$, up to $n=19,21,24,28$; B checked $k=2..5$, up to $n=14,18,20,22$.
- **Lemmas 1 and 2.** These were checked on random families. The shifting lemma held on 130 families; "3 disjoint" ⇔ "3-partition of $[3k]$" held on 560 shifted families. The order equals the closure of elementary steps on $\binom{[9]}3$ and $\binom{[15]}5$.

Tests of the encodings:
- **A.** Random assignments with the intended node meanings satisfy every PB clause. This test caught an early completeness bug (missing order clauses), which could only weaken the CNF. All certificates postdate the fix.
- **B, sorter.** Tested exhaustively on all 0/1 inputs up to 9 bits.
- **B, PB encodings.** Tested on 34334 (enc. 2) and 12954 (enc. 1) input/threshold cases.
- **Cross-audit** ([`verify/audit_claimant.py`](verify/audit_claimant.py)). B's code checked A's CNFs.
  - The clauses over the $x$-variables are *identical* to B's: 136136 for $k=5$, 7095 for $k=4$.
  - A's PB part is SAT iff the weight is $\ge T+1$ on random down-sets.
  - All of A's proofs re-check `s VERIFIED`.

Logs: `attack/results/`, `verify/results/`, and the `*.drattrim.log` files in both `certs/` folders.

## What you have to trust

- **Lemma 1** (the standard shifting lemma) and **Lemmas 2–3** above. All three are short, and were brute-force checked.
- **The generator code.** Either pipeline suffices on its own:
  - **A:** [`emc_model.py`](attack/emc_model.py) + [`make_cnf.py`](attack/make_cnf.py), about 175 lines.
  - **B:** [`emcv.py`](verify/emcv.py) + [`model.py`](verify/model.py) + [`pbenc2.py`](verify/pbenc2.py), plus the 20-line `CNF` class in `pbenc.py`. That is about 225 lines; with the rest of `pbenc.py` for the enc. 1 certificate, about 360.
- **drat-trim.**

The SAT solver is not trusted, because its proofs are checked. MaxSAT and ILP results are only corroboration.

## How to reproduce

Requirements:
- Python 3 with `python-sat` (pysat 1.9.dev25 was used). `scipy` is needed only for `verify/ilp.py`.
- A C compiler for drat-trim.

All commands run from the repository root. The scripts find drat-trim at `drat-trim/drat-trim`, or wherever `$DRAT_TRIM` points. They write into `attack/regen/` and `verify/regen/`; set `$EMC_OUT` to change this.

```sh
git clone https://github.com/marijnheule/drat-trim && (cd drat-trim && make)
# (on Windows: build drat-trim.c with MSVC, mapping getc_unlocked to _getc_nolock, and set DRAT_TRIM)
```

**1. Check the shipped certificates.**

```sh
cd attack/certs     # likewise for verify/certs
gunzip -k *.gz
grep -v '^#' sha256.txt | sha256sum -c --ignore-missing
../../drat-trim/drat-trim emc_k5_n22.cnf emc_k5_n22.drat -t 20000        # expect s VERIFIED (~8 s)
# verify/certs: ../../drat-trim/drat-trim v_k5_n21_e2.cnf v_k5_n21_e2.drat -t 20000
```

**2. DRAT-only cases** (pipeline A $n=18..21$; pipeline B enc. 2 $n=19, 22, 23, 24$). Regenerate the CNF deterministically, compare its sha256 with `sha256.txt`, then check the shipped proof against it:

```sh
(cd attack && mkdir -p regen && python make_cnf.py 5 19 regen/emc_k5_n19.cnf)
(cd verify && python -X utf8 run_sat.py 5 22 --enc 2 --tag e2 --noproof)   # writes verify/regen/v_k5_n22_e2.cnf
sha256sum attack/regen/emc_k5_n19.cnf verify/regen/v_k5_n22_e2.cnf          # compare with certs/sha256.txt
gunzip -k attack/certs/emc_k5_n19.drat.gz verify/certs/v_k5_n22_e2.drat.gz
drat-trim/drat-trim attack/regen/emc_k5_n19.cnf attack/certs/emc_k5_n19.drat -t 20000        # s VERIFIED (~8 s)
drat-trim/drat-trim verify/regen/v_k5_n22_e2.cnf verify/certs/v_k5_n22_e2.drat -t 20000      # s VERIFIED (~15 s)
```

`make_cnf.py k n out` writes exactly the CNF that `cert.py` writes. `run_sat.py ... --noproof` writes the CNF and solves it without logging a proof.

**3. Regenerate everything from scratch**, including the cases not shipped. Each command writes the CNF and the proof, runs drat-trim, and prints sizes and sha256 values.

```sh
cd attack
python cert.py 4 13 14 15 16 17            # seconds
python cert.py 5 16 17 18 19 20 21 22      # ~5 min, ~1 GB
python verify_weights.py; python validate_encoding.py; python direct_check.py 5 15 16
cd ../verify
python -X utf8 run_sat.py 5 16 17 18 19 20 21 22 --enc 2 --tag e2   # ~15 min, ~2.5 GB
python -X utf8 run_sat.py 5 15 23 24 --enc 2 --tag e2               # validation cases
python -X utf8 run_sat.py 5 22                                       # enc. 1 (v_k5_n22.*)
python -X utf8 run_sat.py 5 23 --tag p                               # enc. 1 at n=23 (~12 min)
python -X utf8 run_sat.py 4 12 13 14 15 16 17 --enc 2 --tag e2
python -X utf8 run_sat.py 4 12 13 14 15 16 17 18 19 20
python -X utf8 run_sat.py 3 9 10 11 12 13 14 15 16 17 18 20 25 30
python check_reduction.py; python test_pbenc.py; python test_pbenc2.py
python ilp.py reduced 5 16                                           # HiGHS cross-check (~7 min)
CLAIMANT_DIR=../attack/regen python -X utf8 audit_claimant.py 5 22  # audits A's regenerated files
```

**Determinism.** The generators are deterministic. They write CRLF line endings on every platform (`newline="\r\n"`), which is how the recorded files were produced.

From inside this folder we re-ran pipeline A for $k=4$, $n=13..17$ and $k=5$, $n=22$, and pipeline B for $k=5$, $n=21$ and $k=4$, $n=13..17$ (enc. 2).
- **Every regenerated CNF reproduced its recorded sha256.**
- With python-sat 1.9.dev25, **every regenerated DRAT proof was also byte-identical**, and drat-trim gave `s VERIFIED` (A $n=22$: solve 6.4 s, check 7.8 s; B $n=21$: solve 2.7 s, check 3.8 s).
- We also regenerated the CNFs for two DRAT-only cases (A $n=19$, B $n=22$). Their sha256 matched, and the shipped proofs checked against them.
- These runs were on one platform only.
- **Other solver versions.** Other versions of CaDiCaL or python-sat will generally produce *different but equally valid* proofs. For those, check procedure 3: the CNF must match its sha256, and drat-trim on (CNF, new proof) must print `s VERIFIED`. The proof's own hash is then irrelevant.

## Files

```
README.md
attack/                     pipeline A (original attack)
  emc_model.py make_cnf.py  generator (trusted)
  cert.py                   solve + proof + drat-trim, appends to regen/summary.txt
  validate_encoding.py direct_check.py verify_weights.py rc2_opt.py   validation
  RESULT.md LITERATURE.md   original write-ups
  results/                  logs of the validation runs and certificate runs
  certs/                    summary.txt (original hash table), sha256.txt, manifest.txt,
                            *.drattrim.log for every instance, shipped *.cnf.gz / *.drat.gz
verify/                     pipeline B (independent verification)
  emcv.py model.py pbenc2.py pbenc.py   generator (trusted)
  run_sat.py                SAT@T check + UNSAT@T+1 with proof + drat-trim
  check_reduction.py test_pbenc.py test_pbenc2.py ilp.py audit_claimant.py   validation
  VERIFY.md                 write-up with proofs of the reduction lemmas
  results/                  logs
  certs/                    sha256.txt, manifest.txt, *.drattrim.log, shipped *.gz
```

**What is shipped.**
- **Shipped as CNF + DRAT, gzipped:**
  - pipeline A: $k=4$, $n=13..17$, and $k=5$, $n=22$;
  - pipeline B: $k=5$, $n=21$ (enc. 2) and $n=22$ (enc. 1); $k=4$, $n=12..17$ (enc. 2) and $n=15..20$ (enc. 1); all $k=3$ cases.
- **Shipped as DRAT only:** A, $k=5$, $n=18..21$; B, $k=5$, $n=19, 22, 23, 24$ (enc. 2). Their CNFs are 105–290 MB, and regenerating them reproduces the recorded hashes.
- **Not shipped** (hashes in `sha256.txt`, regeneration commands above):
  - A, $k=5$, $n=16, 17$;
  - B, $k=5$, enc. 2, $n=15, 16, 17, 18, 20$, whose proofs are 90–355 MB;
  - B, enc. 1, $k=5$, $n=23$ and $k=4$, $n=12..14$.

  All of these were checked `s VERIFIED` (logs included). They are left out only to keep the repository under about 90 MB.

`certs/manifest.txt` lists every file with its size and whether it is shipped.

## Scope

- **Settled:** $k=5$, $s=2$ for every $n$.
- **Certified, novelty unclear:** $k=4$, $s=2$, $n=13..17$ (see the caveat above).
- **Small refutations.** For $n\ge19$ the refutations are tiny; at $n=22$, pipeline A needs only 38 lemmas and 5863 input clauses. This suggests that a short human proof may exist for larger $n$, but we have none.
- **Not tried: $k=6$, $s=2$, $n=19..27$.** The reduced model there has 18564 variables and 2,858,856 partition clauses. An exploratory MaxSAT run at $n=19$ had not finished after about 10 CPU-minutes, and no claim is made.

---

curated by myself and claude opus 5.5
