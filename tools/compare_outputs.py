# SPDX-License-Identifier: MIT
"""Compare regenerated outputs with the shipped ones in results/.

Policy (also stated in README.md, ENVIRONMENT.txt and REPLAY_RECEIPT.md):
- exact mode (results/verify_spectral_witness.txt, results/gauss_bounds.txt): these come from exact rational arithmetic
  and from mpmath (pure Python, pinned to 1.3.0), so every line must match character for character. Interpreter and
  environment lines are excluded first (a line whose first word, case-insensitive, starts with "interpreter",
  "python", "platform", "environment", "timing", "elapsed", "runtime" or "seconds"); the scripts print none.
- scale mode (results/airy_scale.json and results/airy_scale.txt): float diagnostics computed with numpy/scipy, whose
  last digits may differ between platforms. JSON: the same keys; "certified" must be false; the "tolerances" block
  must be identical; F_P_1 and F_P_1_coarse within 1e-8, the four cantelli_* values within 1e-4, and
  int_1_over_1_plus_lambda within 1e-8 (absolute). These are the tolerances airy_scale.py itself declares. TXT: the
  same number of lines; the last line must read exactly "airy_scale: ALL CHECKS PASSED (numerical, not certified)";
  in every other line the non-numeric text must match exactly and each number must agree within 1e-8 (line 1),
  1e-4 (line 2) or 1e-8 (line 3).
Usage: compare_outputs.py exact SHIPPED NEW
       compare_outputs.py scale SHIPPED_JSON NEW_JSON SHIPPED_TXT NEW_TXT
Exit 0 when equal under the policy, 1 otherwise. No assert statements, so the behaviour is the same under python -O.
"""
import json
import re
import sys

EXCLUDED = ("interpreter", "python", "platform", "environment", "timing", "elapsed", "runtime", "seconds")
JSON_TOL = {"F_P_1": 1e-8, "F_P_1_coarse": 1e-8, "cantelli_0_100": 1e-4, "cantelli_100_200": 1e-4,
            "cantelli_remainder_estimate_beyond_200": 1e-4, "cantelli_total_estimate": 1e-4,
            "int_1_over_1_plus_lambda": 1e-8}
TXT_TOL = [1e-8, 1e-4, 1e-8]
LAST = "airy_scale: ALL CHECKS PASSED (numerical, not certified)"
NUM = re.compile(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()


def kept(path):
    return [l for l in read_lines(path) if not (l.split() and l.split()[0].lower().startswith(EXCLUDED))]


def exact(old_path, new_path):
    old, new = kept(old_path), kept(new_path)
    if not new:
        return ["regenerated output is empty"]
    bad = [] if len(old) == len(new) else [f"line counts {len(old)} != {len(new)}"]
    bad += [f"line {i + 1}: {a!r} != {b!r}" for i, (a, b) in enumerate(zip(old, new)) if a != b]
    return bad


def scale(oj, nj, ot, nt):
    bad = []
    with open(oj, encoding="utf-8") as f:
        a = json.load(f)
    with open(nj, encoding="utf-8") as f:
        b = json.load(f)
    if set(a) != set(b):
        bad.append(f"JSON keys differ: {sorted(set(a) ^ set(b))}")
    if b.get("certified") is not False:
        bad.append("JSON 'certified' is not false")
    if a.get("tolerances") != b.get("tolerances"):
        bad.append("JSON tolerances block differs")
    for k, tol in JSON_TOL.items():
        try:
            d = abs(float(a[k]) - float(b[k]))
        except (KeyError, TypeError, ValueError):
            bad.append(f"JSON {k}: missing or not numeric")
            continue
        if not d <= tol:
            bad.append(f"JSON {k}: {a[k]} vs {b[k]} (difference {d:.3g} > {tol:g})")
    old, new = read_lines(ot), read_lines(nt)
    if len(old) != len(new):
        bad.append(f"TXT line counts {len(old)} != {len(new)}")
    if not new or new[-1] != LAST:
        bad.append("TXT last line is not the pass line")
    for i, (x, y) in enumerate(zip(old[:-1], new[:-1])):
        tol = TXT_TOL[i] if i < len(TXT_TOL) else 0.0
        if NUM.sub("#", x) != NUM.sub("#", y):
            bad.append(f"TXT line {i + 1}: text differs")
            continue
        for u, v in zip(NUM.findall(x), NUM.findall(y)):
            if not abs(float(u) - float(v)) <= tol:
                bad.append(f"TXT line {i + 1}: {u} vs {v} (tolerance {tol:g})")
    return bad


def main(argv):
    if len(argv) == 4 and argv[1] == "exact":
        files, mode = argv[2:], "exact"
    elif len(argv) == 6 and argv[1] == "scale":
        files, mode = argv[2:], "scale"
    else:
        print(__doc__)
        return 2
    try:
        bad = exact(*files) if mode == "exact" else scale(*files)
    except (OSError, ValueError) as e:
        print("COMPARISON FAILED: unreadable input:", e)
        return 1
    if bad:
        print("COMPARISON FAILED:", "; ".join(bad[:10]))
        return 1
    if mode == "exact":
        print(f"outputs match exactly: {files[1]} equals {files[0]} (interpreter/environment lines excluded)")
    else:
        print(f"scale outputs match within the declared tolerances: {files[1]}, {files[3]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
