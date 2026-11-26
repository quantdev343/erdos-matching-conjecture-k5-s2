# Independent verification: EMC for k=5, s=2 (no 3 pairwise disjoint 5-sets), n = 16..22

> Original write-up of this pipeline, kept as written except that local file paths were made relative. Not every certificate mentioned here is shipped in this repository; see `certs/manifest.txt` and the top-level `README.md`.

**Verdict: CONFIRMED with certificate for every n = 16..22, using my own code.**

For each n, the following hold, so m(n,5,2) = C(n,5) − C(n−2,5).
- An encoding I wrote from scratch is UNSAT at value+1.
- drat-trim checks a DRAT proof of that (`s VERIFIED`).
- A HiGHS ILP solve of the same reduced problem, written separately, returns exactly the conjectured optimum.

The by-product k=4, s=2, n=13..17 is also **CONFIRMED with certificate** (two own encodings plus the ILP). I found no flaw in the reduction.

All code is in this directory. I wrote it before reading the claimant's code (only RESULT.md was read beforehand, for the claim).

## 1. Mathematics

Notation: sets are sorted tuples; B ≤ A means b_i ≤ a_i for all i. "s=2" means ν(F) ≤ 2. The conjectured value is
m(n,k,2) = max(C(3k−1,k), C(n,k) − C(n−2,k)).
For k=5 and n ≥ 16 this is C(n,5) − C(n−2,5).

**(a) Shifting.**
- Frankl's S_ij (i<j) replaces A by (A∖{j})∪{i} when j∈A, i∉A and the result is not already in F.
- It is a bijection F → S_ij(F), so |S_ij(F)| = |F|.
- Frankl 1987 (*The shifting technique in extremal set theory*) shows ν(S_ij(F)) ≤ ν(F). The standard proof: take a maximum matching in S_ij(F). At most one member contains i and lies outside F; if one does, swap i and j in the matching.
- Σ_{A∈F} Σ_{a∈A} a strictly decreases under each non-trivial shift, so repeated shifting terminates. The fixed point satisfies S_ij(F) = F for all i<j.
- For a fixed point F: A∈F, j∈A, i∉A, i<j ⇒ (A∖{j})∪{i} ∈ F. Iterating gives A∈F, B≤A ⇒ B∈F, i.e. F is a down-set in the componentwise order.
- Lemma (single elementary shifts generate ≤). Let B ≤ A with B ≠ A, and let i be the smallest index with b_i < a_i. Then a_{i−1} = b_{i−1} < b_i ≤ a_i − 1, so a_i − 1 ∉ A. Hence A' = A − a_i + (a_i − 1) satisfies B ≤ A' < A. Induct on Σ a_i.
- So the down-set property needs only the 1-step implications x_A → x_{A−e_i}.
- *Brute-force checked:*
  - The order equals the closure of elementary shifts on C([9],3) and C([15],5).
  - The shifting lemma was checked on 130 random families (k=2, n=7; k=3, n=9). Size is preserved, ν does not increase, and the fixed point is a down-set.

**(b) Disjoint triples go into [3k].**
- Let A1, A2, A3 ∈ F be pairwise disjoint, with U their union (|U| = 3k), and φ: U → [3k] the order-preserving bijection.
- The r-th smallest element u of U is ≥ r, so φ(u) ≤ u.
- φ is monotone, so φ(A_i) sorted equals φ applied coordinatewise, and φ(A_i) ≤ A_i. Hence φ(A_i) ∈ F.
- The φ(A_i) partition [3k]. The converse is trivial.
- *Checked* on 560 random shifted families (k=2, n=9; k=3, n=10, 11): "3 pairwise disjoint" ⇔ "3 members partitioning [3k]" in every case.

