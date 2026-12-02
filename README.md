# What integer replicas determine at the Airy edge of JT gravity

**Equal-length and lattice replica amplitudes do not fix the quenched free energy; continuum amplitudes do**
(version 0.1.0-candidate)

DOI [10.5281/zenodo.24747834](https://doi.org/10.5281/zenodo.24747834) (all versions:
[10.5281/zenodo.24747833](https://doi.org/10.5281/zenodo.24747833)). Release page:
https://evidencepress.org/releases/airy-edge-replica-moments/ . Author: Anonymous. Text CC0-1.0, code MIT (see
[LICENSE.md](LICENSE.md)).

Status: **unrefereed research candidate**. Assurance is internal AI-assisted review, an AI-assisted adversarial
review and computational checks only, not external peer review (see [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md)).

## What this is about

In statistical physics the free energy of a disordered system is the average of the logarithm of its partition
function Z. Averages of powers, Z^2, Z^3, ..., are much easier to compute, so physicists use the *replica trick*:
compute the integer powers, continue to zero, and read off the logarithm. Taken on its own, that recipe is justified
only if the integer powers pin down the whole random variable. Whether they do is a classical question, the
Stieltjes moment problem.

In Jackiw-Teitelboim (JT) gravity, a two-dimensional model of black holes, spacetimes with several boundaries compute
exactly these averages for a random-matrix "dual". At very low temperature (the "Airy edge") all of them are known
exactly. Janssen, Mirbabayi and Zograf asked whether, there, the integer powers determine the law of Z. The moments grow
so fast that the standard test for uniqueness (Carleman's condition) fails, and the question was left open.

In one line: **integer replicas lose information; continuous boundary lengths restore it.**

## What is shown

- **Integer replicas do not fix the answer** (Theorem 1). For every inverse temperature b and every finite order r
  there are other random spectra, each with density between 1/2 and 3/2 relative to the Airy ensemble, with exactly the
  same integer powers of Z(b), the same averages of all products of partition functions at whole-number multiples of b,
  and the same correlations of energy levels of orders 1 to r, but a different average logarithm. One amplitude with
  r+1 boundaries, one of them of length outside bN, tells them apart.
- **The range left by the powers at one temperature** (Corollary 8). Over all laws of the single random variable
  Z(b) with the Airy integer moments, the finite free energies fill exactly a half-line [F_*(b), infinity). Gauss
  quadrature gives computable lower bounds on its starting point: 1.18 (Jensen) and then 1.295 at b = 1.
- **What restores uniqueness** (Propositions 9-12). Amplitudes of all orders at a continuum of boundary lengths
  (which the gravitational path integral supplies) determine the Airy law. Among Hermitian determinantal processes,
  three boundaries suffice. Matching level correlations through order r confines the expected logarithm to a window of
  width at most exp[-(1/2 - o(1)) r log r]. Two-point correlations alone already give the explicit bound F_q < 6.98.

Idea of the proof. Resample the top few energy levels using the Brownian Gibbs property of the Airy line ensemble
(Corwin-Hammond), and add a carefully signed correction on an evenly spaced ladder of heights for the top level. Its
weights come from Euler's infinite product, which vanishes exactly at the whole-number powers, so every integer moment
cancels; an identity of Bertoin, Biane and Yor shows that the correction still has a definite sign on the logarithm.

Limits. The alternative spectra are mathematical constructions, not derived from any gravitational action; the size of
their free-energy shift is not quantified and may be tiny. The Airy ensemble itself has one definite free energy (about
1.544 at b = 1, a numerical value), and gravity's full set of boundary amplitudes does determine it. Results are for
the unitary (beta = 2) Airy edge only. A sharper two-point bound of about 2.16 is numerical, not proved.

Credits. Janssen-Mirbabayi-Zograf posed the question; Borodin-Gorin had remarked, without proof, that these moment
problems are indeterminate, and gave the KPZ identity; Gorin-Nicoletti characterised the Airy process by continuum
Laplace transforms; Ostrovska-Turan and Bertoin-Biane-Yor supplied the signed weights and the positivity identity;
Corwin-Hammond the Brownian Gibbs property; Berg, Jablonski-Jung-Stochel and van Doorn the extremal moment theory;
Urschel et al. finite cycle reconstruction. Full list: [refs.bib](refs.bib), [PRIOR_ART.md](PRIOR_ART.md).

## Contents

| Path | What it is |
|---|---|
| `manuscript.pdf`, `manuscript.tex` | The paper (15 pages; bibliography inline; AI-use statement at the end of Section 8) |
| `code/verify_spectral_witness.py` | Exact rational and mpmath checks of the finite identities, lattice vanishing, the first surviving mixed amplitude and the signs of the log differences |
| `code/gauss_bounds.py` | One- and two-node Gauss lower bounds (b = 0.5, 1, 2), the constant 6.9798... of Proposition 12, and the count-mean identity |
| `code/airy_scale.py` | Numerical scale values (Airy F_q(1), the exact-variance two-point integral, the integral of 1/(1+lambda)); not certified, not used in any proof |
| `results/` | Recorded outputs of the three scripts and the interpreter used |
| `requirements.txt` | Pinned dependencies (mpmath 1.3.0, numpy 2.3.5, scipy 1.16.3) |
| `tools/compare_outputs.py` | Output comparator (policy below) |
| `refs.bib` | The bibliography with unbroken DOIs |
| `AI_INDEX.md`, `RESEARCH_GATES.json`, `PRIOR_ART.md` | Machine-readable claim map, research-gate record, prior-art note |
| `REVIEW_SUMMARY.md`, `REPLAY_RECEIPT.md`, `ENVIRONMENT.txt` | Review summary, replay record, environment |
| `CITATION.cff`, `.zenodo.json`, `LICENSE.md`, `MANIFEST.sha256` | Citation, archive metadata, licences, SHA-256 sums |

## How to run the checks

From the package root, with uv (or any Python 3.12 with the pinned packages):

```sh
W() { uv run --no-project --python 3.12 --with mpmath==1.3.0 --with numpy==2.3.5 --with scipy==1.16.3 python3 -I -B -O "$@"; }
W code/verify_spectral_witness.py > new_witness.txt      # about 1 minute
W code/gauss_bounds.py > new_gauss.txt                   # seconds
W code/airy_scale.py --output new_scale.json > new_scale.txt   # about 7.5 minutes
python3 -I tools/compare_outputs.py exact results/verify_spectral_witness.txt new_witness.txt
python3 -I tools/compare_outputs.py exact results/gauss_bounds.txt new_gauss.txt
python3 -I tools/compare_outputs.py scale results/airy_scale.json new_scale.json results/airy_scale.txt new_scale.txt
```

Every script exits 0 and raises an explicit failure (no `assert`), so the checks also run under `python -O`.
Comparison policy: the exact-arithmetic and mpmath outputs (`verify_spectral_witness.txt`, `gauss_bounds.txt`) must
match character for character (interpreter lines excluded; the scripts print none). The `airy_scale` values are float
diagnostics whose last digits may differ between platforms; they are compared within the tolerances the script declares
(1e-8 for F_q(1), 1e-4 for the two-point integral pieces, 1e-8 for the integral of 1/(1+lambda)). Negative control:
tightening the bound 6.98 to 6.97 in `gauss_bounds.py` makes it exit 1 under `-O`.

The scripts test signs, indices and constants; the theorems for the infinite Airy process rest on the written proofs.

## Cite

Anonymous (2026). *What integer replicas determine at the Airy edge of JT gravity.* Version 0.1.0-candidate. Zenodo.
https://doi.org/10.5281/zenodo.24747834
