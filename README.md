# Erdős #438 — exact values a(225) = 79 and a(250) = 87

**Finite partial result only.** For Erdős problem #438, let a(N) be the
largest size of a set A ⊆ {1,…,N} such that no two elements of A
(equal or not, so 2a included) sum to a perfect square. The density
question is settled: the extremal density is 11/32 (Massias'
construction; Khalfalah–Szemerédi). Nothing here touches that; this
package extends the table of exact finite values.

## Prior work / credit

- OEIS A363069 tabulates a(N) up to N = 126.
- David Balsa, submission `mxlhe5` (VERIFIED 2026-12-27, repo
  davidbp87-droid/erdos-438-square-sum-free-exact-values):
  a(150) = 54, a(175) = 62, a(200) = 70, with branch-and-bound
  certificates. This package builds directly on that frontier.
- Searches on 2026-12-29 (erdosproblemaday #438 submissions, web,
  GitHub) located no exact value beyond N = 200 and no set of size
  79 in {1,…,225} or 87 in {1,…,250}.

## Result

- **a(225) = 79.** The explicit set A225 in `results.txt` (79 elements,
  max element 225) has no two elements summing to a square, and
  CP-SAT proves no such set of size 80 exists in {1,…,225}
  (INFEASIBLE, 148.7 s, 4 workers, with all 57 maximal-clique
  constraints added; the plain optimisation model first gave
  79 ≤ a(225) ≤ 80 in 180 s).
- **a(250) = 87.** The explicit set A250 in `results.txt` has
  87 elements and no square sum, and CP-SAT proves no such set of
  size 88 exists in {1,…,250} (INFEASIBLE, 341.2 s, 4 workers, with
  all 71 maximal-clique constraints; the plain optimisation model
  first gave 87 ≤ a(250) ≤ 88 in 300 s).

Controls: the same model reproduces Balsa's a(150) = 54 (OPTIMAL,
4.8 s) and a(200) = 70 (OPTIMAL, 37.5 s) exactly.

## Verification

```
pip install ortools
python3 verify438.py          # stdlib only, <1 s, prints PASS
python3 solve438.py           # proves a(225) <= 79, ~2-3 min, PASS
python3 solve438.py 250       # proves a(250) <= 87, ~6 min, PASS
python3 solve438.py --controls  # a(150)=54, a(200)=70, ~45 s
```

`verify438.py` is independent of the solver: it checks both explicit
sets directly from the definition (including a = b), rejects negative
controls (e.g. adjoining 2, since 2+2 = 4), and recomputes
a(30) = 13 and a(34) = 14 by brute-force branch and bound.

## AI assistance

The search, computation and code were produced with AI assistance
(Claude, Anthropic), declared here and in the submission.