**(c) Trace map and weights.** Let B*(A) = (min(a_i, 2k+i))_i.
- It is strictly increasing. If a_{i+1} ≤ 2k+i+1 then a_i ≤ 2k+i, so both coordinates are unchanged. Otherwise coordinate i+1 is 2k+i+1 > coordinate i.
- B*(A) ⊆ [3k] and B*(A) ≤ A, so B*(A) ∈ F by shiftedness.
- *Fibre:* call coordinate i of B **saturated** if b_i = 2k+i. If b_i = 2k+i then 2k+i < b_{i+1} ≤ 2k+i+1, so the saturated coordinates form a suffix; let t be their number.
- A is in the fibre iff a_i = b_i on the k−t unsaturated coordinates, and the last t coordinates are any t-subset of {3k−t+1, …, n}. (These exceed b_{k−t} ≤ 3k−t−1 automatically.)
- Hence **w_n(B) = C(n − 3k + t, t)**. For k=5: C(n−15+t, t), with t ∈ {0..5}.
- With j = k − t this is C(n−2k−j, k−j), which is the claimant's formula.
- *Brute-force checked:* all A ∈ C([n],k) for k=2 (n ≤ 14), k=3 (n ≤ 18), k=4 (n ≤ 20), k=5 (n ≤ 22). This checks fibre counts, B* ⊆ [3k], B* ≤ A and strict increase. On random shifted families B*(A) ∈ F always.

**(d) Bound.**
- |F| = Σ_{B∈G} #{A∈F : B*(A)=B} ≤ Σ_{B∈G} w_n(B), where G = F ∩ C([3k],k).
- G is a down-set in C([3k],k), and by (b) it contains no partition triple of [3k].
- So it suffices to show that the reduced maximum is ≤ m(n,k,2). This is only an upper-bound relaxation; equality comes from exhibiting families.
- The star, all 5-sets meeting {1,2}, has trace {B : b_1 ≤ 2}. I checked that it is shifted and has no partition triple, with weight sum exactly C(n,5) − C(n−2,5).
- The clique C([14],5) has weight 2002.
- So the reduced optimum equals the conjectured value exactly whenever bound+1 is infeasible.

## 2. My encodings (code in this directory)

