# Prior art and positioning (0.1.0-candidate)

Priority statements here are limited to the literature listed below. This file records what was read and how the
results relate to it; it is not a claim of historical priority.

## What was read

Load-bearing sources, each obtained and read at the passages used (2 December 2026):

- Janssen, Mirbabayi and Zograf, *Gravity as an ensemble and the moment problem*, JHEP 2021(6) 184,
  doi:10.1007/JHEP06(2021)184 (journal version, Sec. 3.2 and Eq. (3.5); the arXiv v1 numbering differs): the question.
- Borodin and Gorin, *Moments match between the KPZ equation and the Airy point process*, SIGMA 12 (2016) 102,
  doi:10.3842/SIGMA.2016.102: the remark (p. 2) that the exponential-moment problems are indeterminate, without proof,
  for marked moments; Theorem 2.1 and Corollary 2.4 (KPZ identity).
- Gorin and Nicoletti, *Six-vertex model and random matrix distributions*, Bull. AMS 62 (2025), doi:10.1090/bull/1846
  (read as arXiv:2309.12495v3): Props. A.11 and A.13 (Airy Laplace integral; characterisation by mixed Laplace
  transforms).
- Ostrovska and Turan, Filomat 34 (2020), doi:10.2298/FIL2008533O, Thm. 2.1 (Euler-product Stieltjes classes); Bertoin,
  Biane and Yor (2004), doi:10.1007/978-3-0348-7943-9_3, Thm. 1.1 (positivity identity).
- Corwin and Hammond, Invent. Math. 195 (2014), doi:10.1007/s00222-013-0462-3, Thm. 3.1 (Brownian Gibbs property).
- Berg, Arab. J. Math. 15 (2026), doi:10.1007/s40065-025-00554-8 (Thms. 3.4-3.5, Eq. (8)); Jablonski, Jung and Stochel,
  J. Funct. Anal. 262 (2012), doi:10.1016/j.jfa.2012.02.006 (Thm. 2.2.1); van Doorn, SIGMA 12 (2016) 049,
  doi:10.3842/SIGMA.2016.049 (Sec. 2.3): extremal theory of indeterminate Stieltjes problems.
- Urschel, Brunel, Moitra and Rigollet, PMLR 70 (2017) (Prop. 1): reconstruction of a symmetric kernel from principal
  minors and cycles.
- Hough, Krishnapur, Peres and Virag, Probab. Surveys 3 (2006), Thm. 7; Deift, Its and Krasovsky, Commun. Math. Phys.
  278 (2008), Thm. 1; Okuyama and Sakai, PTEP 2021 083B03, Eqs. (6.9)-(6.12).
- Context: Saad, Shenker and Stanford (arXiv:1903.11115); Di Ubaldo, Iliesiu, Lin and Yan (arXiv:2609.16113), which makes
  the same Carleman observation in the Airy regime and concerns existence and positivity, not uniqueness; Antonini,
  Iliesiu, Rath and Tran (Phys. Rev. Lett. 135, 2025); Okuyama (JHEP 2021(3) 73); Kuna, Lebowitz and Speer (J. Stat.
  Phys. 129, 2007); Bourgade and Huang (arXiv:2607.07617).

Search: the internal review ran a web search and a Semantic Scholar citation search of works citing Janssen,
Mirbabayi and Zograf (December 2026). It found no work that settles their Airy question; the only recent citing work
found was Di Ubaldo et al., cited above. No wider database search was run.

## Closest work and what is new here

| Result | Closest earlier work | Relation |
|---|---|---|
| Scalar indeterminacy of the Airy integer moments of Z(b) | Borodin-Gorin p. 2 (remark, no proof, marked moments); Krein-type density criteria | The part closest to known techniques; a proof is given here (Theorem 1 with r = 0). Credited. |
| Structured family agreeing on lattice amplitudes and correlations through order r, detected by one off-lattice amplitude (Theorem 1) | Ostrovska-Turan (Euler weights for discrete laws); Bertoin-Biane-Yor (positivity); Corwin-Hammond (Gibbs property) | Ingredients credited; the combination and the spectral statement were not found in the works read. |
| Exact half-line of free energies over laws of Z(b) (Corollary 8) | Berg; Jablonski-Jung-Stochel; van Doorn | Classical extremal theory applied once indeterminacy is known; credited. |
| Continuum amplitudes determine the law (Proposition 9) | Gorin-Nicoletti App. A | Their characterisation, restated on an interval of temperatures. |
| Three boundaries suffice for Hermitian determinantal processes (Proposition 10) | Urschel et al. Prop. 1 (finite) | Continuous Airy version of the finite reconstruction; not found in the works read. |
| Rate exp[-(1/2 - o(1)) r log r] and the bound 6.98 (Propositions 11-12) | Kuna-Lebowitz-Speer (realisability) | Not found in the works read. |
| Indeterminacy witnesses for the KPZ exponential moments (Section 8) | Borodin-Gorin | Makes their remark explicit for the marked sum. |
