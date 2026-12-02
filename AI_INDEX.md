# AI index: What integer replicas determine at the Airy edge of JT gravity (v0.1.0-candidate)

Machine-oriented map of claims, evidence and limits. Human readers should start with [README.md](README.md) ("What
this is about") and the paper [manuscript.pdf](manuscript.pdf) (source [manuscript.tex](manuscript.tex); Section 1
states the question, why it matters, what was known, what is new, what the results do not say, and a roadmap;
Section 8 gives consequences, limits and open problems; the AI-use statement is at the end of Section 8).
DOI 10.5281/zenodo.24747834 (concept 10.5281/zenodo.24747833).
Status: unrefereed candidate; internal AI-assisted review, an AI-assisted adversarial review, a lead proof audit and
computational checks only.

## Notation

Airy point process a_1 > a_2 > ... (Dyson index 2) with Airy kernel K; law P. Z(t) = sum_i exp(t a_i) is the partition
function at inverse temperature t (energies E_i = -a_i, edge units; x = 2^(1/3) b in the normalisation of
Janssen-Mirbabayi-Zograf (JMZ), JHEP 2021, Eq. (3.5)). Quenched free energy F_q(b) = -E log Z(b) / b. Amplitudes
M_n(t_1, ..., t_n) = E prod_j Z(t_j). A spectral law is a law of simple, locally finite configurations bounded above
with Z(t) finite for all t > 0. Lattice amplitudes: all lengths in bN. Q_r = spectral laws whose first r factorial
moment measures equal those of P. I(t) = exp(t^3/12) / (2 sqrt(pi) t^(3/2)).

## Claims and where they are proved

| ID | Claim | Location | Status / evidence |
|---|---|---|---|
| MAIN | For every b > 0 and r >= 0 there is an affine family P_theta (-1 <= theta <= 1), P_0 = P, 1/2 <= dP_theta/dP <= 3/2, with (i) every lattice amplitude (hence every integer moment of Z(b)) independent of theta; (ii) factorial moment measures of orders 1..r independent of theta; (iii) Laplace transforms of Z(b) strictly ordered with sign (-1)^r, so quenched free energies differ (difference of sign (-1)^r) and E Z(b)^s differs at every non-integer real s; (iv) E[Z(sb) Z(b)^r] varies strictly with theta for each positive non-integer s | Theorem 1 (Sections 2-5) | written proof; `verify_spectral_witness.py` checks finite analogues: exact lattice vanishing, first mixed witness for r = 0..3 equal to the predicted r! prod delta_j structure, column signs (-1)^(r+1) of the log differences with truncation bound 6.88e-24 |
| INT | Integrability: int e^(tx) K(x,x) dx = I(t); amplitude bounds by set partitions; all real moments of Z(b) finite; E log Z is the s-derivative at 0 | Lemma 2 | written proof; `gauss_bounds.py` uses I(t) as the mean |
| GIBBS | Conditional density of the top k = r+1 levels bounded below by c exp(-C a_1^2) on a region with a_1 >= A, a_j in bands | Lemma 3 | written proof using the Corwin-Hammond Brownian Gibbs property |
| EULER | Signed measure on a geometric ladder with Euler q-product weights annihilates exp(n b a) for n = 0, 1, 2, ... and only those t >= 0; its Laplace-type transform L_x(u) > 0 | Section 4, Lemma 4 | written proof (Euler identity as used by Ostrovska-Turan; positivity via Bertoin-Biane-Yor Thm 1.1); exact rational check of the finite identity (eq. partial) at q = 1/2, N = 5 ("Exact polynomial, residues, moment degrees 0..4: PASS") |
| DOM | Support and domination of the perturbation inside the region of Lemma 3 | Lemma 5 | written proof |
| RANGE | Over laws of Z(b) alone with the Airy integer moments, the finite values of -E log Z / b fill exactly [F_*(b), infinity); F_* is a limit of computable Gauss bounds from below, attained by the Friedrichs (N-extremal) solution | Corollary 8 | written proof citing Jablonski-Jung-Stochel Thm 2.2.1, Berg Thms 3.4-3.5, van Doorn Sec. 2.3; numbers at b = 1: Jensen bound 1.182178790151312, two-node Gauss bound 1.29516940413473 (`results/gauss_bounds.txt`) |
| CONT | Amplitudes of all orders at independently varying lengths in an interval determine the Airy law among spectral laws | Proposition 9 | written proof (counts via mixed Laplace transforms; Gorin-Nicoletti characterisation) |
| THREE | Among Hermitian determinantal processes, agreement of M_1, M_2, M_3 determines P; for real symmetric real-analytic kernels M_1, M_2 suffice | Proposition 10 | written proof (triangle/cycle argument; finite antecedent Urschel et al. Prop. 1) |
| WIDTH | For r >= 2, E_Q |log Z(b)| finite on Q_r; W_r = sup over Q_r of |E_Q log Z(b) - E_P log Z(b)| satisfies 0 < W_r and limsup log W_r / (r log r) <= -1/2 | Proposition 11 | written proof (Bonferroni bracket, Bernoulli representation of counts, Stirling) |
| TWO | Every Q in Q_2 has F_q,Q(b) < 6.98 for every b > 0 | Proposition 12 | written proof; constant 6.97982393510927639 and the identity 3 lambda = 2xE + f f' checked in `gauss_bounds.py` |
| KPZ | The laws P_theta preserve every integer moment of the exponentially marked sum W (identified by Borodin-Gorin Thm 2.1 with the narrow-wedge stochastic heat equation at T = 2b^3) but change E log W | Section 8 | written argument |

