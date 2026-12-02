# Replay receipt (0.1.0-candidate)

Release replay by the Evidence Press publication agent, 2 December 2026, from fresh copies of `code/` (the copy
directory was the working directory), on macOS (Apple silicon), using a uv-managed interpreter with pinned packages:
`uv run --no-project --python 3.12 --with mpmath==1.3.0 --with numpy==2.3.5 --with scipy==1.16.3 python3 -I -B -O ...`.
The same selection, in the same directory, printed "interpreter 3.12.11 CPython darwin arm64" and
"mpmath 1.3.0 numpy 2.3.5 scipy 1.16.3".

| Run | Result |
|---|---|
| `code/verify_spectral_witness.py` | exit 0; output byte-identical to `results/verify_spectral_witness.txt` |
| `code/gauss_bounds.py` | exit 0; output byte-identical to `results/gauss_bounds.txt` |
| `code/airy_scale.py --output results/airy_scale.json` | exit 0 in 464 s; last line "airy_scale: ALL CHECKS PASSED (numerical, not certified)"; `airy_scale.txt` and `airy_scale.json` byte-identical to the shipped files (and therefore within the declared tolerances) |
| Negative control | `gauss_bounds.py` with the proved bound `6.98` replaced by `6.97` (true constant 6.97982...): exit 1, "CHECK FAILED: gauss_bounds.py:47" |

Comparator controls (`tools/compare_outputs.py` on the shipped results): rejects the first mixed witness changed from
-152685/524288 to -152685/524289, the two-node bound changed in its last digit (1.29516940413473 to ...474), F_P_1
changed by 2e-8 (tolerance 1e-8), the Cantelli piece on [0,100] changed by 3e-4 (tolerance 1e-4), a text file whose pass
line was altered, and the output of the negative control; accepts F_P_1 changed by 1e-10 and an added interpreter line.
Every rejected perturbation exceeds the tolerance that applies to it.

Comparison policy: `verify_spectral_witness.txt` and `gauss_bounds.txt` (exact rationals and pinned mpmath) are compared
exactly, interpreter/environment lines excluded (the scripts print none). The `airy_scale` values are float diagnostics
whose last digits may differ between platforms; they are compared within the tolerances the script declares: 1e-8 for
F_q(1), 1e-4 for the two-point integral pieces, 1e-8 for the integral of 1/(1+lambda). Continuous integration
(`.github/workflows/replay.yml`) reruns all three scripts under `python -O` on Linux with Python 3.12 and the pinned
packages, compares under this policy, and repeats the negative controls.

Changes after the approved candidate: only the DOI line under the author name in `manuscript.tex`. The PDF was rebuilt
in a new empty directory with pdflatex three times under `-halt-on-error` (no errors, no undefined control sequences or
references, no overfull boxes; 15 pages as before); its text differs from the approved PDF only by the DOI line. An
identical build of the unmodified approved source, also under `-halt-on-error`, was clean and its text identical to the
approved PDF. `code/`, `results/` and `requirements.txt` are byte-identical to the approved candidate.
