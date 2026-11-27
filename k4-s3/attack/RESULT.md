# EMC for k = 4, s = 3 (no 4 pairwise disjoint 4-sets), 17 ≤ n ≤ 24: settled by computer

**Verdict.** The Erdős Matching Conjecture holds for k = 4, s = 3 and every n in 17..24:

  m(n,4,3) = C(n,4) − C(n−3,4)   (the star term wins for every n ≥ 17; at n = 16 the clique C(15,4) = 1365 wins).

| n | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C(n,4) − C(n−3,4) | 1105 | 1379 | 1695 | 2056 | 2465 | 2925 | 3439 | 4010 | 4641 | 5335 | 6095 |
| C(15,4) | **1365** | 1365 | 1365 | 1365 | 1365 | 1365 | 1365 | 1365 | 1365 | 1365 | 1365 |
| status | Kleitman | **new** | **new** | **new** | **new** | **new** | **new** | **new** | **new** | Frankl 2013 | Frankl 2013 |

(n = 17 is close: 1379 against 1365.) The upper bound for each n = 17..24 is a DRAT refutation that
drat-trim checks (`s VERIFIED`). The lower bound is the family of 4-sets meeting {1,2,3}. With
Kleitman (n = 16) and Frankl 2013 (n ≥ (2s+1)k − s = 25), **k = 4, s = 3 is complete for all n**,
as far as the literature check below can tell.

No counterexample: every query at bound+1 was UNSAT.

**k = 6, s = 2 (time-permitting part).**

| n | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
|---|---|---|---|---|---|---|---|---|---|
| C(n,6) − C(n−2,6) | 14756 | 20196 | 27132 | 35853 | 46683 | 59983 | 76153 | 95634 | 118910 |
| status | open: not solved | **VERIFIED** | **VERIFIED** | UNSAT; check unfinished | **VERIFIED** | **VERIFIED** | **VERIFIED** | UNSAT; check unfinished | **VERIFIED** |

- The conjecture is certified (DRAT, `s VERIFIED`) for n ∈ {20, 21, 23, 24, 25, 27}.
- For n = 22 and n = 26, CaDiCaL returned UNSAT. Their drat-trim checks were still running at the end of the session (n = 26 since 18:36, proof 2.04 GB; n = 22 since about 20:51, proof 1.74 GB), so they are **not yet certified**. The processes were left running (drat-trim PIDs 46984 and 9784). When they finish, `cert.py` will append the verdict to `cert_k6_b_log.txt` / `cert_k6_d_log.txt` and `certs/summary.txt`.
- n = 19 resisted every attempt (details below).
- With Kleitman (n = 18) and Frankl 2013 (n ≥ 28), k = 6, s = 2 is now open only at n = 19, plus n = 22 and 26 pending their checks.

## Reduction for general (k, s): statements and proofs

Notation. m = k(s+1). k-sets are written as sorted tuples A = (a_1 < ... < a_k). Write B ≤ A
(componentwise order) if b_i ≤ a_i for all i. F ⊆ C([n],k), n ≥ m, has *no (s+1)-matching* if no
s+1 members are pairwise disjoint.

**Lemma 0 (shifting; standard).** For i < j the shift S_ij preserves |F| and does not create an
(s+1)-matching (Erdős–Ko–Rado / Frankl's shifting technique). Iterating, WLOG F is *shifted*:
A ∈ F, i ∉ A, j ∈ A, i < j ⇒ (A − j + i) ∈ F.
*Shifted ⇔ down-set in ≤.* (⇐) A − j + i ≤ A. (⇒) Let B ≤ A. Lower the coordinates one at a
time, i = 1, ..., k, each by unit steps from a_i down to b_i. During the step for coordinate i,
the coordinates before it already equal b_1 < ... < b_{i−1} < b_i ≤ current value − 1, and the
coordinates after it are > a_i. So each unit step x → x − 1 has x − 1 not in the current set,
i.e. it is a shift S_{x−1,x}, and it stays inside F.

**Lemma 1 (partition lemma, any s).** A shifted F has an (s+1)-matching iff it has s+1 members
that partition [m].
*Proof.* (⇐) trivial. (⇒) Let A_1, ..., A_{s+1} ∈ F be pairwise disjoint and U = ∪A_i, so
|U| = m. Write U = {u_1 < ... < u_m}, and let φ(u_t) = t, the order-preserving bijection U → [m].
Since u_t ≥ t, we have φ(u) ≤ u. Because φ is increasing, the sorted coordinates of φ(A_i) are
φ(a_{i,1}) < ... < φ(a_{i,k}), so φ(A_i) ≤ A_i componentwise. Hence φ(A_i) ∈ F by Lemma 0.
φ is a bijection, so the φ(A_i) are pairwise disjoint with union [m]. ∎
(The s = 2 proof used nothing about s; the only s-dependence is the number of blocks.)

**Lemma 2 (projection).** For A ∈ C([n],k) put B*(A) = (min(a_i, m − k + i))_{i=1..k}.
(a) B*(A) is a k-subset of [m]. Indeed min(a_i, m−k+i) < min(a_{i+1}, m−k+i+1) since both
    arguments increase strictly, and b_k ≤ m.
(b) B*(A) ≤ A, and every k-subset C of [m] with C ≤ A satisfies C ≤ B*(A), because c_i ≤ a_i and
    c_i ≤ m − k + i (c_i is the i-th smallest of k elements of [m]).
(c) A' ≤ A ⇒ B*(A') ≤ B*(A) (min is monotone), and B*(B) = B for B ⊆ [m].