Numerical only (not claimed as proved; `code/airy_scale.py`, `results/airy_scale.json`, "certified": false):
Airy F_q(1) = 1.5443925603 (two discretisations agree to 1e-10); the two-point integral with the exact Airy count
variance about 2.16 (2.156223 on [0,100] + 0.000463 on [100,200] + estimated remainder 0.000179 = 2.1569); the integral
of 1/(1 + lambda) about 6.797295991.

## Limits

- The alternative spectral laws are mathematical constructions, not derived from any gravitational action; the size
  of their free-energy shift is not quantified (Remark 6; open problem 1).
- The half-line of Corollary 8 is over laws of the single variable Z(b), not over spectral laws.
- A specified Airy ensemble has one quenched free energy; the gravitational amplitudes at all lengths determine it.
- Unitary (beta = 2) Airy edge only; beta = 1, 4 open. Whether two boundaries suffice among Hermitian determinantal
  processes is open. The sharper two-point value about 2.16 is numerical.
- Assurance: Claude review panel in five roles (one combined agent), AI-assisted adversarial review of the original
  and audit of the revision by Codex (gpt-6-astra), one revision round with a bounded extension attempt, lead proof
  audit, clean replay with a negative control. Not peer review, independent reproduction or formal verification.

## Replay

From the package root with Python 3.12 and the pinned packages (`requirements.txt`), each under `python3 -I -B -O`:
`code/verify_spectral_witness.py` (about 1 minute), `code/gauss_bounds.py` (seconds), `code/airy_scale.py --output
<file>` (about 7.5 minutes). Compare with `tools/compare_outputs.py` (exact for the first two; declared tolerances
1e-8, 1e-4, 1e-8 for the scale values). Details: [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt).

## Credits

Janssen-Mirbabayi-Zograf for the question; Borodin-Gorin for the earlier indeterminacy remark and the KPZ identity;
Gorin-Nicoletti for the continuum characterisation; Ostrovska-Turan and Bertoin-Biane-Yor for the signed weights and
positivity identity; Corwin-Hammond for the Brownian Gibbs property; Berg, Jablonski-Jung-Stochel and van Doorn for
extremal moment theory; Urschel et al. for finite cycle reconstruction; Saad-Shenker-Stanford for the matrix-integral
dual; Okuyama-Sakai for the connected correlators. Full list: [refs.bib](refs.bib), [PRIOR_ART.md](PRIOR_ART.md).
