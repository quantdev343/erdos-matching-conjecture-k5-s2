# Adversarial review of the human proof (`human/PROOF.md`) (EMC, k=5, s=2)

**Verdicts**
- **Case B, all k ≥ 2 and n ≥ 3k+1: CORRECT.**
- **Case A, k=5, n ≥ 20: CORRECT.** It covers every n ≥ 20 by a short analytic monotonicity argument (below). Frankl's n ≥ 23 theorem is not used.
- **n = 19 certificate: VALID.** I re-checked it in exact arithmetic with my own checker. The leaves form an exhaustive split.

**Result.** EMC(k=5, s=2) for n ≥ 20 has a complete human proof. Its only external inputs are Frankl's shifting lemma and Kleitman's averaging bound at n = 3k. n = 19 adds a small exact LP certificate. n = 16..18 still depends on the SAT/DRAT certificates, as the document says.

I found no mathematical error. The minor issues are listed in §5.

## 1. Reduction and case split
- I re-derived (R1)–(R5).
  - (R2): order-preserving compression into [3k].
  - (R3): the trace B*, weights C(n−3k+t, t), and the fact that F_max is shifted with ν(F_max) ≤ 2.
  - (R5): links. y ≥ 3k leaves at least 2 free elements in [y−1]. Replacing y by a smaller absent element gives a componentwise-smaller set, so the family stays shifted.
- **The split is exhaustive.** If E ∈ G has 3k ∈ E and e₁ ≥ 3, then e_i ≥ i+2 and e_k = 3k. So (3,…,k+1,3k) ≤ E, and this set is in G because G is a down-set. Case B is exactly the complement.
- **Hypotheses are used correctly.**
  - Theorem B and the LP certificates use only the separating partitions, which is a valid relaxation.
  - Kleitman is applied to F ∩ C([3k],k) of the original family, which has full ν ≤ 2.

## 2. Theorem B (double counting)
- In case B, G∖S consists of k-sets E ⊆ [3,3k−1]. Each has t = 0, so weight 1.
- Fix E with R = [3,3k−1]∖E, so |R| = 2k−3. The triples are (E, {i}∪Y∪{3k}, {j}∪Z), with |Y| = k−2 and |Z| = k−1. There are 2·C(2k−3, k−2) of them.
- A fixed Q occurs with C(2k−1, k) choices of E, and a fixed P with C(2k−2, k).
- The ratios are C(2k−1,k)/(2C(2k−3,k−2)) = (2k−1)/k and C(2k−2,k)/(2C(2k−3,k−2)) = (k−1)/k. I derived these by hand; they are also enumerated for k = 3, 4, 5.
- For k=5 the constants are 70, 126 and 56, as claimed.
- **Conclusion.** Σ_G w − T ≤ |N| − |P_miss| − Σ_{Q_miss} w ≤ −Σ_{Q_miss}(w − (2k−1)/k) − |P_miss|/k.
- **Heavy sets.** Q ∋ 3k forces t ≥ 1, so w ≥ n−3k+1 ≥ 2 > (2k−1)/k.
- **Equality case.** Equality forces Q_miss = P_miss = ∅, then N = ∅, then no star set is missing. So G = S. This is correct.
- **ILP cross-check (own model).** I maximised the weight over case-B down-sets that avoid every separating triple:
  - k=2, n=7..12;
  - k=3, n=10..15;
  - k=4, n=13, 14, 16, 20.

  The optimum equals T in every case.

## 3. Case A (k=5, n ≥ 20)
- **Kleitman at n = 3k.** Averaging over the ordered partitions of [3k] into three k-sets: each partition has at most 2 blocks in F, so |F| ≤ (2/3)·C(3k,k) = C(3k−1,k).
  - This gives 56, 330 and 2002 for k = 3, 4, 5.
  - The excesses over T(3k,k) are 7, 45 and 286.
- **Cross-intersecting bound (R6).** If 𝒜, ℬ ⊆ C([N],j) are cross-intersecting and N ≥ 2j, then |𝒜| + |ℬ| ≤ C(N,j).
  - The Katona-circle proof given is correct. The arcs I_r and J_r are disjoint, J_r runs over all arcs, and averaging over cyclic orders finishes it.
  - It is applied with j=2 on M−5 ≥ 7 points and with j=3 on N−6 ≥ 9 points.
- **Lemma 2.** H₂(R) ≤ max(R+2, 10): the proof is correct.
  - Brute force gives H₂ = 10, 10, 10, 11 for R = 6..9, which meets the bound with equality.
  - δ₂(R) = (2R−3) − max(R+2,10).
