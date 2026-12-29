#!/usr/bin/env python3
"""Independent stdlib check: explicit sets, and brute-force exact a(N)
for small N. The optimality proof for N=225 is in solve438.py."""
import math, ast, re, sys

def is_square(n):
    r = math.isqrt(n)
    return r * r == n

def valid(A, N):
    if len(set(A)) != len(A) or any(not (1 <= a <= N) for a in A):
        return False
    return all(not is_square(a + b) for i, a in enumerate(A) for b in A[i:])

def exact_bruteforce(N):
    # branch and bound over vertices 1..N, independent of any solver
    verts = [x for x in range(1, N + 1) if not is_square(2 * x)]
    best = [0]
    def rec(i, chosen, forbidden):
        if len(chosen) + (len(verts) - i) <= best[0]:
            return
        if i == len(verts):
            best[0] = max(best[0], len(chosen))
            return
        v = verts[i]
        if v not in forbidden:
            nf = set(forbidden)
            s = math.isqrt(v + 1)
            while s * s <= v + N:
                nf.add(s * s - v); s += 1
            rec(i + 1, chosen + [v], nf)
        rec(i + 1, chosen, forbidden)
    rec(0, [], set())
    return best[0]

def main():
    txt = open("results.txt").read()
    A225 = ast.literal_eval(re.search(r"A225 = (\[.*\])", txt).group(1))
    A250 = ast.literal_eval(re.search(r"A250 = (\[.*\])", txt).group(1))
    assert len(A225) == 79 and valid(A225, 225), "A225 invalid"
    assert len(A250) == 87 and valid(A250, 250), "A250 invalid"
    # negative controls: 2 is forbidden (2+2=4); 1+8=9
    assert not valid([2], 225)
    assert not valid([1, 8], 225)
    assert not valid(A225 + [2], 225)
    # brute-force exact values (OEIS A363069): a(30)=13, a(34)=14
    assert exact_bruteforce(30) == 13
    assert exact_bruteforce(34) == 14
    print("PASS: |A225|=79 valid, |A250|=87 valid, controls rejected, "
          "brute force a(30)=13, a(34)=14")

if __name__ == "__main__":
    main()