**Theorem (exact reduction).** For n ≥ m,
  m(n,k,s) = max { Σ_{B∈G} w_n(B) : G a down-set of (C([m],k), ≤) containing no (s+1) sets that
             partition [m] },
where w_n(B) = #{A ∈ C([n],k) : B*(A) = B}.
*Proof.* (≤) Take F shifted (Lemma 0) with no (s+1)-matching, and G = F ∩ C([m],k). G is a
down-set. By Lemma 1, G contains no partition of [m]. If A ∈ F then B*(A) ≤ A, so B*(A) ∈ F, and
B*(A) ⊆ [m], so B*(A) ∈ G. Hence |F| ≤ #{A : B*(A) ∈ G} = Σ_G w_n.
(≥) Given such a G, let F_max = {A : B*(A) ∈ G}. By (c), F_max is a down-set, i.e. shifted, and
F_max ∩ C([m],k) = G. By Lemma 1 applied to F_max, an (s+1)-matching in F_max would give an
(s+1)-partition of [m] inside F_max ∩ C([m],k) = G, which is impossible. So |F_max| = Σ_G w_n is
attained. ∎

**Weight formula.** Let j be the largest index with b_j < m − k + j (j = 0 if there is none,
i.e. B = {m−k+1, ..., m}). Then
  w_n(B) = C(n − m + k − j, k − j) = C(n − ks − j, k − j).
*Proof.* B*(A) = B means a_i = b_i for every i with b_i < m − k + i, and a_i ≥ m − k + i for
every i with b_i = m − k + i. If b_i = m−k+i then b_{i+1} = m−k+i+1 as well (b_{i+1} > b_i and
b_{i+1} ≤ m−k+i+1). So the "saturated" coordinates are exactly i = j+1..k, and a_1..a_j = b_1..b_j
are fixed. The remaining coordinates need a_{j+1} ≥ m−k+j+1 (which exceeds b_j, since
b_j ≤ m−k+j−1); the conditions for i > j+1 then follow from strictness. So a_{j+1} < ... < a_k is
any (k−j)-subset of {m−k+j+1, ..., n}, which has n − m + k − j elements. ∎
For s = 2 this is the old formula C(n − 2k − j, k − j). Since w_n depends only on the tail class
j, the PB constraint has at most k+1 distinct weights.

**The CNF (decision version).** Variables x_B (B ∈ C([m],k)). Clauses:
 - down-set: x_A → x_{A − e_i} for each covering step;
 - partition: (¬x_{P_1} ∨ ... ∨ ¬x_{P_{s+1}}) for each of the m!/(k!^{s+1}(s+1)!) partitions
   (enumerated recursively, each block containing the smallest unused element, with the count
   asserted);
 - Σ w_n(B) x_B ≥ T + 1, where T is the EMC value. This is encoded either by a GTE
   (make_cnf.py, as before; used for k = 4) or by sorting networks (make_cnf_sn.py; used for
   k = 6, where the GTE root alone would need ~10^8 clauses).
