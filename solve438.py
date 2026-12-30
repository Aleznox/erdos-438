#!/usr/bin/env python3
"""Exact a(N) for Erdos #438 via CP-SAT (OR-Tools).

a(N) = largest |A|, A subset of {1..N}, no a+b (a<=b in A) a square.
Vertices x with 2x a square are excluded; edge x-y iff x+y is a square;
a(N) is the independence number. Maximal-clique constraints (all
triangles here) strengthen the decision model.

Usage:
  python3 solve438.py            # prove a(225)=79: set of 79 in
                                 # results.txt + >=80 INFEASIBLE (~2-3 min)
  python3 solve438.py --controls # reproduce Balsa a(150)=54, a(200)=70
Requires: pip install ortools
"""
import math, sys, time
from ortools.sat.python import cp_model

def build(N):
    verts = [x for x in range(1, N + 1) if math.isqrt(2 * x) ** 2 != 2 * x]
    idx = {v: i for i, v in enumerate(verts)}
    adj = {v: set() for v in verts}
    edges = []
    for x in verts:
        s = math.isqrt(x + 1)
        while s * s <= x + N:
            y = s * s - x
            if y > x and y in idx:
                edges.append((x, y)); adj[x].add(y); adj[y].add(x)
            s += 1
    cliques = []
    def bk(R, P, X):
        if not P and not X:
            if len(R) >= 3:
                cliques.append(tuple(sorted(R)))
            return
        u = max(P | X, key=lambda v: len(P & adj[v]))
        for v in list(P - adj[u]):
            bk(R | {v}, P & adj[v], X & adj[v])
            P.remove(v); X.add(v)
    bk(set(), set(verts), set())
    m = cp_model.CpModel()
    xs = [m.NewBoolVar(f"x{v}") for v in verts]
    for a, b in edges:
        m.Add(xs[idx[a]] + xs[idx[b]] <= 1)
    for c in cliques:
        m.Add(sum(xs[idx[v]] for v in c) <= 1)
    return m, xs, verts, idx, len(edges), len(cliques)

def run(N, K=None, tlim=900):
    m, xs, verts, idx, ne, nc = build(N)
    if K is None:
        m.Maximize(sum(xs))
    else:
        m.Add(sum(xs) >= K)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = tlim
    solver.parameters.num_search_workers = 4
    t = time.time(); st = solver.Solve(m); dt = time.time() - t
    print(f"N={N} K={K} verts={len(verts)} edges={ne} cliques={nc} "
          f"{solver.StatusName(st)} {dt:.1f}s", flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        A = [v for v in verts if solver.Value(xs[idx[v]])]
        print(f"  |A|={len(A)} A={A}", flush=True)
        return st, len(A)
    return st, None

def require(st, expected, label):
    """Fail unless CP-SAT returned exactly the expected status.

    In particular a timeout (UNKNOWN) or a merely FEASIBLE decision
    run is a failure, never a PASS: only INFEASIBLE proves the upper
    bound, and only OPTIMAL proves a control value.
    """
    if st != expected:
        raise AssertionError(
            f"{label}: expected {cp_model.CpSolver().StatusName(expected)}, "
            f"got {cp_model.CpSolver().StatusName(st)}")

if __name__ == "__main__":
    if "--controls" in sys.argv:
        st, val = run(150)
        require(st, cp_model.OPTIMAL, "control a(150)")
        assert val == 54, val
        st, val = run(200)
        require(st, cp_model.OPTIMAL, "control a(200)")
        assert val == 70, val
        print("PASS controls a(150)=54 a(200)=70 (Balsa mxlhe5)")
    elif "250" in sys.argv:
        st, _ = run(250, K=88)
        require(st, cp_model.INFEASIBLE, "a(250) <= 87")
        print("PASS a(250) <= 87; with A250 in results.txt, a(250) = 87")
    else:
        # upper bound: no square-sum-free set of size 80 in {1..225};
        # only an explicit INFEASIBLE status proves this (a timeout
        # returning UNKNOWN must fail, not print PASS).
        st, _ = run(225, K=80)
        require(st, cp_model.INFEASIBLE, "a(225) <= 79")
        print("PASS a(225) <= 79; with A225 in results.txt, a(225) = 79")