- **Lemmas 3 and 4.** I checked the following.
  - Replacing L by L_max is legitimate: it keeps (3,…,j+2), shiftedness and ν ≤ 2.
  - Missing sets {i}∪X with max ≥ 3j have trace (i, …, 3j) ∈ Q_miss, and they lie in disjoint fibres.
  - At most 6 (for j=3) and 20 (for j=4) missing sets have small maximum.
  - Theorem B is invoked at level j with n = M ≥ 10 or N ≥ 13. Since w ≥ M−8 (or N−11), each term satisfies w − c ≥ (1 − c/(M−8))·w.
  - In the A-subcases, the links L_v have ν ≤ 2 by (R5) and contain (3,…,j+1). The bound H_{j−1}(v−1) is used only where Lemma j−1 is valid: R ≥ 9 for H₂, and M ≥ 12 for H₃.
  - The Pascal decompositions T(M,3) = 49 + Σ(2v−5), T(N,4) = 285 + Σ T(z−1,3) and T(n,5) = 1716 + Σ T(y−1,4) hold.
- **Main inequality.** In Proposition A, F_max contains (3,4,5,6,y) for every y ≥ 15.
  - So |F| ≤ |F_max ∩ C([15],5)| + Σ_{y=16}^{n} |L_y| ≤ 2002 + Σ H₄(y−1) = T(n) + 286 − Σ_{N=15}^{n−1} δ₄(N).
  - Each L_y ⊆ C([y−1],4) is shifted, has ν ≤ 2 and contains (3,4,5,6). The step is valid.
- **Numbers (exact).**
  - Σ_{N=15}^{19} δ₄ ≥ 196397/504 ≈ 389.68 ≥ 286, which settles n = 20.
  - Σ_{N=15}^{18} ≈ 212.95, which is why the chain does not reach n = 19.
- **All n ≥ 20 (analytic, not only "checked to 200").**
  - δ₂(R) ≥ 4 for R ≥ 9, so A₃(M) ≥ 8.
  - B₃(M) > 0 for M ≥ 12 (C(7,2) = 21 > 6). Hence δ₃ > 0 for every M ≥ 12.
  - Then A₄(N) ≥ A₄(16) = 610/21 ≈ 29.05 > 0, and B₄(N) > 0 for N ≥ 16. Hence δ₄(N) > 0 for every N ≥ 16.
  - So the deficit sum does not decrease in n, and once it reaches 286 at n=20 it stays above for every n ≥ 20.
  - No appeal to Frankl (n ≥ 23) is needed.
- **Solver comparison.** My HiGHS solves agree with `sanity_stab.py`. The exact deficits are δ₃ = 20..65 (M = 12..17) and δ₄ = 83..285 (N = 15..19), which dominate the human bounds.

## 4. n = 19 certificate
- `check_certs.py` passes. I also wrote my own checker, `my_cert_check.py`, with a bitmask representation and no shared code. It checks the following:
  - every multiplier is ≥ 0;
  - every shift pair is an elementary one-step lowering inside C([15],5);
  - every triple is a genuine partition of [15] with 1 and 2 in different blocks;
  - the fixings match the leaf definitions and are propagated down from fix1 sets and up from fix0 sets;
  - floor(bound) ≤ 5440.
- Exact bounds:

  | leaf | exact bound |
  |---|---|
  | A2 | 9957/2 |
  | A1a | ≈ 5264.375 |
  | A1b | 28679/6 |
  | B | 5440 exactly |

- The leaves {a∉G}, {a∈G, b∉G}, {a,b∈G, c∉G} and {a,b,c∈G} are exhaustive. Here a = (3,4,5,6,15), b = (2,7,8,9,10) and c = (1,3,13,14,15).

## 5. Minor issues (none affects correctness)
1. **Monotonicity is stated loosely.** §4 says "Each bound is increasing … also checked up to 200". The rigorous form is the one-line positivity argument in §3 above, which the proof should state explicitly.
2. **§7 claims more than it proves.** It says "It yields EMC for n ≥ n₀(k)" for general k without proof. The sketch is plausible: δ_j → ∞ level by level, starting from δ₂(R) ≥ R−5. But it is not proved, and it is not needed for k=5.
3. **Wrong section reference.** The `chain.py` docstring refers to "Section 5"; it should be §4.
4. **Unused clamp.** `chain.py` clamps with max(0, ·). This is harmless because the clamped arguments are positive in the range used.
5. **Solver-only statements.** The "ILP optima" and "exact deficits = C(·−5,2)−1, C(·−6,3)−1" are solver results without certificates. They are presented only as cross-checks, which is fine.

## 6. Files
- `my_checks.py` and `log_my_checks.txt`: exact chain, Pascal decompositions, Lemma 2 brute force, Theorem B ILP.
- `my_cert_check.py` and `log_my_cert_check.txt`: independent n = 19 certificate check.
- `log_sanity_stab.txt`: the proof author's ILP sanity run.