Each auxiliary clause in either encoding is a true statement about the auxiliary variables'
intended meaning, which is "node sum ≥ v" for the GTE and hi = a ∨ b, lo = a ∧ b for the
comparators. So every admissible G extends to a model of all clauses except the root unit, and
the root unit is exactly "weight ≥ T + 1". **UNSAT ⇒ m(n,k,s) ≤ T.** Matching lower bound: the
family of k-sets meeting [s] (or C([m−1],k)) has no (s+1)-matching and size T.
Dropping clauses never affects soundness. Only adding unjustified clauses could, and none are
added.

## Certificates, k = 4, s = 3 (certs/; GTE encoding; all `s VERIFIED` by drat-trim)

Model size: 1820 trace variables, 5460 down-set clauses, and 2,627,625 partition clauses
(= 16!/(4!⁵)), plus the GTE.

CNF = "weighted sum ≥ T+1" with T = C(n,4) − C(n−3,4). Solver: CaDiCaL 1.9.5 (pysat `cd19`) with
proof logging. Checker: `drat-trim cnf drat -t 100000`. Times are wall-clock
on a shared, heavily loaded machine.

| n | T | vars | clauses | solve s | check s | DRAT bytes | core clauses / core lemmas |
|---|---|---|---|---|---|---|---|
| 17 | 1379 | 25613 | 4164342 | 24.1 | 41.2 | 97,174,478 | 20250 / 2851 |
| 18 | 1695 | 26877 | 4216240 | 16.5 | 28.9 | 81,583,474 | 9554 / 773 |
| 19 | 2056 | 28321 | 4262113 | 28.4 | 36.2 | 93,303,274 | 8178 / 812 |
| 20 | 2465 | 29957 | 4306921 | 13.7 | 10.7 | 132,828 | 4726 / 66 |
| 21 | 2925 | 31797 | 4351261 | 13.1 | 10.7 | 181,974 | 5094 / 61 |
| 22 | 3439 | 33853 | 4394272 | 12.1 | 10.9 | 183,863 | 3858 / 43 |
| 23 | 4010 | 36137 | 4434350 | 12.9 | 11.5 | 153,512 | 4253 / 56 |
| 24 | 4641 | 38660 | 4469372 | 12.5 | 10.6 | 172,676 | 3950 / 45 |

SHA-256 (also in `certs/summary.txt`):

| n | CNF sha256 | DRAT sha256 |
|---|---|---|
| 17 | 87db395bd747fc986de4c2c9f98927a3a9ad04996d1125a2bd6b31604a32adc4 | 083cbc0bd996118a9a7731b4b20052db6434de98f800fd0cdc9234c4ba3d6fac |
| 18 | 651aceed2347f56a07ef39b2e1e3a24bfd4ec17b5c30c545502239ed6b19f265 | d8e5c24de19c999f9daf5a12eb88b17d0a540f9ac148c22e08e887ba965cc87e |
| 19 | e78751d1d8bb82b7923be3d39a1f44a64b17e1f99566b5bfd26c65f964e61715 | c89946a8b975250e6372b163c1a6a3d778812532cabec5df782ef0666311f594 |
| 20 | 5fe8b66eacb8a7a676cd68acc25c23a3cc549a4f6874080bace5128593e73a66 | a3a9ab153fecd1c0a6a7c4186d121993ca2a7d93b779ba6c6425897c24ba84b9 |
| 21 | d1d12090e2059ce133fe2a6f46513ecff9a1578e5b86bf345b8baa83ace200bd | 23017469cc224896e448a1eba88fe269530fba78e752e9b4c22c45e3323ae262 |
| 22 | 499d070013e690114bd960659b436672ed428dbe9aa920e993c44d2db8b93630 | b0b9a3c2bd31d4cf4e4fc187f07d07ffd91f7c5bed1f6b32e9a5a511ad0d0668 |
| 23 | c6654349897ffab2dade79f330a2cf3d43534cb5cd0ef44b14245c2afac35aa6 | b98aa402aad9815755ae033416b74543e4ecc165673a7d7488a8d3c19b9a4d74 |
| 24 | bb8db737878f2059ed865fe68c011753709de9d900aedef1447cf6c270dbeac9 | 2d5458243a8d75a161fb8ae126a6bcc775283bbe280ecd8e8347ebcd3f6b2c7e |

