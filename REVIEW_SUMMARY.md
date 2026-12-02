# Review summary (0.1.0-candidate)

Public, self-contained summary of the internal checking. It is not external peer review, independent reproduction or
formal verification.

## What was done

1. A Claude review panel in five roles (editor, methodology, domain, perspective and devil's advocate) read the
   original 11-page manuscript. One agent wrote all five reports as a combined panel, so the roles are less
   independent than five separate reviewers. The panel recomputed the load-bearing numbers independently and checked
   the theorems line by line; it found no mathematical error and asked for positioning, physical framing and
   readability changes.
2. Codex (model gpt-6-astra) ran an AI-assisted adversarial review of the original (no fatal or major defect; one
   wording point and the use of assert) and then audited the revision, raising two major points about statements,
   two about numerics and one about framing, plus minor points; all were resolved (below).
3. The lead replayed the bundle checks from clean copies and audited every proof (Lemmas 2-5, Theorem 1,
   Corollary 8, Propositions 9-12 and the normalisations); no error was found.
4. One revision round made the changes below and attempted one bounded extension (a sharper two-point bound).
5. Claim-to-output binding: every number in the paper was checked against the script outputs in `results/`, and the
   reproducibility paragraph was checked line by line against the code.

## Objections and how they were handled

| Objection | Disposition |
|---|---|
| Borodin and Gorin had already described the Airy and KPZ exponential-moment problems as indeterminate (no proof); scalar indeterminacy alone is close to known Krein-type techniques | New "What was known" and "What is new" paragraphs credit the remark; the scalar statement is called the part closest to known techniques; the contribution is located in the structured family, the exact half-line, the converses and the rate |
| Physical framing: gravity supplies amplitudes at all lengths, which determine the law | Subtitle, abstract and a "What the results do not say" paragraph: the ambiguity concerns equal-length or lattice replica data at fixed temperature; the Airy ensemble has one free energy (numerically about 1.544 at b = 1) |
| The half-line is over laws of Z(b) only; the size of the free-energy shift is not quantified | Stated in the abstract and Corollary 8; Remark 6 on the size of the effect |
| The density lower bound and the domination step were too compressed | Lemma 3 proof rewritten (exterior sigma-algebra, bands, conditional density, uniform lower bound); new Lemma 5; an "order of choices" paragraph |
| Readability: undefined terms, dense integrability block | Context-first introduction with a roadmap; each section opens with a purpose sentence; terms defined before use; integrability is Lemma 2 |
| (Codex, major) Lemma 2(b) was stated for every law with density at most 3/2, which is false for the amplitude bound itself | Statement corrected: (a)-(d) under P; for such laws (c) and (d) hold, and (b) with an extra factor 3/2 |
| (Codex, major, numerics) The precision check of the integral of 1/(1+lambda) was vacuous; the two-point integral covered only [0,100] | `airy_scale.py` now varies cutoff and precision for the lambda integral and evaluates [0,100] and [100,200] at two discretisations plus an estimated remainder; the paper keeps "about 6.80" and "about 2.16" and calls both numerical |
| (Codex, major, framing) "Legitimate only if the integer moments determine the law" was too strong | Rewritten: a specified law may justify the continuation; integer moments alone single out an answer only if they determine the law |
| Minor points (citation locators, attribution of the Airy kernel asymptotics, kernel diagonal convention, N-extremal terminology, Carlson's theorem, wording of the detection proof) | Fixed in place |
| The check scripts used assert, so they passed vacuously under `python -O` | Rewritten with explicit checks; outputs byte-identical to the original reference outputs; a negative control (bound 6.98 tightened to 6.97) exits 1 under `-O` |

## Extension attempt

A certified sharper two-point bound was attempted: replacing the variance estimate by the exact Airy count variance
gives about 2.16 numerically instead of 6.98, but making it rigorous needs a certified upper bound on the Airy number
variance for all x. It is reported as numerical and listed as open problem (4); the proved bound stays 6.98.

## Remaining limitations

- The alternative laws are mathematical constructions; the size of the free-energy shift is not quantified.
- Results are for the beta = 2 Airy edge only.
- Published theorems (Corwin-Hammond, Bertoin-Biane-Yor, Gorin-Nicoletti, Berg, Jablonski-Jung-Stochel, van Doorn,
  Hough-Krishnapur-Peres-Virag, Deift-Its-Krasovsky) are used as published, not re-proved.
- The scripts check finite analogues, signs and constants; the theorems for the infinite Airy process rest on the
  written proofs.
