"""Numerical scale values quoted in the paragraph "Scale" of Section 6 (not certified, not used in any proof).

1. The Airy ensemble's own quenched free energy at b = 1,
       F_P(1) = -E log Z(1),  E log Z = int_R (exp(-e^v) - E exp(-e^v Z)) dv,
   with E exp(-u Z(b)) = det(I - (1 - exp(-u e^{b x})) K) computed by Gauss-Legendre
   Nystrom discretisation of the Airy kernel on [-L, M].
2. The two-point (Cantelli) integral of Proposition 12 with the exact Airy count variance,
       C = int_0^oo Var N_x / (Var N_x + lambda(x)^2) dx,
   where Var N_x = tr K_S - tr K_S^2 on S = [-x, oo) (Nystrom, S truncated at M = 12).
   It is evaluated on [0, 100] and [100, 200]; the remainder beyond x = 200 is estimated from the
   decay of the integrand (about x^-3 log x), using its computed values near x = 200.
3. The value of int_0^oo dx / (1 + lambda(x)) (the bound before the analytic estimate), using
   3 lambda(x) = 2x E + f f' with f(x) = Ai(-x), panels of width 2 up to a cutoff X and the
   two-term tail int_X^oo [1/(c x^1.5) - 1/(c x^1.5)^2] dx, c = 2/(3 pi); computed for X = 640
   and X = 1280 at 30 and 40 digits.

Each value is computed at two discretisation levels; the script exits 1 if they differ by more
than the declared tolerances (1e-8 for item 1, 1e-4 for item 2, 1e-8 for item 3), or if a value
leaves its quoted range. Floating-point results may differ in the last digits across platforms.

Run from the package root:  python3 code/airy_scale.py --output results/airy_scale.json
"""
import argparse
import json

import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import airy


def check(condition, label):
    """Explicit check that also runs under python -O (no assert)."""
    if not condition:
        print("CHECK FAILED:", label)
        raise SystemExit(1)


def nodes(a, b, n):
    t, w = leggauss(n)
    return 0.5 * (b - a) * t + 0.5 * (b + a), 0.5 * (b - a) * w


def kernel(x):
    ai, aip, _, _ = airy(x)
    X, Y = np.meshgrid(x, x, indexing="ij")
    num = np.outer(ai, aip) - np.outer(aip, ai)
    with np.errstate(divide="ignore", invalid="ignore"):
        K = num / (X - Y)
    K[np.diag_indices_from(K)] = aip**2 - x * ai**2
    return K


def laplace(u, b, x, w, K):
    phi = -np.expm1(-u * np.exp(b * x))
    s = np.sqrt(w * phi)
    sign, logdet = np.linalg.slogdet(np.eye(len(x)) - s[:, None] * K * s[None, :])
    value = sign * np.exp(logdet)
    # Deep in the left tail the determinant is ~exp(-c v^3) and rounding can flip its sign.
    check(value > -1e-12, "Fredholm determinant nonnegative up to rounding")
    return max(value, 0.0)


def quenched_free_energy(b, n, L=40.0, M=12.0, nv=300):
    x, w = nodes(-L, M, n)
    K = kernel(x)
    v, wv = nodes(-25.0, 25.0, nv)
    vals = np.array([np.exp(-np.exp(vi)) - laplace(np.exp(vi), b, x, w, K) for vi in v])
    return -float(np.sum(wv * vals)) / b


def count_variance(xx, n, M=12.0):
    t, w = nodes(-xx, M, n)
    s = np.sqrt(w)
    A = s[:, None] * kernel(t) * s[None, :]
    lam = float(np.trace(A))
    return lam - float(np.sum(A * A)), lam


def cantelli_piece(a, b, nx, n):
    xs, wx = nodes(a, b, nx)
    total = 0.0
    for xx, wi in zip(xs, wx):
        var, lam = count_variance(xx, n)
        total += wi * var / (var + lam**2)
    return total


def cantelli_tail(X, n):
    """Remainder beyond X from the integrand f(x) ~ a x^-3 log x fitted at X (numerical estimate)."""
    var, lam = count_variance(X, n)
    fX = var / (var + lam**2)
    a = fX * X**3 / np.log(X)
    # int_X^oo a log x / x^3 dx = a (2 log X + 1) / (4 X^2)
    return a * (np.log(X) * 2 + 1) / (X * X * 4)


def lambda_integral(cutoff, dps):
    with mp.workdps(dps):
        c = 2 / (3 * mp.pi)

        def lam(x):
            f = mp.airyai(-x)
            fp = -mp.airyai(-x, 1)
            return (x * (fp**2 + x * f**2) * 2 + f * fp) / 3

        pts = [mp.mpf(k) for k in range(0, cutoff + 1, 2)]
        body = mp.quad(lambda x: 1 / (1 + lam(x)), pts)
        X = mp.mpf(cutoff)
        tail = 2 / (c * mp.sqrt(X)) - mp.mpf("0.5") / (c * X) ** 2
        return body + tail


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default=None)
    args = ap.parse_args()

    f1 = quenched_free_energy(1.0, 300)
    f2 = quenched_free_energy(1.0, 400)
    check(abs(f1 - f2) < 1e-8, "F_P(1) stable under refinement")
    check(1.5443 < f2 < 1.5445, "F_P(1) in quoted range 1.54439")
    check(1.29516 < f2 < 6.98, "F_P(1) inside the proved window")
    print(f"Airy quenched free energy F_P(1) = {f2:.10f} (n=300: {f1:.10f})")

    p1a = cantelli_piece(0.0, 100.0, 300, 500)
    p1b = cantelli_piece(0.0, 100.0, 360, 650)
    p2a = cantelli_piece(100.0, 200.0, 40, 1800)
    p2b = cantelli_piece(100.0, 200.0, 50, 2200)
    tail = cantelli_tail(200.0, 2200)
    total = p1b + p2b + tail
    check(abs(p1a - p1b) < 1e-4 and abs(p2a - p2b) < 1e-4, "Cantelli pieces stable under refinement")
    check(0 < tail < 1e-3, "estimated remainder beyond 200 small")
    check(2.155 < total < 2.165, "Cantelli integral about 2.16")
    print(f"Cantelli integral with exact count variance: [0,100] = {p1b:.6f}, [100,200] = {p2b:.6f}, "
          f"estimated remainder beyond 200 = {tail:.6f}, total about {total:.4f}")

    e1 = lambda_integral(640, 30)
    e2 = lambda_integral(1280, 40)
    check(abs(e1 - e2) < mp.mpf("1e-8"), "lambda integral stable under cutoff and precision")
    check(6.79 < e2 < 6.81, "int 1/(1+lambda) about 6.80")
    print(f"int_0^oo dx/(1+lambda(x)) = {mp.nstr(e2, 10)} (cutoff 640, 30 digits: {mp.nstr(e1, 10)})")

    if args.output:
        with open(args.output, "w") as fh:
            json.dump({"F_P_1": round(f2, 10), "F_P_1_coarse": round(f1, 10),
                       "cantelli_0_100": round(p1b, 6), "cantelli_100_200": round(p2b, 6),
                       "cantelli_remainder_estimate_beyond_200": round(float(tail), 6),
                       "cantelli_total_estimate": round(float(total), 4),
                       "int_1_over_1_plus_lambda": mp.nstr(e2, 10),
                       "tolerances": {"F_P_1": 1e-8, "cantelli": 1e-4, "lambda_integral": 1e-8},
                       "certified": False}, fh, indent=2)
    print("airy_scale: ALL CHECKS PASSED (numerical, not certified)")


if __name__ == "__main__":
    main()
