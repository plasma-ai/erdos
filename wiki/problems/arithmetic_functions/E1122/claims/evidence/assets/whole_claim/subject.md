# Problem 1122

Frozen on 22 December 2026 at 04:22:08 UTC. The contract was
`docs/verification.md`. The Statement and Claim extracts follow.
The proof takes no native result as a premise.

## wiki/problems/arithmetic_functions/E1122/_index.md

**Statement.** Let $f:\mathbb{N}\to \mathbb{R}$ be an additive function (i.e.
$f(ab)=f(a)+f(b)$ whenever $(a,b)=1$). Let

$$
A=\{ n \geq 1: f(n+1)< f(n)\}.
$$

If $\lvert A\cap [1,X]\rvert =o(X)$ then must $f(n)=c\log n$ for some $c\in
\mathbb{R}$?

## wiki/problems/arithmetic_functions/E1122/claims/2026_09_08_gu.md

**Claim.** Let $f:\mathbb{N}\to\mathbb{R}$ be additive and let
$D_f(X)=\#\{n\le X: f(n+1)<f(n)\}$. If $D_f(X)=o(X)$, then there is a
constant $c\ge0$ with $f(n)=c\log n$ for every $n$. This is Theorem 1.1 of
the manuscript *Almost everywhere monotone additive functions*, posted on

Zenodo under the DOI [10.5281/zenodo.22651918](https://doi.org/10.5281/zenodo.22651918).

## Written proof

The proof claimed by Qiyuan Gu is in *Almost everywhere monotone
additive functions*, Zenodo [v2](https://doi.org/10.5281/zenodo.22652136),
revision of 23 September 2026. The creator on the record is Anonymous.
In the [archive](https://zenodo.org/records/22652136/files/erdos-1122-lean.zip)
the source is `erdos-1122/paper/PROOF.tex`. Both readers had an extract
called `gu.tex`. Its lines 1–55, 56–562 and 563–631 are original lines
1–55, 61–567 and 574–642 respectively. The cuts omit the formalization
notice and editorial declaration. The assignment covered the whole
mathematical argument and its deductions from the external statements.
The following page numbers locate the corresponding material in the
[PDF](https://zenodo.org/records/22652136/files/erdos-1122-monotone-additive-functions.pdf).

- Theorem 1.1 and §1 on p. 1 give the conclusion and the equivalence
  between finite concentration and convergence of the truncated sum
  with a single factor of $p$ in the denominator.
- Section 2 and Lemma 2.1 on pp. 2–3 give the two centers, moments
  and iterated short-interval limit. Lemma 3.1 on pp. 3–4 bounds the
  weighted sum for the prime tail.
- Lemma 4.1 on pp. 4–5 normalizes modulo a logarithm. Lemmas 5.1 and
  5.2 on pp. 5–7 compare the two clippings and bound the variance
  from below.
- Section 6 on p. 8 uses the density assumption for the upper bound
  and then invokes concentration, the difference law and rigidity.
  The references to lines 550 and 561 of `gu.tex` are to original
  lines 555 and 566, the appeal to Theorem V and the final sign test.

## External statements

The supplied PDF pages were numbered from one in each file.

- [Mangerel v1](https://arxiv.org/abs/2108.12351v1), pp. 1–2, 4,
  6–7, 30 and 35. The norm and dyadic Theorem 1.1 are on pp. 1–2.
  The center, Chebyshev bound, Turán–Kubilius inequality and Ruzsa
  comparison are on pp. 6–7, with the logarithmic shift on p. 30.
  Lemma 2.3 is the preprint reference for the comparison that Gu
  cites as journal Lemma 3.3. Pages 4 and 35 report Hildebrand's
  density-one assertion and identify the reference.
- [Elliott](https://doi.org/10.4153/CJM-1980-068-0), pp. 893–894
  (PDF pp. 1–2), Theorem 1 at exponent four, with the change of
  center in §2 of the reviewed paper.
- [Erdős](https://combinatorica.hu/~p_erdos/1946-06.pdf), pp. 1–3.
  The truncation is on p. 1. Theorem V and its converse on p. 3
  print different denominators.
- [Hildebrand](https://doi.org/10.1090/S0002-9947-1988-0965752-X),
  Trans. AMS 310 (1988), pp. 257–259. The cited Theorem 1, (1.4)
  and corollary were unavailable. The required steps are existence
  and symmetry of a limit distribution for consecutive differences
  under the prime criterion, then rigidity in this setting.

## Additional inputs frozen at 04:23:45 UTC on 22 December 2026

For the estimates attributed to Tenenbaum the review had Mangerel
p. 7, Lemma 2.2 for $X\ge3$ and the preceding prime count, and
[Villarino v3](https://arxiv.org/abs/math/0504289v3), p. 4,
Theorems 3 and 4. The review covers the smaller arguments and uses
only Theorem 3 for the prime harmonic sum.

For the difference distribution the review also had
[Klurman v1](https://arxiv.org/abs/1603.08453v1), pp. 1–4,
definitions (2) and (3), the polynomial distance on p. 3 and
Theorem 1.3 on p. 4. The specialization pairs the phase of
$f-c\log$ at $n+1$ with its conjugate at $n$. The assignment
included the correlation error, local factors, product convergence,
continuity at zero, restoration of the logarithm and the deduction
of symmetry. The review distinguishes the source statements from
the independent derivations.
