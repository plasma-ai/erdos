# Problem 114

The statement and claim were frozen on 22 December 2026 at
05:38:29 UTC. The review used the verification contract in
`docs/verification.md`. No native claim or formalization was
a premise.

## wiki/problems/polynomials/E0114/_index.md

**Statement.** If $p(z)\in\mathbb{C}[z]$ is a monic polynomial of degree $n$
then is the length of the curve $\{ z\in \mathbb{C} : \lvert p(z)\rvert=1\}$
maximised when $p(z)=z^n-1$?

## wiki/problems/polynomials/E0114/claims/2026_11_09_zhang.md

**Claim.** For every $n\ge1$ and every monic $p\in\mathbb C[z]$ of degree $n$,
the length of $\{z:\lvert p(z)\rvert=1\}$ is at most that of $z^n-1$, with
equality if and only if $p(z)=(z-z_0)^n-e^{i\theta}$ for some $z_0\in\mathbb C$
and $\theta\in\mathbb R$. This is Theorem 1.3 of Teng Zhang, *A proof of the
Erdős–Herzog–Piranian lemniscate conjecture*, arXiv:2611.12830v1 (9 November
2026, 63 pages). The theorem, if true, answers the question of
[[problems/polynomials/E0114/_index|Problem 114]] yes in every degree, and it
adds that $z^n-1$ is the only maximizer up to rotation and translation.

## Written argument

The whole subject comprises the mathematical argument, the
equality cases and the application, with the following sources
and local proof objects. The reading copies are identified by
their filenames and external sources.

- Teng Zhang, https://arxiv.org/pdf/2611.12830v1, zhang.pdf,
  Theorem 1.3, §§1–16 and Appendix A. The private reading copy omits
  acknowledgment and process passages on pp. 7–8.
- B. E. Dahlke's mathematical proof in dahlke.pdf,
  https://doi.org/10.5281/zenodo.20318611, through Propositions 3.1
  and 5.3 and Theorem 1.1. The cubic application requires strictness.
- External statements include Eremenko and Hayman,
  On the length of lemniscates, Lemmas 4–5 and remark in
  eremenko-hayman.pdf, Fryntov and Nazarov arXiv:0808.0717v1 p. 4 in
  fryntov-nazarov.pdf (fixed-degree local maximum), and Saff [Saf10]
  Theorems 1.9 and 3.5 with the exterior normalization in saff.pdf.
  The files connection.tex.txt and duplication.tex.txt give NIST
  DLMF 15.10.21 and 5.5.5. Standard mathematical facts are used at statement
  depth.
- bridges.md supplies proposed local arguments for, among other things,
  the uses of Lemmas 2.7, 2.8, 2.13 and 9.4, arc capacity and the
  boundary constant. The original literature pages behind the four
  lemmas are absent. The substitutions are part of the proof.
- estimates.md and interfaces.py, scalar/{bounds,energy,quartic,shapes}.py,
  quintic/{check.py,area.cpp}, terminal/{check.py,count.cpp,lattice.h,cover.txt}
  and descent/check.py are the local proof objects in
  wiki/problems/polynomials/E0114/claims/evidence/assets/whole_claim/.
  The full calculation covers the continuous problem,
  all degree ranges and the uniform constants. Reproduction
  instructions are in estimates.md.
  A count, printed assertion, contour, partition or test target supplied
  here is not a premise.
- The local witnesses replace reliance on the external software and
  recorded numerical outputs in Appendix A. The external
  supplement at
  https://github.com/zhangteng2000/ehp-lemniscate-verification-20261108/tree/ca8c451bfbc7312b9c57acc5e672c0b69cd601ae
  is provenance only. The cover bits encode subdivision decisions from
  the cubic terminal triples and the contour trials derive from
  conditional_contours.json. No external executable or source tree
  is part of the subject. No claim about reproducing third-party software
  or formal verification is in scope.
