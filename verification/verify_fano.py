"""Exhaust the binary one-column-per-point rank inequality. Python 3, no dependencies."""

from collections import Counter
from itertools import combinations
from math import prod

LINES = sorted({(1 << (a - 1)) | (1 << (b - 1)) | (1 << ((a ^ b) - 1))
                for a, b in combinations(range(1, 8), 2)})
ALL = (1 << 7) - 1


def rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            pivot = v.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = v
                break
            v ^= basis[pivot]
    return len(basis)


def row_spaces(k):
    """One reduced row echelon basis per k-dimensional subspace of F_2^7."""
    for pivots in combinations(range(7), k):
        free = [(i, j) for i, p in enumerate(pivots)
                for j in range(p + 1, 7) if j not in pivots]
        for bits in range(1 << len(free)):
            rows = [1 << p for p in pivots]
            for t, (i, j) in enumerate(free):
                if (bits >> t) & 1:
                    rows[i] |= 1 << j
            yield rows


def entropy_certificate():
    """Compute coefficients from sets, without assuming the orbit arithmetic."""
    def label(s):
        if len(s) in (3, 4):
            triple = s if len(s) == 3 else set(range(1, 8)) - s
            a, b, c = triple
            line = a ^ b ^ c == 0
            if len(s) == 3:
                return "b" if line else "q"
            return "e" if line else "r"
        return {0: "zero", 1: "a", 2: "p", 5: "f", 6: "g", 7: "h"}[len(s)]

    terms = Counter(m=5, a=-5)
    for weight, left, right, rule in [
            (4, "1", "2", "SSA"), (3, "12", "13", "SSA"),
            (2, "124", "134", "SSA"), (1, "1234", "4567", "WM"),
            (3, "1234", "2345", "SSA"), (2, "12345", "12346", "SSA"),
            (1, "123456", "123457", "SSA")]:
        u, v = set(map(int, left)), set(map(int, right))
        lower = (u & v, u | v) if rule == "SSA" else (u - v, v - u)
        for s in (u, v):
            terms[label(s)] += weight
        for s in lower:
            terms[label(s)] -= weight
    del terms["zero"]
    assert {k: v for k, v in terms.items() if v} == dict(m=5, h=-1, b=-4, e=4)
    print("Weighted entropy difference is 5m - h - 4b + 4e.")


def paired_control():
    # At each point store two differences of incident line labels.
    pairs = []
    for p in range(7):
        a, b, c = [1 << i for i, line in enumerate(LINES) if line >> p & 1]
        pairs.append((a ^ b, a ^ c))

    def image(first, second):
        return rank(pairs[p][j] for p in range(7) for j, mask in enumerate((first, second))
                    if mask >> p & 1)

    assert all((image(l, l), image(ALL ^ l, ALL ^ l)) == (6, 5) for l in LINES)
    # Under independent masks the same fixed encoder can lose injectivity.
    assert any(image(l, t) < 6 for l in LINES for t in LINES)
    print("Shared lines give ranks 6 and 5. Mixed lines can spoil inversion.")


def negative_control():
    # Two columns per point. Treating these pairs as Pauli X,Z rows
    # would require commutation, which this local matrix lacks.
    pairs = [(109, 45), (151, 135), (250, 2), (9, 1),
             (36, 4), (134, 6), (240, 48)]

    def restricted(mask):
        return rank(x for i, pair in enumerate(pairs) if (mask >> i) & 1 for x in pair)

    assert all((restricted(l), restricted(ALL ^ l)) == (5, 8) for l in LINES)
    assert 3 * 5 < 2 * 8
    commutators = []
    for i in range(8):
        row = 0
        for x, z in pairs:
            if (x >> i) & 1:
                row ^= z
            if (z >> i) & 1:
                row ^= x
        commutators.append(row)
    assert rank(commutators) == 8


def main():
    assert len(LINES) == 7
    entropy_certificate()
    paired_control()
    print("rank  spaces  min sum(3 rank(line) - 2 rank(complement))")
    for k, expected in enumerate((0, 1, 0, 0, 1, 3, 4, 7)):
        count = 0
        minimum = 3 * 7 * 7
        for rows in row_spaces(k):
            count += 1
            gap = sum(3 * rank(r & line for r in rows)
                      - 2 * rank(r & (ALL ^ line) for r in rows) for line in LINES)
            minimum = min(minimum, gap)
        # Count k independent rows, then divide out changes of basis.
        assert count == (prod(128 - 2**i for i in range(k))
                         // prod(2**k - 2**i for i in range(k)))
        assert minimum == expected
        print(f"{k:4d}  {count:6d}  {minimum:3d}")
    negative_control()
    print("Two-column control violates the inequality and has commutator rank eight.")


if __name__ == "__main__":
    main()
