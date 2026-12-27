#!/usr/bin/env python3
"""Check finite mask laws by assignment, matching and exact rate arithmetic."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, isclose, log2

import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def check_stars(delta, m, outages):
    """One ticket per star and several tickets for the same empty outcome."""
    nodes = list(combinations(range(delta), m))
    stars = [sum(1 << j for j, node in enumerate(nodes) if i in node)
             for i in range(delta)]
    masks = stars + [0] * outages
    n, total = len(nodes), len(masks)
    require(len(set(stars)) == delta, "repeated star")
    for j in range(n):
        count = sum((mask >> j) & 1 for mask in masks)
        require(count == m, "wrong survival multiplicity")

    # The visible entropy merges identical outcomes. Ticket entropy overcounts.
    entropy = sum((k / total) * log2(total / k) for k in Counter(masks).values())
    s = Fraction(delta, total)
    alpha = Fraction(m, total)
    h2 = sum(-float(p) * log2(p) for p in (s, 1-s) if p)
    require(isclose(entropy, h2 + float(s) * log2(delta),
                    rel_tol=0, abs_tol=1e-12), "mask entropy")
    require(entropy >= float(s) * log2(1/alpha) - 1e-12, "atom bound")

    # A mask coupling can be lifted to two uniform ticket marginals by
    # sampling tickets conditionally. The assignment optimum is exact by
    # the decomposition of doubly stochastic matrices into permutations.
    costs = np.array([[(a & b).bit_count() for b in masks] for a in masks])
    rows, cols = linear_sum_assignment(costs)
    overlap = Fraction(int(costs[rows, cols].sum()), total * n)
    code_rate = Fraction(comb(delta - 2, m - 2), n)
    predicted = max(0, 2*s - 1) * code_rate
    require(predicted == overlap, "transport and outer code disagree")
    require(overlap <= alpha**2 * max(0, 2*s - 1) / s**2, "upper bound")

    # Test the feasibility of a coupling supported on disjoint masks alone.
    matching = maximum_bipartite_matching(csr_matrix(costs == 0))
    require(bool(np.all(matching >= 0)) == (overlap == 0), "disjoint coupling")
    if overlap and alpha <= Fraction(1, 16):
        require(entropy > 1 + log2(1/alpha)/2, "positive-rate entropy bound")
    if outages == delta:
        require(overlap == 0 and s * code_rate > 0, "discarded outages undetected")
    print(f"stars={delta}, m={m}, outages={outages}, alpha={alpha}, "
          f"H={entropy:.9f}, normalized overlap={overlap}")
    return alpha, entropy, overlap


def check_budget():
    """Use alpha=2^(-L), h=3L/4 and m=L with log2(L) integral."""
    for L in (64, 256, 1024, 4096):
        m = L
        log_m = m.bit_length() - 1
        require(1 << log_m == m, "m must be a power of two")
        h = 3 * L // 4
        delta = (h - 1) * m * 2**L // (L + log_m)
        s = Fraction(delta, m * 2**L)
        require(1 + s * (L + log_m) <= h and s <= 1, "budget")
        rate = (2*s - 1) * Fraction(m * (m - 1), delta * (delta - 1))
        ratio = rate * 2**(2*L)
        require(0 < ratio < Fraction(8, 9), "limiting upper bound")
        print(f"L={L}, fraction of unconstrained ceiling={float(ratio):.9f}")


def main():
    alpha, entropy, rate = check_stars(8, 2, 6)
    require(alpha == Fraction(1, 7) and rate == Fraction(1, 196), "worked example")
    require(entropy < log2(7) < log2(14), "unmerged entropy control")
    require(check_stars(6, 3, 2)[2] == Fraction(1, 10), "larger intersection")
    # Keep every one-site probability at 1/16 across the onset.
    for delta in (15, 16, 17):
        a, h, r = check_stars(delta, 2, 32 - delta)
        require(a == Fraction(1, 16), "marginal drift")
        if delta == 17:
            require(r == Fraction(1, 2176) and 3 < h < 3.18, "onset witness")
        else:
            require(r == 0, "nonpositive onset control")
    check_budget()


if __name__ == "__main__":
    main()
