# EMC for k = 5, s = 2 (no 3 pairwise disjoint 5-sets), 16 ≤ n ≤ 22: settled by computer

> Original write-up of this pipeline, kept as written except that local file paths were made relative. Not every certificate mentioned here is shipped in this repository; see `certs/manifest.txt` and the top-level `README.md`.

**Verdict.** The conjecture holds for every n in 16..22. For these n,

  m(n,5,2) = C(n,5) − C(n−2,5).

| n | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|
| m(n,5,2) | 2366 | 3185 | 4200 | 5440 | 6936 | 8721 | 10830 |

- The value is attained by the family of 5-sets meeting {1,2}.
- An upper bound is certified for each n by a DRAT proof that drat-trim checks (`s VERIFIED`).

Together with Kleitman (n = 15) and Frankl 2013 (n ≥ 23), this completes k = 5, s = 2 for all n.

**By-product (same method).** k = 4, s = 2 is certified for n = 13..17, so m(n,4,2) = C(n,4) − C(n−2,4) there.
- In the literature, n ≥ 18 is Frankl 2013 and n = 12 is Kleitman.
- The k = 4 papers of 2026 (FLMW, Hou–Hu–Liu) need n ≥ n₀ or large s, so they do not obviously cover n = 13..17.
- So k = 4, s = 2 is now complete as well. Caveat: I did not read FLMW in full to confirm whether n₀ ≤ 13.

The status of the literature is in LITERATURE.md.

## Reduction (the mathematics the certificate relies on)

Let F ⊆ C([n],5) have no 3 pairwise disjoint members. Write m = 15.

0. **WLOG F is shifted.** Standard: the shifts S_ij keep |F| and do not increase the matching number. A shifted family is exactly a down-set in the componentwise order on sorted k-tuples, where B ≤ A means b_i ≤ a_i for all i.
1. **Disjoint triples can be pushed into [15].** Suppose shifted F contains pairwise disjoint A₁, A₂, A₃.
   - Let U be their union and φ: U → [15] the order-preserving bijection. Then φ(u) ≤ u.
   - Hence φ(A_i) ≤ A_i componentwise, so φ(A_i) ∈ F.
   - The φ(A_i) partition [15].
   - So F has no 3 disjoint members iff G := F ∩ C([15],5) contains no 3-partition of [15].
2. **The trace G bounds |F|.** For A ∈ C([n],5) put B*(A) = (min(a_i, 10+i))_i.
   - B*(A) is a 5-subset of [15] and B*(A) ≤ A, so A ∈ F ⇒ B*(A) ∈ G.
   - Hence |F| ≤ Σ_{B∈G} w_n(B), where w_n(B) = #{A : B*(A) = B}.
   - Explicitly, let j be the largest index with b_j < 10+j. Then w_n(B) = C(n−10−j, 5−j).
3. **The model.** It suffices to show that every down-set G of C([15],5) with no 3-partition of [15] has Σ w_n ≤ T := C(n,5) − C(n−2,5).
   - Variables: x_B for the 3003 sets B.
   - Down-set clauses: x_A → x_{A−e_i} for the covering steps (10010 clauses).
   - Partition clauses: ¬x_A ∨ ¬x_B ∨ ¬x_C for all 126126 partitions of [15].
   - Cardinality: Σ w_n(B)·x_B ≥ T+1. This is encoded by a generalized totalizer. Each class of equal weight gets a unary totalizer, and the classes are then merged in a chain with the cap T+1.
   - Every encoding clause is a true statement about the intended meaning "node sum ≥ v". So any genuine G extends to a satisfying assignment, and **UNSAT ⇒ the bound holds**.
   - This soundness direction is the only one the proof needs.

The model is not restricted to a particular n except through the weights w_n. A single 3003-variable model covers all n.

## Verification performed

