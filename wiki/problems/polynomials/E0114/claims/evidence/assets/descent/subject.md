# Problem 114

The statement and claim were frozen on 22 December 2026 at
04:37:39 UTC. The review used the verification contract in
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

## Focus

The scope was Proposition 12.2 for degrees six and seven assuming precisely the bounds of Lemma 12.1. This includes all arithmetic for the transfer, retained boxes, signed tests and fallback lower bounds.
The other reductions were supplied as premises. The background
sources below have the same locators as the whole review. The
report specifies the actual reading within the assigned material.

Teng Zhang, A proof of the Erdős–Herzog–Piranian lemniscate
conjecture, https://arxiv.org/pdf/2611.12830v1. The reading copy was zhang.pdf,
Theorem 1.3, §§1–16 and Appendix A. Acknowledgment and process
passages on pp. 7–8 are omitted.
The degree three input is the full Dahlke manuscript, dahlke.pdf,
https://doi.org/10.5281/zenodo.20318611. The copy includes Theorem 1.1 and
Propositions 3.1 and 5.3 and their proof, including strictness.

- Eremenko and Hayman, Length of lemniscates, Lemmas 4–5 and
  the following remark appear in eremenko-hayman.pdf. See also
  Fryntov and Nazarov, arXiv:0808.0717v1, p. 4 in fryntov-nazarov.pdf
  for the local maximum.
- Saff [Saf10], Theorems 1.9 and 3.5, is excerpted in saff.pdf.
  connection.tex.txt and duplication.tex.txt give NIST DLMF
  15.10.21 and 5.5.5. Remaining inputs include Zhang's stated
  versions of the area theorem, length formula, Crofton formula
  and Gonçalves inequality in Lemmas 2.7, 2.8, 2.13 and 9.4.
  Primary pages for those four are absent.

The inert supplement is from
https://github.com/zhangteng2000/ehp-lemniscate-verification-20261108/tree/ca8c451bfbc7312b9c57acc5e672c0b69cd601ae.
Each name has a final .txt added. Appendix A and Table 11
map the finite estimates to the source and data. Degrees 4–255 use
computations.
Source data and embedded assertions are not execution evidence.
