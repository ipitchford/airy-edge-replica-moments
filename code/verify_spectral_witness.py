"""Exact algebra and convergent numerical checks for the Airy spectral perturbation.

Run with Python 3.10+ and mpmath 1.3.0: python verify_spectral_witness.py
All checks use a synthetic finite spectrum to test identities. The Airy
density domination in the manuscript is a probabilistic theorem, not a
simulation target. The elementary infinite-product error bound below
controls truncation. Working precision for numerical quadrature is checked
again at higher precision. The quadrature check is not an interval proof.

With b=log(2), positions are integer or shifted integer values in log-base-2
energy coordinates. Scaled position x=exp(b*a). We set the base value of
the top x to 16, give the r lower signed pairs exponents -2,-4,...,-2r,
and keep another point at exponent 0 fixed. Each lower high point moves up
by one unit. An observable at s*b therefore assigns x=2^a the value z^a,
where z=2^s. These choices permit rational tests of noninteger s.

The continuous perturbation averages translated or scaled copies of this
discrete signed measure with nonnegative compactly supported densities.
Every exact moment cancellation holds separately for each translation.
The signs of the off-lattice and log witnesses hold pointwise across
sufficiently small ordered supports with positive displacements, so
smoothing preserves strict inequality. The raw numbers below are for the
atomic version, not the smoothed or unconditional Airy measure.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod, factorial
import mpmath as mp

def check(condition, label):
    """Explicit check that also runs under python -O (no assert)."""
    if not condition:
        print("CHECK FAILED:", label)
        raise SystemExit(1)



def coefficients(n):
    """Coefficients of P_n(z) = product over k=0,...,n-1 of (1-z/2^k)."""
    p = [Q(1)]
    for k in range(n):
        q = Q(1, 2**k)
        p = [p[0], *(p[i] - q*p[i-1] for i in range(1, len(p))), -q*p[-1]]
    return p


def offsets(r):
    for bits in product((0, 1), repeat=r):
        yield (-1)**(r-sum(bits)), [(-2*i)+v for i,v in enumerate(bits, start=1)]


def mixed_observable(p, r, zs):
    """Sum of signed products of traces from a finite spectrum, in Q."""
    total = Q(0)
    for sign, lower_positions in offsets(r):
        for k, c in enumerate(p):
            spectrum = [4+k, 0, *lower_positions]
            value = prod(sum(z**a for a in spectrum) for z in zs)
            total += sign*c*value
    return total


def exact_checks(n=5):
    p = coefficients(n)
    xs = [Q(2)**k for k in range(n+1)]
    numerator = prod(x-1 for x in xs[1:])
    # These are the residues of numerator/product_j(t+x_j).
    for j, c in enumerate(p):
        check(c == numerator/prod(x-xs[j] for i,x in enumerate(xs) if i!=j), "verify_spectral_witness.py:62")
    for t in [Q(0), Q(1, 3), Q(2), Q(37)]:
        check(sum(c/(t+x) for c,x in zip(p,xs)) == numerator/prod(t+x for x in xs), "verify_spectral_witness.py:64")
    for m in range(n):
        check(sum(c*x**m for c,x in zip(p,xs)) == 0, "verify_spectral_witness.py:66")
    check(sum(c*x**n for c,x in zip(p,xs)) == (-1)**n * numerator, "verify_spectral_witness.py:67")
    print(f'Exact polynomial, residues, moment degrees 0..{n-1}: PASS')
    print(f'First unprotected scalar degree {n}: {(-1)**n*numerator}')
    off = Q(3,2)  # z=2^s with s=log_2(3/2), strictly between 0 and 1.
    for r in range(4):
        for length in range(r+1):
            for zs in product((off, Q(5,3), Q(2)), repeat=length):
                check(mixed_observable(p,r,zs) == 0, "verify_spectral_witness.py:74")
        for zs in [(Q(2),)*k for k in range(n)] + [(Q(2),Q(4)), (Q(2),Q(8))]:
            check(mixed_observable(p,r,zs) == 0, "verify_spectral_witness.py:76")
        surviving = mixed_observable(p,r,(off,)+(Q(2),)*r)
        # r boundary factors can be assigned to the lower signed pairs in r! ways.
        theory = (factorial(r)*off**4*sum(c*off**k for k,c in enumerate(p)) *
                  prod(Q(2)**(-2*i) for i in range(1,r+1)))
        check(surviving == theory and surviving < 0, "verify_spectral_witness.py:81")
        print(f'r={r}: exact continuum test grid, lattice checks PASS; first mixed witness {surviving}')


def real(q):
    return mp.mpf(q.numerator)/q.denominator


def log_sum(n,r):
    p = [real(q) for q in coefficients(n)]
    return mp.fsum(sign*mp.fsum(c*mp.log(16*mp.mpf(2)**k+1+
                         sum(mp.mpf(2)**a for a in positions)) for k,c in enumerate(p))
                   for sign,positions in offsets(r))


def resolved_integral(n,B):
    # F_n(B)=sum_k c_k log(B+2^k) = -integral_B^inf W_n(t)dt.
    # u=1/(1+t) maps that domain to a finite interval.
    nodes = [2**k for k in range(n+1)]
    C = prod(x-1 for x in nodes[1:])
    def integrand(u):
        return C*u**(n-1)/mp.fprod(1+(x-1)*u for x in nodes)
    return -mp.quad(integrand, [0,1/(1+B)])


def finite_difference_integral(n,r):
    # Constants log(16) cancel, so divide the background and increments by 16.
    return mp.fsum(sign*resolved_integral(n,(mp.mpf(1)+sum(mp.mpf(2)**a for a in positions))/16)
                   for sign,positions in offsets(r))


def numerical_checks():
    print('Signed log witness. Rows use finite product degree n; columns use lower differences r=0,1,2,3.')
    for n in [5,10,20,40,80]:
        vals = [log_sum(n,r) for r in range(4)]
        check(all((-1)**(r+1)*value>0 for r,value in enumerate(vals)), "verify_spectral_witness.py:116")
        print(str(n).rjust(2) + '  ' + '  '.join(mp.nstr(v,16) for v in vals))
    # Positive factors give 0 <= W_n-W_inf <= 2^-n(1+t)W_n(t).
    # For n>=2 W_n<=W_2; integral_0^inf(1+t)W_2 dt=(3/2)log(2).
    # Thus the infinite-product witness differs from each finite row by
    # at most 2^r * 2^-n * (3/2)log(2), independent of B>=0.
    bound = 8*mp.power(2,-80)*mp.mpf('1.5')*mp.log(2)
    print('Maximum analytic truncation bound at n=80, r<=3: '+mp.nstr(bound,6))
    previous = None
    for dps in (45,70):
        with mp.workdps(dps):
            integrals = [finite_difference_integral(12,r) for r in range(4)]
            check(all(abs(v-log_sum(12,r)) < mp.mpf('1e-35') for r,v in enumerate(integrals)), "verify_spectral_witness.py:128")
            if previous is not None:
                check(all(abs(v-w)<mp.mpf('1e-35') for v,w in zip(integrals,previous)), "verify_spectral_witness.py:130")
            previous=integrals
    print('Independent signed-resolvent quadrature at n=12: absolute agreement <1e-35, 45 and 70 decimal digits.')


if __name__ == '__main__':
    mp.mp.dps = 55
    print('Spectral witness verification. mpmath '+mp.__version__)
    exact_checks()
    numerical_checks()