- **`verify_weights.py`:** brute force over all A ∈ C([n],k) confirms the formula for w_n(B), and that B*(A) ⊆ [3k] with B*(A) ≤ A. Checked for k = 3,4,5,6 and n up to 19, 21, 24 and 28 respectively.
- **`direct_check.py`:** an independent model with no trace reduction. It has a variable per k-subset of [n], shift implications, and a clause for every disjoint triple in [n]. Its RC2 optimum equals the conjectured value for:
  - k=3, n=9..14
  - k=4, n=12..15
  - k=5, n=15 and n=16 (2,018,016 triple clauses, optimum 2366)

  This agrees with the reduced model.
- **`rc2_opt.py`:** the reduced model's weighted MaxSAT optimum equals the conjectured value for:
  - k=3, n=9..14 and 20
  - k=4, n=12..19
  - k=5, n=15..24

  For k=5, n≥16 the optimal trace always has size 1716, which is the star of {1,2} inside [15]. This includes the proved cases n = 15, 23, 24 and the fully proved k = 3.
- **`validate_encoding.py`:**
  - (a) Random assignments with the intended node semantics satisfy every encoding clause.
  - (b) Thresholds: the CNF is UNSAT at T = opt and SAT at T = opt−1 for k=3 (n=9..15), k=4 (n=12..19) and k=5 (n=15,16). Each SAT model is decoded and re-checked by brute force: it is a down-set, has no complementary disjoint triple, and has weight ≥ T.
  - This test caught a completeness bug in an early encoding: the order clauses were missing. That bug could only make the CNF weaker, never unsound. It is fixed, and all certificates below were generated after the fix.
- **`cert.py`:** writes `certs/emc_k{k}_n{n}.cnf` (in this repository: `regen/`), solves it with CaDiCaL 1.9.5 (via pysat) with proof logging, writes `.drat`, and checks it with `drat-trim` (`$DRAT_TRIM`). The drat-trim log is in `.drattrim.log`.

## Certificates (certs/; all `s VERIFIED` by drat-trim)

| k | n | T (=bound) | vars | clauses | solve s | check s | DRAT bytes | core clauses |
|---|---|---|---|---|---|---|---|---|
| 5 | 16 | 2366 | 45843 | 4247441 | 37.9 | 55.9 | 139,764,891 | – |
| 5 | 17 | 3185 | 49938 | 4536211 | 25.5 | 33.0 | 80,013,573 | – |
| 5 | 18 | 4200 | 55013 | 4821471 | 11.4 | 14.3 | 43,749,400 | – |
| 5 | 19 | 5440 | 61213 | 5093792 | 6.2 | 7.8 | 423,403 | – |
| 5 | 20 | 6936 | 68048 | 5344807 | 8.6 | 9.7 | 471,773 | – |
| 5 | 21 | 8721 | 75903 | 5609071 | 8.1 | 8.6 | 493,192 | – |
| 5 | 22 | 10830 | 85054 | 5890582 | 6.7 | 8.2 | 629,255 | 5863 |
| 4 | 13..17 | 385, 506, 650, 819, 1015 | ~6–8.5k | ~126–153k | 0.1 | 0.3 | ≤ 46 KB | – |

- SHA-256 hashes of every CNF and DRAT file are in `certs/summary.txt`.
- The **first** line of `summary.txt` is a stale k=5, n=16 run from the pre-fix (weaker) encoding. It was also VERIFIED, but its files were overwritten. Use the later k=5, n=16 line.
- For n ≥ 19 the refutations are tiny. At n = 22 only 38 lemmas and 5863 input clauses are in the core, which suggests a short human proof may exist for larger n.

## Trust base

- The standard shifting lemma, and the short arguments 1–2 above.
- The correctness of the generator code in `emc_model.py` and `make_cnf.py`, about 150 lines. It is cross-validated as described.
- drat-trim.

The SAT solver is not trusted: its proofs are checked.

## Reproduce

```
cd attack
python verify_weights.py
python direct_check.py 5 15 16
python validate_encoding.py
python cert.py 5 16 17 18 19 20 21 22      # about 5 min total, ~1 GB of files (written to ./regen)
```

## Not done: k = 6

The next open case would be k = 6, s = 2, n = 19..27. The reduced model there has 18564 variables and 2,858,856 partition clauses.

An exploratory RC2 run at n = 19 had not finished after about 10 CPU-minutes, and I stopped it. This was outside the brief, so no claim is made.
