# SPDX-License-Identifier: MIT
"""Exact arithmetic and finite regression tests for the working paper.

Run with Python 3.10 or later. No third-party dependencies or network access.
The finite tests do not establish the theorems for unbounded primes.
"""

from argparse import ArgumentParser
from csv import DictWriter
from fractions import Fraction as F
from functools import lru_cache
from io import StringIO
from itertools import combinations
from math import comb, isqrt
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def check(condition, *context):
    if not condition:
        raise AssertionError(context)


def trace_comparisons():
    c, alpha = F(103, 100), F(197, 200)
    check(1 <= c * c <= F(3, 2) and 0 < alpha < 1)
    t, u = F("0.928"), F("0.302")
    trace, remainder, cubic = c**2 * (c**2 - F(1, 4)), c**2 - alpha**2, alpha**3 - u**3
    check(trace == F("0.86028381"))
    check(remainder == F("0.090675"))
    check(cubic == F("0.928128017"))
    margins = {"trace": t**2 - trace, "remainder": u**2 - remainder, "cubic": cubic - t}
    rows = []
    for name, margin in margins.items():
        check(margin > 0, name)
        rows.append(dict(comparison=name, numerator=margin.numerator, denominator=margin.denominator))
    check((1 + alpha) / (1 - alpha) == F(397, 3))
    # Eliminate the two radicals independently of the decimal cutoffs.
    # For X = alpha^3, Y = (c^2-alpha^2)^3 and Z = c^2(c^2-1/4),
    # X > sqrt(Y) + sqrt(Z) iff X^2-Y-Z > 0 and its square > 4YZ.
    x, y, z = alpha**3, (c**2 - alpha**2)**3, c**2 * (c**2 - F(1, 4))
    check(x > 0 and y >= 0 and z >= 0)
    check(x*x-y-z > 0 and (x*x-y-z)**2 > 4*y*z)
    print("Exact trace criterion and squared condition number passed.")
    return rows


def signs(p):
    residues = {i*i % p for i in range(1, p)}
    return [0] + [1 if x in residues else -1 for x in range(1, p)]


def counts(p):
    chi, d = signs(p), (p-1)//2
    rows = []
    for m in range(1, d+2):
        sets = eligible = local = 0
        minimum = m*m
        for pts in combinations(range(p), m):
            bad = [sum(chi[x-y] < 0 for y in pts) for x in pts]
            e = sum(bad)
            sets += 1
            minimum = min(minimum, e)
            if 2*e <= m*m:
                check(max(0, m*(m-1)-d)**2 <= 4*e*(m*m-e), "near-clique", p, pts)
                eligible += 1
            # Test every admissible dimension, even when the density bound is unused.
            for r in range(1, m+1):
                total = sum((r-b)*(m-r-b) for b in bad if b < min(r, m-r))
                check(total <= r*(d-r+1), "local degree", p, pts, r)
                local += 1
        check(sets == comb(p, m) and local == m*sets, "unsigned coverage", p, m)
        rows.append(dict(p=p, m=m, sets=sets, eligible=eligible, min_ordered_missing=minimum,
                         local_checks=local))
    checked = sum(row["eligible"] for row in rows)
    print(f"p={p}: {checked} eligible near-clique sets. All local degree tests passed.")
    return rows