- All k = 4 proofs are under 200 MB, so all are kept (CNF + DRAT for n = 17..24, about 1.1 GB in total).
- The CNFs are regenerated byte-for-byte by `python make_cnf.py 4 3 n out.cnf`. Everything is deterministic, so `cert.py` reproduces the same CNF hash.
- **Second, independent certificate for n = 17** (`cube_test_k4.txt`). The sorting-network encoding was run through the cube-and-conquer pipeline: 3 cubes on x1004 and x973, with coverage checked. Each cube's CNF + DRAT was `s VERIFIED`.
  - Base CNF sha256 aa8907fd1bad086358eaac0e45150db43478eb0c9e1699472d74f794c92e593c.
  - The cube DRATs were deleted after the check (they duplicate the main certificate). Their hashes are in the log.
- For n ≥ 20 the refutations are tiny (≤ 66 core lemmas), as for k = 5, s = 2. n = 17..19, near the Kleitman threshold, need a few hundred to a few thousand core lemmas.

## Validation of the generalized encoding

**Lemmas, by brute force** (`verify_lemmas.py`, `verify_lemmas_log.txt`):
- **Weights (W).** For all A ∈ C([n],k), B*(A) is a k-subset of [m] with B*(A) ≤ A, and it is the maximum such set (brute force over all C ⊆ [m] for small n). #{A : B*(A) = B} = C(n − ks − j, k − j). Checked for (k,s) = (2,2),(2,3),(2,4),(3,2),(3,3),(3,4),(4,2),(4,3),(5,2),(6,2), each over about 10 consecutive n starting at m.
- **Exhaustive (E).** Over *all* shifted families F ⊆ C([n],k) for (k,s,n) ∈ {(2,2,6..9), (2,3,8..11), (2,4,10,11), (3,2,9), (3,2,10)}, with up to 252,586 families per case, the following were checked:
  - (1) F has an (s+1)-matching ⇔ its trace contains an (s+1)-partition of [m];
  - (2) A ∈ F ⇒ B*(A) ∈ G;
  - (3) F_max(G) is shifted, has trace G and has size Σ_G w_n, and its matching status equals G's partition status;
  - the maximum |F| over matching-free F equals the EMC value.
- **Random, s ≥ 3 with k ≥ 3** (`verify_lemmas_random.py`). Exhaustive enumeration is infeasible here. Instead, (1)–(3) were checked on random shifted families (down-closures of 1–6 random k-sets) for (3,3,13), (3,3,15), (4,3,17), (4,3,20) and (3,4,16). Both outcomes occur in each case: 182/118, 215/85, 76/74 and 72/28 with/without a 4-matching. Matchings are decided by an independent SAT query on F inside [n].