- `emcv.py`: universe, elementary shifts, the 126126 partition triples of [15], weight formula.
- `check_reduction.py` → `check_reduction_log.txt`: all brute-force checks of §1.
- `model.py`: base CNF and `check_family`.
  - Base CNF: x_B for the 3003 B; 10010 shift clauses ¬x_B ∨ x_{B'}; 126126 clauses ¬x∨¬x∨¬x.
  - `check_family` independently re-checks any decoded model (down-set, no partition triple, weight).
- **Encoding 1** (`pbenc.py`): Σ w x ≥ K via a column-compression (Wallace) adder network with full Tseitin equivalences, followed by a ripple comparator.
  - Tested exhaustively by `test_pbenc.py` (12954 cases): bit-exact sums, and SAT ⇔ Σ ≥ K.
  - Sound and complete, but it propagates poorly. It certified k=3 (n=9..18, 20, 25, 30), k=4 (n=12..20), and k=5 at n=22 and n=23. It did not finish n=19..21 within ~30 min, and I stopped it.
- **Encoding 2** (`pbenc2.py`): inputs grouped by weight.
  - Each group goes through a Batcher odd–even merge sorting network with only the downward comparator clauses: hi→a∨b, lo→a, lo→b.
  - Groups are then merged by value-set nodes, heaviest group first, capped at K, with downward clauses only.
  - Every clause is true under the intended semantics "node ≥ v". So any real x with Σ ≥ K extends to a model, which means UNSAT ⇒ bound holds.
  - Each true auxiliary implies its intended meaning, so the encoding is also complete.
  - Tested exhaustively by `test_pbenc2.py` (sorter on all 0/1 inputs up to 9 bits; 34334 PB cases).
  - (The value-merge node is the standard generalized-totalizer clause pattern, the same idea the claimant uses. The leaves, the order and all code are mine.)
- `run_sat.py`: for each (k,n) it does three things.
  1. Checks the star or clique family attains the value exactly.
  2. Solves at K = value: SAT, then decodes the model and re-checks it.
  3. Solves at K = value+1: UNSAT, with CaDiCaL 1.9.5 (pysat) proof logging, then `drat-trim` (`$DRAT_TRIM`).
- `ilp.py`: HiGHS MILP (scipy `milp`), written separately from the SAT code.
  - Reduced model: maximise Σ w x subject to x_B ≤ x_B' and x1+x2+x3 ≤ 2.
  - **Direct model:** no trace reduction at all. Shifted F ⊆ C([n],k), a constraint for every disjoint triple in [n].

## 3. Results

### Validation on known cases (all exact = conjectured value)

| case | method | result |
|---|---|---|
| k=3 (Frankl, all n), n=9..18, 20, 25, 30 | enc1 SAT@value + DRAT UNSAT@value+1 | all VERIFIED |
| k=3, n=9,10,11,12,15,20 | enc2, same | all VERIFIED |
| k=3, n=9..12 | ILP direct model (no reduction) | 56, 64, 81, 100 = EMC |
| k=4, n=12 (Kleitman), 18..20 (Frankl 2013) | enc1 DRAT; ILP | 330, 1240, 1496, 1785 |
| k=4, n=12, 13 | ILP direct model | 330, 385 = EMC (direct agrees with reduced) |
| k=5, n=15 (Kleitman) | enc2 DRAT; ILP | opt 2002 = C(14,5); the SAT model at 2002 is the clique |
| k=5, n=23, 24 (Frankl 2013) | enc2 DRAT (n=23 also enc1); ILP | 13300, 16170 |

For k=5 and n ≥ 16, the SAT model found at K = value always has |G| = 1716 (the star trace).

### Main claim, k=5

All drat-trim results are `s VERIFIED`. "ILP opt" is the HiGHS optimal value with gap 0.

| n | value | enc2 vars / clauses | solve s | check s | DRAT size | ILP opt (time) |
|---|---|---|---|---|---|---|
| 16 | 2366 | 163468 / 3.84M | 106 | 121 | 235 MB | 2366 (412 s) |
| 17 | 3185 | 166188 / 6.08M | 51 | 70 | 214 MB | 3185 (176 s) |
| 18 | 4200 | 167912 / 7.64M | 25 | 51 | 220 MB | 4200 (132 s) |
| 19 | 5440 | 167421 / 4.94M | 13 | 12 | 0.96 MB | 5440 (80 s) |
| 20 | 6936 | 172626 / 12.7M | 35 | 85 | 355 MB | 6936 (72 s) |
| 21 | 8721 | 168288 / 2.93M | 8 | 8 | 0.28 MB | 8721 (69 s) |
| 22 | 10830 | 176056 / 11.1M | 17 | 23 | 0.77 MB | 10830 (60 s) |

- n=22 was also certified with enc1, the adder network: 9839 vars, 183898 clauses, 104 MB DRAT, VERIFIED in 120 s.
- The SHA-256 prefixes of each CNF/DRAT are in `log_k5_e2_<n>.txt`. The files are in `certs/v_k5_n<n>_e2.{cnf,drat,drattrim.log}`.

### k=4, n=13..17 (by-product)

| n | value | enc1 DRAT | enc2 DRAT | ILP |
|---|---|---|---|---|
| 13 | 385 | VERIFIED | VERIFIED | 385 |
| 14 | 506 | VERIFIED | VERIFIED | 506 |
| 15 | 650 | VERIFIED | VERIFIED | 650 |
| 16 | 819 | VERIFIED | VERIFIED | 819 |
| 17 | 1015 | VERIFIED | VERIFIED | 1015 |

Logs: `log_k3.txt`, `log_k4.txt`, `log_k3_e2.txt`, `log_k5_e2_*.txt`, `log_k5_p23.txt`, `log_ilp_small.txt`, `log_ilp_k5.txt`, `log_ilp_k5b.txt`.

### Verdicts per n (k=5)

| n | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|
| verdict | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate |

In every case the certificate is my own encoding plus drat-trim, and HiGHS agrees on the exact optimum. n=22 additionally has a second, independent encoding.

The trust base is:
- the short reduction proved above (and brute-force checked);
- my generator code: `emcv.py`, `model.py`, `pbenc2.py` (~250 lines);
- drat-trim.

The SAT solver is not trusted. The ILP result is solver agreement only (no certificate).

## 4. Comparison with the claimant (done after my results)

- **Numbers.** All values agree: k=5, n=16..22, and k=4, n=13..17. The weight formula, the 10010 shift clauses and the 126126 partition clauses agree too. `audit_claimant.py` (`log_audit_k*.txt`) checks three things:
  - **Clauses.** The set of their clauses over the x-variables is identical to mine: 136136 for k=5, 7095 for k=4.
  - **PB part.** On random down-sets with the partition clauses removed, their CNF is SAT iff the weight is ≥ T+1. That is 10–20 probes per n, including weights T+1 and T+2.
  - **Proofs.** I re-ran drat-trim on their .cnf/.drat for k=5, n=16..22 and k=4, n=13..17: all `s VERIFIED`.
- **Code.** I read their `emc_model.py` and `make_cnf.py`. Their GTE merge clauses are ¬N[succ(a+b)] ∨ L[succ(a)] ∨ R[succ(b)] plus order clauses, with leaves capped at T+1. They are valid under the "≥ v" semantics, so their encoding is sound as stated.
- **Discrepancies.** None of substance.
  - Their n=16..18 DRAT files are large (44–140 MB), not tiny. RESULT.md says this correctly; only n ≥ 19 is small.
  - My encoding 1 (adder) was much slower than their totalizer. That is an encoding-strength issue, not a correctness one.

## 5. Literature note (my own search)

I found no paper that settles k=5, s=2 for 16 ≤ n ≤ 22.
- **Frankl 2013 (JCTA):** n ≥ (2s+1)k − s = 23.
- **Frankl 2017 (Israel J. Math. 222), as quoted in Kolupaev–Kupavskii arXiv:2206.01526:** requires s > k ≥ 2 and (s+1)k ≤ n < (s+1)(k + k^{−2k−1}/2). It does not apply to s=2, k=5.
- **Frankl–Kupavskii, n ≥ (5/3)sk − (2/3)s:** for s=2, k=5 this would give n ≥ 16, but it needs s sufficiently large, so it does not apply.
- **Kolupaev–Kupavskii:** needs s > 101k³.
- **Kleitman:** n = 15 only.
- **Mishra, arXiv:2602.01471, "Erdős Matching (Conjecture) Theorem" (2026):** claims a full proof for all k, s, n. It is **withdrawn**; v6's comment says there is a major error the author cannot fix. It is not a valid proof.
- **Martin–Patkós, arXiv:2404.12971:** concerns n ∈ {sk, sk+1} with k → ∞, so it does not apply.
- **Frankl–Kupavskii, arXiv:2605.06389:** concerns the non-uniform Erdős–Kleitman problem, so it does not apply.

So the claimed new range appears genuinely open in the literature as far as a quick search shows. This was not an exhaustive survey: in particular I did not check 2026 k=4 papers (FLMW, Hou–Hu–Liu) for whether they cover k=4, n=13..17.

## 6. Files

- `certs/`: about 3.1 GB in total. The large DRATs are the enc2 files for n=16, 17, 18, 20 (214–355 MB each), enc1 n=22 (104 MB) and enc1 n=23 (236 MB). They can be deleted and regenerated with `python -X utf8 run_sat.py 5 16 --enc 2 --tag e2`, a few minutes each.
- Incomplete enc1 runs for n=15..21 and n=24 were stopped and their files removed.