def directions(p):
    # The direction inequality is independent of the choice of sign class.
    rows = []
    for m in range(2, isqrt(p-1)+1):
        length = m*(m-1)
        tests = [0] * (length//2)
        minimum = [None] * (length//2)
        for pts in combinations(range(p), m):
            deficits = [m*m - len({(a-u*b) % p for a in pts for b in pts})
                        for u in range(p)]
            for k in range(length//2):
                left = sum(max(0, k+1-j) for j in deficits)
                slack = (k+1)*(p-length+k-1) - left
                check(slack >= 0, "projection", p, pts, k)
                tests[k] += 1
                if minimum[k] is None or slack < minimum[k]:
                    minimum[k] = slack
        for k, count in enumerate(tests):
            check(count == comb(p, m), "direction coverage", p, m, k)
            rows.append(dict(p=p, m=m, k=k, sets=count, min_slack=minimum[k]))
    print(f"p={p}: {sum(row['sets'] for row in rows)} direction tests passed.")
    return rows


def signed_flat(p, max_size):
    chi, d = signs(p), (p-1)//2
    rows = []
    for m in range(2, min(max_size, d+1)+1):
        tested = local = maximum = 0
        # Translation, then simultaneous sign reversal, preserves all disagreements.
        for tail in combinations(range(1, p), m-1):
            pts = (0,) + tail
            # Updating one sign at a time avoids recomputing the sum over all pairs.
            s = [1]*m
            edges = [[chi[x-y] for y in pts] for x in pts]
            val = sum(map(sum, edges))
            for n in range(1 << (m-1)):
                if n:
                    i = (n & -n).bit_length()
                    val -= 4*s[i]*sum(a*b for a, b in zip(s, edges[i]))
                    s[i] *= -1
                # Count signed disagreements directly, before changing orientation.
                bad = [sum(x*y*z == -1 for y, z in zip(s, row))
                       for x, row in zip(s, edges)]
                check(val == m*(m-1)-2*sum(bad), "sign update", p, pts, s)
                for r in range(1, m):
                    lhs = sum(max(0, r-b)*max(0, m-1-r-b) for b in bad)
                    check(lhs <= r*(d+m-2*r), "signed local degree", p, pts, s, r)
                    local += 1
                # A nonsquare dilation chooses the nonnegative orientation.
                err = (m*(m-1)-abs(val))//2
                check(max(0, m*m-d-3*m)**2 <= 4*err*(m*m-err), "signed", p, pts, s)
                tested += 1
                maximum = max(maximum, abs(val))
        check(tested == comb(p-1, m-1)*2**(m-1) and local == tested*(m-1),
              "signed coverage", p, m)
        rows.append(dict(p=p, m=m, configurations=tested, local_checks=local, max_abs_sum=maximum))
    tested = sum(row["configurations"] for row in rows)
    local = sum(row["local_checks"] for row in rows)
    print(f"p={p}: {tested} signed examples and {local} local inequalities passed.")
    return rows


@lru_cache(maxsize=None)
def frame_norm(p, matrix):
    # With M the unscaled Gram deviation, test 197^2 p I - 200^2 M^2 > 0.
    # Fraction-free symmetric elimination computes successive leading minors.
    n = len(matrix)
    a = [[197**2*p*int(i == j) - 200**2*sum(x*y for x, y in zip(row, col))
          for j, col in enumerate(matrix)] for i, row in enumerate(matrix)]
    prev = 1
    for k in range(n):
        pivot = a[k][k]
        check(pivot > 0, "nonpositive pivot", p, matrix, k)
        for i in range(k+1, n):
            for j in range(k+1, n):
                a[i][j], rem = divmod(pivot*a[i][j]-a[i][k]*a[k][j], prev)
                check(rem == 0, "nonintegral elimination step", p, k)
        prev = pivot


def frame(p):
    chi = signs(p)
    # The index p denotes the extra column at infinity. Check every possible
    # inversion centre on the whole complement, including that extra column.
    for sigma in (1, -1):
        full = [[sigma*chi[i-j] if max(i, j) < p else int(i != j)
                 for j in range(p+1)] for i in range(p+1)]
        for a in range(p):
            js = [j for j in range(p+1) if j != a]
            inv = {j: pow(j-a, -1, p) if j < p else 0 for j in js}
            b = {j: chi[j-a] if j < p else sigma for j in js}
            check(len(set(inv.values())) == p)
            for i in js:
                for j in js:
                    check(full[i][j] == sigma*b[i]*b[j]*chi[inv[i]-inv[j]],
                          "inversion", p, a, i, j)
    # Either Gauss sign gives the same submatrix norms by diagonal conjugacy
    # and global negation. Smaller sizes follow by principal compression.
    k = isqrt(10609*p//10000)
    total = extra = 0
    for sub in combinations(range(p+1), k):
        block = tuple(tuple(full[i][j] for j in sub) for i in sub)
        frame_norm(p, block)
        total += 1
        extra += int(sub[-1] == p)
    check(total == comb(p+1, k) and extra == comb(p, k-1), "frame coverage", p, k)
    print(f"p={p}: both inversion signs and {total} full-frame blocks of order {k} passed.")
    return dict(p=p, k=k, subsets=total, with_extra=extra, without_extra=total-extra)


def tables():
    trace = trace_comparisons()
    unsigned, projection = [], []
    for prime in (5, 13, 17):
        unsigned.extend(counts(prime))
        projection.extend(directions(prime))
    signed = signed_flat(13, 7) + signed_flat(17, 5)
    blocks = [frame(prime) for prime in (5, 13, 17, 29)]
    return {"trace.csv": trace, "near-cliques.csv": unsigned, "directions.csv": projection,
            "signed.csv": signed, "frame.csv": blocks}


def csv_bytes(rows):
    buffer = StringIO()
    writer = DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue().encode("ascii")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--write-data", action="store_true",
                        help="Regenerate the CSV files instead of comparing them.")
    args = parser.parse_args()
    outputs = tables()
    if args.write_data:
        DATA.mkdir(exist_ok=True)
    for name, rows in outputs.items():
        path = DATA / name
        content = csv_bytes(rows)
        if args.write_data:
            path.write_bytes(content)
        elif not path.is_file() or path.read_bytes() != content:
            raise SystemExit(f"Missing or changed data/{name}. Inspect the diff before running make data.")
    action = "Wrote" if args.write_data else "Verified"
    print(f"{action} {len(outputs)} CSV files in data/.")


if __name__ == "__main__":
    main()
