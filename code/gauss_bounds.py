"""One- and two-node moment bounds for the Airy quenched free energy.

mpmath >= 1.3; parameters use Z(b)=sum exp(b*a_i). Connected inputs are
Okuyama and Sakai, equations (6.9)--(6.12), t0=t1=0, gs=sqrt(2).
"""
import mpmath as mp

def check(condition, label):
    """Explicit check that also runs under python -O (no assert)."""
    if not condition:
        print("CHECK FAILED:", label)
        raise SystemExit(1)



def bounds(b):
    def mean(t):
        return mp.exp(t**3 / 12) / (2 * mp.sqrt(mp.pi) * t**mp.mpf('1.5'))

    m1 = mean(b)
    variance = mean(2*b) * mp.erf(mp.sqrt(b**3 / 2))
    h = mp.sqrt(3*b**3)
    a = 1 / mp.sqrt(3)
    owen = mp.quad(lambda v: mp.exp(-h**2*(1+v**2)/2)/(1+v**2), [0, a]) / (2*mp.pi)
    third_cumulant = mean(3*b) * (1-12*owen)
    m2 = m1**2 + variance
    m3 = m1**3 + 3*m1*variance + third_cumulant
    node_sum = (m3-m1*m2)/variance
    node_product = m1*node_sum - m2
    gap = mp.sqrt(node_sum**2-4*node_product)
    lo, hi = 2*node_product/(node_sum+gap), (node_sum+gap)/2
    w = (hi-m1)/(hi-lo)
    check(0 < lo < hi and 0 < w < 1, "gauss_bounds.py:26")
    for j, m in enumerate([1, m1, m2, m3]):
        check(mp.almosteq(w*lo**j + (1-w)*hi**j, m, rel_eps=mp.mpf('1e-35')), "gauss_bounds.py:28")
    f1 = -mp.log(m1)/b
    f2 = -(w*mp.log(lo)+(1-w)*mp.log(hi))/b
    check(f1 < f2, "gauss_bounds.py:31")
    return (f1, f2)


if __name__ == '__main__':
    for b in [mp.mpf('0.5'), mp.mpf(1), mp.mpf(2)]:
        with mp.workdps(70):
            pair = bounds(b)
        with mp.workdps(100):
            repeat = bounds(b)
            check(all(abs(x-y)<mp.mpf('1e-50') for x,y in zip(pair,repeat)), "gauss_bounds.py:41")
            print('b =', b, ' lower bounds (1 node, 2 nodes):', *[mp.nstr(x,16) for x in repeat])

    with mp.workdps(55):
        c = 2/(3*mp.pi)
        two_boundary_upper = 1 + 4*mp.pi/(3*mp.sqrt(3))*(1-c/3)**(-mp.mpf(1)/3)*c**(-mp.mpf(2)/3) - 1/(1+c/15)
        check(two_boundary_upper < mp.mpf('6.98'), "gauss_bounds.py:47")
        for x in (mp.mpf(1), mp.mpf(3), mp.mpf(9)):
            f = mp.airyai(-x)
            fp = -mp.airyai(-x, 1)
            lam = (2*x*(fp**2+x*f**2)+f*fp)/3
            # The count mean also equals the integral of (a+x)*Ai(a)^2.
            integrated = mp.quad(lambda a: (a+x)*mp.airyai(a)**2, [-x, 0, 3, 10, mp.inf])
            check(abs(lam-integrated) < mp.mpf('1e-45'), "gauss_bounds.py:54")
            check(lam >= c*(x**mp.mpf('1.5')-mp.mpf(1)/3), "gauss_bounds.py:55")
        print('Two-continuum-boundary upper estimate:', mp.nstr(two_boundary_upper, 18))
        print('Airy count-mean identity checked at x = 1, 3, 9.')
