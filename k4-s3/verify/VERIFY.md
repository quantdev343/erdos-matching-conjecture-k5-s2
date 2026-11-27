# Independent verification: EMC for k=4, s=3 (no 4 pairwise disjoint 4-sets), n = 17..24

**Verdict: CONFIRMED with certificate for every n = 17..24**, using my own code.
m(n,4,3) = C(n,4) − C(n−3,4) = 1379, 1695, 2056, 2465, 2925, 3439, 4010, 4641.

For each n, three things hold:
- my own CNF is UNSAT at value+1. It consists of shift clauses, all 2,627,625 partition clauses, and my sorting-network PB encoding;
- drat-trim (github.com/marijnheule/drat-trim) returns `s VERIFIED` on the DRAT proof;
- a separately written HiGHS MILP with lazy row generation returns exactly the conjectured optimum.

At n = 17, the closest case, I also checked two models that skip the projection step:
- a SAT model over all of C([17],4) (2380 vars), using only Lemma 1, with its own DRAT certificate;
- a fully direct MILP using only shifting, with all 44,669,625 four-matchings of [17].

Both give 1379. Kleitman covers n=16; I re-derived its optimum C(15,4) = 1365. Frankl 2013 covers n ≥ 25. Together with these, k=4, s=3 is closed.

Before producing all my results I read only the claim and the lemma statements from `../attack/RESULT.md`. I read none of the first pipeline's code before that. My code reuses my own trusted `../../verify/pbenc2.py` and the `CNF` class from `../../verify/pbenc.py` (copied as `cnfbase.py`).

## 1. Mathematics (general k, s; m = k(s+1))

Sets are sorted tuples, and B ≤ A means componentwise ≤.