**Encoding** (`validate_encoding.py`, `validate_log.txt`, `validate_k4s3_log.txt`, `validate_rest_log.txt`):
- **Semantic test.** For random assignments, every GTE node variable was set to its intended meaning. All non-root clauses were satisfied and the root sum was correct. Cases: (2,3,10), (3,3,14), (3,2,11), (4,3,17), (4,3,24).
- **Threshold tests on known values.** The CNF is UNSAT at "≥ T0+1" and SAT at "≥ T0". The SAT model is decoded to G and re-checked:
  - G is a down-set;
  - G contains no partition (independent recursive search, not the generator's list);
  - weight ≥ T0;
  - the lifted family F = {A ⊆ [n] : B*(A) ∈ G} has |F| = weight and **no s+1 pairwise disjoint members**, decided by an independent SAT query in [n] that does not use the reduction.

  Values checked:
  - k = 2, s = 3, n = 8..15 and k = 2, s = 4, n = 10..17 (Erdős–Gallai);
  - k = 3, s = 3, n = 12..20 and k = 3, s = 4, n = 15..21 (Frankl's k = 3 theorem);
  - k = 4, s = 2, n = 12..19 (earlier certificates and Frankl 2013);
  - **k = 4, s = 3: n = 16 (Kleitman, 1365), n = 25 (5335) and n = 26 (6095) (Frankl 2013)**, plus n = 17, 20, 24.

  The optimum equals the formula in every case. The decoded optimal traces have |G| = 1105 for n ≥ 17, which is the star of {1,2,3} inside [16] (C(16,4) − C(13,4) = 1105). For n = 16 the trace is |G| = 1365 = C([15],4).
- **Sorting-network encoding** (`validate_sn.py`, `validate_sn_log.txt`, `validate_rest_log.txt`). This encoding is used for k = 6. It passed the same semantic test, with comparator outputs set to OR/AND and the root equal to [sum ≥ T+1]. It also passed a simulation self-test on 300 random weighted instances. The same threshold tests and decoded checks passed for:
  - k = 3, s = 3, n = 12..18;
  - k = 4, s = 2, n = 12..19;
  - k = 4, s = 3, n = 16, 17, 25;
  - k = 5, s = 2, n = 15, 16, 17.
- **Direct unreduced model** (`direct_check.py`, `direct_big.py`, `direct_log.txt`, `direct17_log.txt`). This model has one variable per k-subset of [n], the shift implications, a clause for **every** (s+1)-tuple of pairwise disjoint k-sets of [n], and an unweighted cardinality constraint. It uses only "WLOG shifted", not Lemma 1 or 2. Results, each with the decoded SAT model re-checked:
  - k = 2, s = 3, n = 9..13: optimum = formula.
  - k = 3, s = 3, n = 13, 14, 15 (up to 7,007,000 quadruple clauses): optimum = formula.
  - k = 4, s = 3, n = 16 (2,627,625 clauses): optimum 1365.
  - **k = 4, s = 3, n = 17: 44,669,625 disjoint-quadruple clauses on 2380 variables.**
    - |F| ≥ 1380 is UNSAT (84.6 s).
    - |F| ≥ 1379 is SAT (9.0 s), and the model was re-checked.
    - Optimum 1379, identical to the reduced model. Building the model took 137 s.

    This is an exploratory cross-check, not a DRAT certificate.
- **Bug found during validation (in the checker, not the certificate path).** The independent matching checker made an exact SAT call. On the Kleitman family C([15],4) this call is pigeonhole-hard ("4 disjoint 4-sets in 15 points"), so it hung. I added the exact counting pre-check "t disjoint k-sets need tk points" and re-ran the test. The partition search was also sped up, and the new version was checked against brute force on random families.

## k = 6, s = 2, n = 19..27 (time-permitting part)

**Model.**
- 18564 trace variables, 74256 down-set clauses and 2,858,856 partition clauses.
- PB encoding: sorting networks (`make_cnf_sn.py`, validated as described above). The GTE root alone would have had about 10^8 clauses.
- The CNFs are large: 1.9M–9M variables and 5.6M–16M clauses, because every class's sorted outputs are repeated w_j times.

EMC values: T = C(n,6) − C(n−2,6). This is 14756, 20196, 27132, 35853, 46683, 59983, 76153, 95634 and 118910 for n = 19..27.

**SAT side, n = 23** (`validate_k6_log.txt`). At "≥ T0" the solver found a trace in 13 s: |G| = 10556, the star of {1,2} inside [18]. It was decoded and checked independently, with weight 46683 = T0, as a down-set, as partition-free, and as a lifted family in [23] with no 3 pairwise disjoint members.

**Certificates obtained** (CaDiCaL 1.9.5 + drat-trim; `cert_k6_*_log.txt`, `certs/summary.txt`):

| n | T | vars | clauses | solve s | check s | DRAT bytes | verdict | CNF sha256 | DRAT sha256 |
|---|---|---|---|---|---|---|---|---|---|
| 20 | 20196 | 2186006 | 6126954 | 1149.3 | 1692.2 | 1,482,573,192 (deleted, >200 MB) | VERIFIED | f62a9b0947d3155ee73850a1cc0c933b7c973dfd0a07230771023544867bd31f | ca7dacd7f9ca8641eb22bf7b964a45e09879210dc9979d2c3871e7665a1be781 |
| 21 | 27132 | 2545694 | 6642414 | 854.3 | 2088.9 | 1,359,801,790 (deleted, >200 MB) | VERIFIED | 243efabde7583a3aab526a6ff5825ea14caa1ec6c0aabda0d9630cb3e53ff0da | 6f4d7498563b85344c637e7ecb495235e3324586af682cf38dc1490b5e44ec2d |
| 22 | 35853 | 3106496 | 7451640 | 915.2 | 2629.5 | 1,744,627,789 (deleted, >200 MB) | VERIFIED | 29148883cf7cff947685b8badddf816334172e8f49aad3249a0142060b18555f | b4614e06aaf85ac527364a7ddc4d6c37e38db9f05317c4158f2f3decffc6ed65 |
| 23 | 46683 | 3778172 | 8417316 | 441.0 | 5590.6 | 1,313,292,534 (deleted, >200 MB) | VERIFIED | 7368333ec2cbc8d088bb7b66d533e59e58cd4b7d06d11c51ce0704fa4f7a914c | d12240263ad269f4c66a0a69d2906daeb34dde168b778fee9104cc3e4eb6fccd |
| 24 | 59983 | 4623448 | 9632620 | 786.5 | 2514.4 | 2,273,849,483 (deleted, >200 MB) | VERIFIED | ac7e7a8907e600ec1535ca2291cd126decb3740af2520aa7b36f9e2a70abfe3f | c66ae04907eab633588204976a5a4e3f3f7a02c0b50677e34ce84f169ba56dfa |
| 25 | 76153 | 5825730 | 11365817 | 85.5 | 1187.9 | 140,256,716 | VERIFIED | 9583e61e486e3dcfc1517937019d73e393bc325952c8259b03b1c0f58ed4b7a5 | 7456e5acc64d7d3e2cf29248daf4b81515cd5204e2ab6c3600c8c81f4977b2ec |
| 27 | 118910 | 8977894 | 15902041 | 89.1 | 46.4 | 36,305,669 | VERIFIED | ec7c71981e89e3d655a04665b1703b08917b27fffd6d87d50740df7699380355 | 7d76e728708bcb1e98b162e14560946e02a567e31c7c62209cdd06a81c08410e |

- Proofs over 200 MB were deleted after hashing, as instructed. The CNFs are kept where disk allowed, and `python cert.py --sn 6 2 n` regenerates them byte-identically (deterministic generator).
- For n = 24, drat-trim's own "verification time" line printed a negative number (a clock overflow in drat-trim). The table gives the wall-clock time measured by `cert.py`. The `s VERIFIED` line is present.

**n = 19 (not settled).**
- Plain CaDiCaL on the full CNF (1.85M vars, 5.6M clauses) was run as an exploratory probe with no proof logging. It ran from about 18:25 to the end of the session (well over 1 CPU-hour) without an answer.
- **Cube-and-conquer** (`cube.py`, `cube_k6_s2_n19_log.txt`). This is an adaptive split on balanced trace variables, with a 300 s Glucose budget per cube. Every positive branch at depths 0..7 timed out, and no cube was refuted, so I stopped it.
  - The pipeline itself works. Splitting, the coverage check (pairwise contradictory, Σ2^−|c| = 1) and the per-cube DRAT checking were tested end-to-end on k = 4, s = 3, n = 17. That gave 3 cubes, all VERIFIED.
- **Kleitman cut.** I added the redundant, theorem-backed constraint |G| ≤ C(17,6). It is sound by Kleitman 1968, because G is a family of 6-sets of [18] with no 3 disjoint members. The flag `kleitman=True` in `make_cnf_sn.make` adds it, and it is tested on k = 4, s = 3, n = 17. With the cut, the probe at n = 19 (`probe_k6_kleitman.txt`) gave no answer: about 2h25m wall-clock with the Kleitman cut alone (19:10 to 21:35), and about 50 min with the Kleitman cut plus the link cut |F(19)| <= m(18,5,2) = 4200 (from the earlier certified k=5, s=2, n=18 result). I stopped both probes at the end of the session. Plain CaDiCaL without cuts also ran about 3h10m (from about 18:25) with no answer, and I stopped it too.
- Diagnosis: n = 19 sits next to the Kleitman threshold n = 18, where the clique C([17],6) (weight 12376) competes with the star (14756). The refutation needs pigeonhole-like counting, which is hard for resolution. The same effect made k = 4, s = 3, n = 17 the slowest k = 4 case.
- Ideas for further work:
  - more theorem-backed cuts, e.g. |F(19)| ≤ m(18,5,2) = 4200, which is certified by the earlier k = 5, s = 2 run;
  - a native PB solver such as RoundingSat, which has cutting-planes reasoning, with VeriPB proofs;
  - a better split heuristic.

## Literature check for k = 4, s = 3 (2026-11-26)

These are the results that could cover (k,s) = (4,3), with each one's threshold made explicit.

| Result | Hypothesis | Covers k=4, s=3 at |
|---|---|---|
| Kleitman 1968 | n = k(s+1) | n = 16 |
| Frankl, JCTA 120 (2013) | n ≥ (2s+1)k − s | n ≥ 25 |
| Frankl, Israel J. Math. 222 (2017) | k(s+1) ≤ n < (s+1)(k + 1/(2k^{2k+1})) (as quoted on erdosproblems #1020; prior notes) | n = 16 only (the upper end is 16 + 2·10⁻⁶) |
| Frankl–Lu–Ma–Wu, arXiv:2602.19230 (v2 Jun 2026), Thm 1.2 | 4-uniform, "n ≥ 5s and n ≥ n₀ for some absolute constant n₀". §4: "enough to take n₀ = 10^{10^7}". §4 also reduces to n/8 ≤ s ≤ n/5, citing Frankl 2013 for s ≤ n/8 | nothing new for s = 3. It needs n ≥ 10^{10^7}, and that range is already Frankl 2013. |
| Hou–Hu–Liu, arXiv:2605.26060 (v2 Sep 2026), main theorem | 4-uniform, **s ≥ 6004** and n ≥ 4s+4 | none (s = 3) |
| Kolupaev–Kupavskii, Discrete Math. 346 (2023), arXiv:2206.01526 | n ≤ (s+1)(k + 1/(100k)) with s large (s > 101k³ per the prior notes) | none |
| Frankl–Kupavskii, JCTB 157 (2022) | n ≥ (5/3)sk − (2/3)s, s ≥ s₀ (not explicit) | none |
| Huang–Loh–Sudakov (CPC 2012); Bollobás–Daykin–Erdős (1976) | n ≥ 3k²s, n > 2k³s | weaker than Frankl 2013 |
| Cao–Liu–Zhang arXiv:2608.19118; Chi–Sun–Wang arXiv:2610.16203 | s ≥ s₀(k), not explicit / s sufficiently large | none |

- A web search for small-s 4-uniform or computer-verified cases found nothing beyond the above.
- One result had a similar title: arXiv:2511.21628, "complete solution of the Erdős–Kleitman matching problem for n ≤ 3s". It is about the **non-uniform** problem, so it is not relevant here.
- Sources read this session:
  - the arXiv abstract pages of 2602.19230, 2605.26060 and 2511.21628;
  - the HTML of 2602.19230 (Thm 1.2 and §4);
  - web-search snippets for Kolupaev–Kupavskii.
- The Frankl 2017 and Frankl–Kupavskii ranges come from the repo-root attack/LITERATURE.md. They were not re-read.
- Caveat: an obscure note settling small cases could have been missed.

**Status before this work:** n = 17..24 open, n = 16 Kleitman, n ≥ 25 Frankl 2013.

For k = 6, s = 2 the same table gives: n = 18 Kleitman, n ≥ (2s+1)k − s = 28 Frankl 2013, and n = 19..27 open. Neither 4-uniform paper applies, and the large-s results do not apply either.

## Trust base

The results rest on:
- the standard shifting lemma (Lemma 0) and the short proofs of Lemmas 1–2 and the weight formula above;
- the correctness of `emc_model.py` and `make_cnf.py` (≈ 200 lines), plus `make_cnf_sn.py` for k = 6. All three are cross-validated as described above;
- drat-trim.

The SAT solver is not trusted. The optional cuts (`kleitman`, `link_bound` in `make_cnf_sn.make`) were used only in the n = 19 probes, **not** in any certificate listed.

## Reproduce (from k4-s3/attack; python without -I, with -X utf8)

```
python emc_model.py                 # partition counts = m!/(k!^(s+1)(s+1)!)
python verify_lemmas.py             # weights + exhaustive lemma checks
python verify_lemmas_random.py      # random lemma checks, s=3,4
python validate_encoding.py         # GTE semantic + threshold tests on known values
python validate_sn.py               # sorting-network encoding tests
python direct_check.py 4 3 16 ; python direct_big.py 4 3 17   # unreduced cross-check
python cert.py 4 3 17 18 19 20 21 22 23 24                    # k=4,s=3 certificates (~10 min)
python cert.py --sn 6 2 20 21 22 23 24 25 26 27               # k=6,s=2 (hours; proofs up to 2.3 GB)
python cube.py k s n budget [maxdepth]                        # cube-and-conquer (phase-1 Glucose)
```

## Files

- **Code:** `emc_model.py`, `make_cnf.py`, `make_cnf_sn.py`, `cert.py`, `cube.py`, `verify_lemmas.py`, `verify_lemmas_random.py`, `validate_encoding.py`, `validate_sn.py`, `direct_check.py`, `direct_big.py`, `probe.py`, `probe_sn.py`, `k6_table.py`.
- **Logs:** `*_log.txt`, `probe_*.txt` and `cube_*` logs.
- **Certificates:** in `certs/`. The `summary.txt` file there has one line per certificate.
