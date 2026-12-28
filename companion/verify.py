"""Exact checks for the three-qubit construction. Python 3.10+, standard library.

Compute in Z[sqrt(3),i] with one common denominator. Entries of each
density matrix and its Pauli expectations are scaled by 24. A Bell
probability has denominator 8*24**2. No random samples or tolerances.
"""

from itertools import product
from math import comb
from typing import NamedTuple


class C(NamedTuple):
    """a + b sqrt(3) + i (c + d sqrt(3))."""
    a: int = 0
    b: int = 0
    c: int = 0
    d: int = 0

    def __add__(self, other):
        return C(*(x + y for x, y in zip(self, other)))

    def __neg__(self):
        return C(*(-x for x in self))

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        a, b, c, d = self
        e, f, g, h = other
        return C(a*e + 3*b*f - c*g - 3*d*h, a*f + b*e - c*h - d*g,
                 a*g + 3*b*h + c*e + 3*d*f, a*h + b*g + c*f + d*e)

    def conjugate(self):
        return C(self.a, self.b, -self.c, -self.d)


ZERO, ONE, I = C(), C(1), C(c=1)
INDICES = range(8)
FLAGS = range(4)


def require(condition, label):
    if not condition:
        raise ValueError(label)


def inputs():
    # Order: |flag1, flag2, data>. The diagonal entries are 12a or 12b.
    s = [[ZERO for _ in INDICES] for _ in INDICES]
    for j in FLAGS:
        w = C(6, -2) if j < 3 else C(-6, 6)
        u = 2*j
        s[u][u] = s[u+1][u+1] = w
        s[u][u+1] = w if j < 3 else -I*w  # X+ or Y+
        s[u+1][u] = s[u][u+1].conjugate()
    r = [row[:] for row in s]
    # Subtract 6 (3a X + b Y) within each block, before any gates.
    delta = C(9, -3, 3, -3)
    for u in range(0, 8, 2):
        r[u][u+1] = r[u][u+1] - delta
        r[u+1][u] = r[u+1][u] - delta.conjugate()
    return s, r


def verify_blocks(m):
    require(sum((m[u][u] for u in INDICES), ZERO) == C(24), "unit trace")
    for x, y in product(INDICES, repeat=2):
        require(m[x][y] == m[y][x].conjugate(), "Hermiticity")
        if x//2 != y//2:
            require(m[x][y] == ZERO, "flag coherences")
    for j in FLAGS:
        u = 2*j
        w = C(6, -2) if j < 3 else C(-6, 6)  # both positive, 1 < sqrt(3) < 2
        require(m[u][u] == m[u+1][u+1] == w, "diagonals")
        require(m[u][u+1]*m[u+1][u] == w*w, "zero determinant")


def encode(m):
    # Two CNOTs, each controlled by the least significant bit. Self-inverse.
    p = [x ^ 6 if x & 1 else x for x in INDICES]
    return [[m[x][y] for y in p] for x in p]


def expectations(m):
    out = {}
    for word in product("IXYZ", repeat=3):
        value = ZERO
        for x in INDICES:
            y, phase = x, ONE
            for label, bit in zip(word, (4, 2, 1)):
                if label in "XY":
                    y ^= bit
                if label == "Y":
                    phase = phase*I
                if label in "YZ" and x & bit:
                    phase = -phase
            # P|x> = phase |y>, so Tr(m P) sums m[x,y] times phase.
            value = value + m[x][y]*phase
        require(value == value.conjugate(), "real trace")
        out["".join(word)] = value
    return out


def sign_test(s, r, xword, yword):
    left, right = expectations(s), expectations(r)
    changed = {}
    for word, x in left.items():
        y = right[word]
        require(x == y or x == -y, f"magnitude at {word}")
        if x != y:
            changed[word] = x
    require(changed == {xword: C(36, -12), yword: C(-12, 12)}, "reversals")


def reductions(m):
    # Sum matrix elements over identical discarded bits.
    for mask in range(1, 7):
        keep = [x for x in INDICES if x & mask == x]
        drop = [x for x in INDICES if x & mask == 0]
        yield [sum((m[x | z][y | z] for z in drop), ZERO)
               for x, y in product(keep, repeat=2)]


def bell(m):
    # Contract m tensor m directly against each product Bell vector
    # sum_x (-1)^(x dot z) |x, x xor t> / sqrt(8).
    for t, z in product(INDICES, repeat=2):
        value = ZERO
        for x, y in product(INDICES, repeat=2):
            term = m[x][y]*m[x ^ t][y ^ t]
            odd = ((x ^ y) & z).bit_count() % 2
            value = value - term if odd else value + term
        yield value


def decode(r):
    m = encode(r)
    verify_blocks(m)
    for j in FLAGS:
        u = 2*j
        # Positive quarter-turn on flag 11, then Z on every branch.
        off = m[u][u+1]*(-I if j == 3 else ONE)
        off = -off
        require(C(2)*off == m[u][u]*C(1, 0, 0, -1), f"target on flag {j}")


def sign(x):
    """Sign of a + b sqrt(3) by comparing squared absolute terms."""
    a, b, c, d = x
    require(c == d == 0, "real number required")
    if a*b >= 0:
        return (a+b > 0) - (a+b < 0)
    return 1 if (a > 0) == (a*a > 3*b*b) else -1


def rounded_tail(n, k, numerator, expected):
    """Prove the printed eight-place rounding with two exact inequalities."""
    def powers(base):
        values = [ONE]
        for _ in range(n):
            values.append(values[-1]*base)
        return values

    p, q = powers(numerator), powers(C(8)-numerator)
    tail = sum((C(comb(n, j))*p[j]*q[n-j] for j in range(k, n+1)), ZERO)
    err = C(10**8)*tail - C(expected * 8**n)
    require(sign(C(8**n) - C(2)*err) == 1, "upper rounding bound")
    require(sign(C(8**n) + C(2)*err) == 1, "lower rounding bound")
    return f"0.{expected:08d}"


def main():
    s0, r0 = inputs()
    for state in (s0, r0):
        verify_blocks(state)
    sign_test(s0, r0, "IIX", "IIY")
    print("PASS  Both spectra (b,a,a,a,0,0,0,0). Only IIX and IIY reverse.")
    s, r = encode(s0), encode(r0)
    sign_test(s, r, "XXX", "XXY")
    require(list(reductions(s)) == list(reductions(r)), "proper marginals")
    print("PASS  64 encoded traces. Only XXX and XXY reverse. Six marginals agree.")
    decode(r)
    print("PASS  All four corrected branches have Bloch vector (1/2,sqrt(3)/2,0).")
    p = list(bell(s))
    require(p == list(bell(r)) and sum(p, ZERO) == C(8*24**2), "Bell law")
    print("PASS  All 64 product Bell probabilities agree and sum to one.")
    for n, k, null, power in [(256, 209, 719718, 88071309),
                              (330, 266, 965499, 96424559)]:
        left = rounded_tail(n, k, C(6), null)
        right = rounded_tail(n, k, C(5, 1), power)
        print(f"PASS  At least {k} of {n}: free tail {left}, power {right}.")


if __name__ == "__main__":
    main()