**(a) Shifting.**
- S_ij preserves |F| and does not increase ν. This is standard (Frankl 1987). The proof: take a matching in S_ij(F); at most one member is new and contains i; swap i and j in it.
- Σ Σ a decreases with each non-trivial shift, so shifting terminates, and the fixed point is shifted.
- Shifted ⇔ down-set in ≤. Given B ≤ A with B ≠ A, take the first index i with b_i < a_i. Then a_i − 1 ∉ A, so A − a_i + (a_i − 1) is an elementary shift that stays ≥ B; induct. So the CNF needs only the elementary-shift implications x_B → x_{B'}.
- Checked:
  - order = closure of elementary shifts on C([9],3), C([10],4), C([8],2);
  - shifting lemma with s=3 on 115 random families (k=2, n=9, 10; k=3, n=12): size preserved, no 4-matching created, fixed point is a down-set.

**(b) Partition lemma (any s).**
- Let A_1..A_{s+1} be pairwise disjoint with union U = {u_1 < … < u_m}, and φ(u_t) = t.
- Then u_t ≥ t gives φ(u) ≤ u. Since φ is increasing, φ(A_i) ≤ A_i, so φ(A_i) ∈ F by shiftedness.
- The φ(A_i) partition [m]. The converse is trivial.
- s enters only as the number of blocks.
- Checked on 860 random shifted families with s=3 (k=2, n=9, 11; k=3, n=12, 13, 14): "4 pairwise disjoint" ⇔ "4 members partitioning [m]" in every case, with both outcomes well represented.

**(c) Projection.** Let B*(A) = (min(a_i, m−k+i))_i.
- It is strictly increasing. If a_{i+1} ≤ m−k+i+1 then a_i ≤ m−k+i. Otherwise the (i+1)-th coordinate is m−k+i+1, which exceeds the i-th.
- B* ⊆ [m] and B* ≤ A, so B*(A) ∈ F for shifted F.
- Call coordinate i saturated if b_i = m−k+i. Saturation propagates upward: b_i = m−k+i forces b_{i+1} = m−k+i+1. So the saturated coordinates form a suffix of length t.
- A lies in the fibre iff (i) a_i = b_i on the first k−t coordinates, and (ii) the last t coordinates form any t-subset of {m−t+1..n}. These automatically exceed b_{k−t} ≤ m−t−1.
- **Fibre size: w_n(B) = C(n − m + t, t).**
- Checked by enumerating every A for (k,s) = (2,3) n ≤ 16, (3,3) n ≤ 19, (4,3) n ≤ 26, (4,2) n ≤ 20, (3,2) n ≤ 16, (5,3) n ≤ 23, (2,4) n ≤ 14. Every fibre count matches, and Σ w = C(n,k).
- Also checked: B*(A) is the maximum element of C([m],k) below A; and B*(F) ⊆ F on random shifted families.

**(d) Bound.**
- |F| = Σ_{B∈G} |F ∩ fibre(B)| ≤ Σ_{B∈G} w_n(B), where G = F ∩ C([m],k).
- G is a shifted down-set in C([m],k), and by (b) it has no s+1 members partitioning [m].
- This is a relaxation, so UNSAT at value+1 ⇒ m(n,k,s) ≤ value.

**(e) Lower bound.**
- The star {A : A ∩ [s] ≠ ∅} has trace {B : b_1 ≤ s}, which has 1105 members for k=4, s=3.
- That trace is shifted and has no partition: 4 blocks cannot each contain one of 3 points.
- Its weight is C(n,4) − C(n−3,4), equal to the actual star size for n = 16..26. The clique trace C([15],4) has weight 1365.
- Log: `check_reduction2_log.txt` (from `check_reduction2.py`).

Partition count: my generator (each block takes the smallest uncovered point) gives **2,627,625 = 16!/(4!^4·4!)**. Its output is distinct and matches the formula for (2,3), (3,3), (2,2), (3,2) as well (`count_parts.py`).

## 2. Encoding (my code)

- `emcv2.py`: general (k,s) trace map, weights, universe, elementary shifts, partition generator.
- `model2.py`:
  - x_B for the 1820 B ∈ C([16],4);
  - 5,460 shift clauses (¬x_B ∨ x_{B'});
  - 2,627,625 clauses ¬x∨¬x∨¬x∨¬x;
  - PB constraint Σ w x ≥ K via `pbenc2.assert_geq2`. This is my weight-grouped Batcher sorter plus value-merge nodes, with downward clauses only, so it is sound. It was re-tested exhaustively here: `test_pbenc2.py`, sorter OK and 34,334 PB cases OK.
  - `check_family` re-checks every decoded model independently: down-set, exact-cover search for a partition, and weight.
- `run_sat2.py`: for each n, three steps.
  1. Star and clique weights equal the value.
  2. SAT at K = value, then decode and re-check.
  3. UNSAT at value+1, with a CaDiCaL 1.9.5 (pysat) DRAT proof checked by drat-trim.
- `ilp2.py`: HiGHS MILP with lazy partition rows (≤ 20000 added per round).
  - The final integer solution is checked against **all** rows, so the optimum is exact. This is solver agreement, not a certificate.
  - `direct` mode: C([17],4), unit weights, with every 4-matching of [17] (17 × 2,627,625 = 44,669,625 rows, all distinct). It uses neither the trace reduction nor Lemma 1.
- `direct17_sat.py`: SAT over C([17],4) with shift clauses, partition-of-[16] clauses (Lemma 1 only, no projection) and the sorter for Σ x ≥ 1380.
- `audit_first_pipeline.py`: audit of the first pipeline's CNFs (§4).

## 3. Results

### Validation (known cases)

| n | known optimum | my SAT @value (decoded) | UNSAT @value+1 DRAT | ILP reduced |
|---|---|---|---|---|
| 16 (Kleitman) | 1365 = C(15,4) | SAT, decoded = clique (1365 sets) | VERIFIED | 1365 |
| 25 (Frankl 2013) | 5335 | SAT, decoded = star trace (1105) | VERIFIED | 5335 |
| 26 (Frankl 2013) | 6095 | SAT, decoded = star trace | VERIFIED | 6095 |

### Main claim

All drat-trim results are `s VERIFIED`. Times are wall-clock with 10 jobs running in parallel. Full SHA-256 hashes are in `log_n<n>.txt`; the files are `certs/v_k4_s3_n<n>.{cnf,drat,drattrim.log}`.

| n | value | SAT@value decoded | vars / clauses | solve s | check s | DRAT bytes | sha256 cnf (prefix) | sha256 drat (prefix) | ILP reduced |
|---|---|---|---|---|---|---|---|---|---|
| 17 | 1379 | star | 95708 / 3762923 | 27 | 25 | 101,379,287 | abc91d121ea6d96d | a0407a72a4b2eecc | 1379 |
| 18 | 1695 | star | 96978 / 4357489 | 17 | 20 | 103,284,733 | 978d58fb81257fb5 | bc9816be8ebda340 | 1695 |
| 19 | 2056 | star | 97330 / 4695398 | 13 | 9 | 453,855 | 8c8bfc0c131eeda3 | 48f5647206577da6 | 2056 |
| 20 | 2465 | star | 96301 / 3359810 | 9 | 7 | 418,805 | 10bd26875f8777b7 | 9ab89fe6b07dbfb9 | 2465 |
| 21 | 2925 | star | 99154 / 5845045 | 11 | 10 | 327,546 | 88e3de85bb26fb99 | 3a058d29385d9f39 | 2925 |
| 22 | 3439 | star | 97193 / 3368783 | 10 | 8 | 391,102 | 5cf695e2a4cb54bb | 6b8199984279cc5a | 3439 |
| 23 | 4010 | star | 99583 / 5068412 | 11 | 9 | 327,308 | c96639dab750ce3b | 4646a06b0f2d1dc1 | 4010 |
| 24 | 4641 | star | 99458 / 4576687 | 10 | 8 | 371,097 | fea3209f19681282 | 68a04bf3d7eb87a7 | 4641 |

Other cases:
- n=16 DRAT: 456,625 bytes, sha256 cnf 251173603364d796…, drat 2553dcd8b3bb4733….
- n=25 and n=26 are in `log_n25.txt` and `log_n26.txt`.

No proof exceeded 300 MB, so nothing was deleted. `certs/` is about 1.5 GB.

### Unreduced checks at n = 17 (`log_direct17_sat.txt`, `log_ilp_direct17.txt`)

- **SAT model over C([17],4)** (Lemma 1, no projection):
  - SAT at 1379, and the decoded family is exactly the star of [3].
  - UNSAT at 1380: 159,587 vars, 2,870,716 clauses, solved in 38 s, drat-trim `s VERIFIED` in 55 s.
  - DRAT size 189,737,458 bytes.
  - sha256 cnf 4229832800911e64b7ce2e64d0b9a3f09ac0a7d90a9513cba486d939d8328222, drat 0a2cd0ae70d59bc9dd33131b3922f61b60cc47656c9f9045274b1c3a14d6f4f9.
- **Fully direct MILP** (only shifting is assumed):
  - optimum 1379, and all 44,669,625 four-matching rows are satisfied by the final solution;
  - took 107 s;
  - solver agreement only.

### Verdicts

| n | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---|---|---|---|---|---|---|---|
| verdict | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate | CONFIRMED with certificate |

The trust base is:
- the reduction in §1 (short, standard, and brute-force checked);
- my generator code: `emcv2.py`, `model2.py`, `pbenc2.py`, `cnfbase.py`;
- drat-trim.

## 4. Comparison with the first pipeline (done after §3)

- **Numbers.** Their values, the 1365 clique at n=16, and the Frankl threshold 25 all agree with mine.
- **drat-trim on their certificates** (`first_pipeline_drattrim_n*.log`): all `s VERIFIED`.

  | n | check time | their cnf sha256 (prefix) |
  |---|---|---|
  | 17 | 27 s | 87db395b… |
  | 20 | 8 s | 5fe8b66e… |
  | 22 | 7 s | 499d0700… |
  | 24 | 7 s | bb8db737… |

- **Audit of their CNFs** (`log_audit_n{17,20,22,24}.txt`):
  - The clauses purely on the 1820 x-variables are identical to my 5460 + 2,627,625 clauses, under the same lexicographic numbering.
  - The header target equals my value+1.
  - PB probes: I removed the partition clauses and fixed x to random down-sets. The CNF is SAT iff my weight is ≥ T+1, in 12 random probes per n, including weights T+1 and T+2.
  - Boundary probe: star (w = T) is UNSAT, and star + {4,5,6,7} (w = T+1) is SAT.
- **Reproducibility.** I re-ran their `make_cnf.py 4 3 n` for n = 20 and 24. Both regenerated CNFs have SHA-256 identical to their certificate CNFs (5fe8b66e…a73a66, bb8db737…eac9). I deleted the regenerated files afterwards.
- **Encodings differ.** Theirs is a GTE tree grouped by tail class; mine is a weight-grouped Batcher sorter. Proof sizes are similar: about 100 MB at n=17 and 18, under 0.5 MB for n ≥ 19.
- No discrepancies found.

## 5. Literature check

- **Frankl 2013 (JCTA):** n ≥ (2s+1)k − s = 25 for k=4, s=3. It does not cover 17..24.
- **Kleitman:** n = (s+1)k = 16.
- **Frankl 2017 (Israel J. Math. 222):** requires s > k (here s=3 < k=4), and its range (s+1)k ≤ n < (s+1)(k + k^{−2k−1}/2) is only n = 16 here. It does not apply.
- **arXiv:2602.19230** (Frankl, Lu, Ma, Wu, "Towards the EMC for 4-uniform hypergraphs: stability and applications"):
  - Theorem 1.2 requires n ≥ 5s **and n ≥ n_0**, an absolute constant (the paper remarks n_0 = 10^(10^7) suffices).
  - The new part covers n/8 ≤ s ≤ n/5.
  - It does not cover n ≤ 24.
- **arXiv:2605.26060** (Hou, Hu, Liu, "The EMC for 4-uniform hypergraphs"): requires s ≥ 6004 and n ≥ 4s+4. It does not apply.
- **Frankl–Kupavskii (n ≥ 5sk/3 − 2s/3) and Kolupaev–Kupavskii** need s large. They do not apply.

So, as far as this quick check goes, k=4, s=3, 17 ≤ n ≤ 24 was open, and the computation closes k=4, s=3 for all n. This is not an exhaustive survey.

## 6. Reproduce (from this directory; python without -I, with -X utf8)

    python -X utf8 count_parts.py ; python -X utf8 test_pbenc2.py ; python -X utf8 check_reduction2.py
    python -X utf8 run_sat2.py 4 3 <n>          # n = 16..26, ~1 min each
    python -X utf8 ilp2.py reduced <n> ; python -X utf8 ilp2.py direct 17
    python -X utf8 direct17_sat.py ; python -X utf8 audit_first_pipeline.py <n>
