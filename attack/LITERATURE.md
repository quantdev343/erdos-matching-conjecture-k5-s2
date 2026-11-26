# EMC, case k = 5, s = 2: literature status (checked 2026-11-26)

> Original write-up of this pipeline, kept as written except that local file paths were made relative. Not every certificate mentioned here is shipped in this repository; see `certs/manifest.txt` and the top-level `README.md`.

Notation: m(n,k,s) is the largest family of k-subsets of [n] with no s+1 pairwise disjoint
members. EMC says that for n ≥ k(s+1),
m(n,k,s) = max{ C(n,k) − C(n−s,k), C(k(s+1)−1, k) }.
On erdosproblems #1020, r means k and the site's k means s+1.

The case here is k = 5, s = 2 (no 3 pairwise disjoint 5-sets). The conjectured values are:
- n = 15: 2002 = C(14,5).
- n ≥ 16: C(n,5) − C(n−2,5). The star term already wins at n = 16 (2366 > 2002).

## Results located and whether they cover (k=5, s=2)

| Result | Range | Covers k=5, s=2 at |
|---|---|---|
| trivial | n < k(s+1) | n ≤ 14 |
| Kleitman 1968, J. Combin. Theory 5, 157–163 | n = k(s+1) | n = 15 |
| Frankl, "Improved bounds for Erdős' Matching Conjecture", JCTA 120 (2013) | n ≥ (2s+1)k − s | n ≥ 23 |
| Frankl, "Proof of the Erdős matching conjecture in a new range", Israel J. Math. 222 (2017) 421–430, doi:10.1007/s11856-017-1595-7 | k(s+1) ≤ n ≤ (s+1)(k + 1/(2k^{2k+1})) (as quoted on erdosproblems #1020) | only n = 15 |
| Kolupaev–Kupavskii, "Erdős Matching Conjecture for almost perfect matchings", Discrete Math. 346 (2023) 113304, arXiv:2206.01526 | k ≥ 5, s > 101k³ (or 100k³), n < (s+1)(k + 1/(100k)) | none (needs s > 12000) |
| Frankl–Kupavskii, "The Erdős Matching Conjecture and concentration inequalities", JCTB 157 (2022) 366–400, arXiv:1806.08855 | n ≥ (5/3)sk − (2/3)s, s ≥ s₀ (not explicit) | none |
| Frankl–Kupavskii, "Two problems on matchings in set families – in the footsteps of Erdős and Kleitman", arXiv:1607.06126 (JCTB 2019) | Hilton–Milner-type stability for n ≥ (2+o(1))sk, with the o(1) depending on s and not explicit | none explicit |
| Cao–Liu–Zhang, "A Near-Optimal Linear Range for the Erdős Matching Conjecture", arXiv:2608.19118 (Aug/Sep 2026) | n ≥ (k+1)s for s ≥ s₀(k); the paper says s₀(k) "is not explicit" | none |
| Chi–Sun–Wang, "A Proof of the Erdős Matching Conjecture for Large Matchings via Sharp Tail Probability…", arXiv:2610.16203 (Oct 2026) | k ≥ 3, all n ≥ k(s+1), s sufficiently large | none |
| Frankl–Lu–Ma–Wu, arXiv:2602.19230 (2026); Hou–Hu–Liu, arXiv:2605.26060 (2026) | k = 4 only | not k = 5 |
| Frankl–Rödl–Ruciński (CPC 2012); Łuczak–Mieczkowska (JCTA 2014); Frankl (DAM 216, 2017) | k = 3 only | not k = 5 |
| Huang–Loh–Sudakov (CPC 2012) n ≥ 3sk²; Bollobás–Daykin–Erdős 1976; Frankl–Łuczak–Mieczkowska (EJC 2012) | large n | weaker than n ≥ 23 |
| Mishra, "Erdős Matching (Conjecture) Theorem", arXiv:2602.01471 | claims all n | **not accepted.** A user, StijnC, posted a concrete error in Lemma 4 on the #1020 forum (Feb 2026), with a counterexample to the paper's algorithm at n=6, k=2, s=3. |

Shifting is WLOG: shifting does not increase the matching number. This is standard and used
in all the works above, e.g. Frankl, "The shifting technique in extremal set theory",
Surveys in Combinatorics 1987.

## Conclusion of the literature step

| n | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | ≥ 23 |
|---|---|---|---|---|---|---|---|---|---|---|
| status before this work | trivial | Kleitman | open | open | open | open | open | open | open | Frankl 2013 |

- I found no paper that settles s = 2 for general k, or k = 5 at any n in 16..22.
- The 2026 asymptotic papers all need s large, with a non-explicit threshold.
- The erdosproblems #1020 page lists none of these ranges as covering the case. It does not even list Frankl 2013, whose bound gives n ≥ 23 here.
- Searches were made on 2026-11-26 using web search plus arXiv abstract and HTML pages. Paywalled journal versions were not read, so the Frankl 2017 constant comes from the erdosproblems summary.
- Caveat: a short or obscure note proving the s = 2 case could have been missed. No survey or 2026 paper I read mentions one.

See RESULT.md for the computer settlement of n = 16..22.
