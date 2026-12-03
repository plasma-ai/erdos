---
name: problems/set_systems/E0857/claims/2026_10_19_bucic_he_lee
title: Bucić, He and Lee's exponential bound for every sunflower size
desc: |
  Bucić, He and Lee's preprint of 19 October 2026 claims that a family of
  subsets of $[n]$ with no $k$ sets of pairwise equal intersections has at
  most $3(2-1/(16k^3))^n$ members, for every $k\ge3$. Hence
  $m(n,k)\le c_k^n$ with $c_k<2$ for all large $n$. Its Lean formalization is
  registered with Palomar; the claim is pending.
authors:
- Matija Bucić
- Fankang He
- Hyunwoo Lee
status: claimed
claim: proved
scope: partial
published: 2026-10-19
submitted: 2026-10-22
links:
- url: https://arxiv.org/abs/2610.26686v1
  kind: preprint
  date: 2026-10-19
- url: https://github.com/mbucic4/erdos-szemeredi-sunflowers/tree/8b5dc7ba9fa9e64faad39a0ab5badf74cc89f8b7
  kind: formalization
  date: 2026-10-21
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-10-22-000016&version=1
  kind: record
  date: 2026-10-22
created: 2026-11-25T06:53:34Z
updated: 2026-11-25T11:43:50Z
---

***

**Claim.** [[problems/set_systems/E0857/_index|Problem 857]] asks to
"Estimate $m(n,k)$, or even better, give an asymptotic formula", where
$m(n,k)$ is the least $m$ such that any $m$ subsets of $\{1,\ldots,n\}$
include $k$ with pairwise equal intersections. Matija Bucić, Fankang He and
Hyunwoo Lee, *Proof of the Erdős-Szemerédi sunflower conjecture*
(arXiv:2610.26686, version 1 of 19 October 2026), state as Theorem 1 that for
every $k\ge3$ and $n\ge1$ a family of distinct subsets of $\{1,\ldots,n\}$
with no $k$ members whose pairwise intersections are all the same set has at
most $3(2-1/(16k^3))^n$ members. With the trivial bound $2^n-1$, one base
$c_k<2$ then bounds every such family for $n\ge k-1$, the conjecture of Erdős
and Szemerédi that the title names. Under either convention of the problem
page's threshold section, distinct sets or indexed lists, this gives

$$
m(n,k)\le3(k-1)\Bigl(2-\frac1{16k^3}\Bigr)^n+1,
$$

so $m(n,k)\le c_k^n$ with $c_k<2$ for all large $n$. The proof first bounds
sets of vectors: Theorem 2 gives at most
$\bigl((2k)^{2/(k-1)}D^{1-1/(k-1)}\bigr)^n$ vectors in $[D]^n$ with no $k$
distinct members that are, in each coordinate, all equal or pairwise
distinct, by a dimension count of the polynomial method with a local function
built by successive interpolation (Section 3). A random refinement of Naslund
and Sawin's block reduction, with $D=16k^2$, carries the bound to set
families (Section 4).

**Submission note.** The Palomar registry's description of entry
PALOMAR-2026-10-22-000016, version 1, registered on 22 October 2026 by its
maintainer Matija Bucić:

> A Lean formalization of the main vector bound, the explicit set-family
> bound, and the no-prefactor conjecture in Proof of the Erdős-Szemerédi
> sunflower conjecture by Matija Bucić, Fankang He, and Hyunwoo Lee
> (arXiv:2610.26686). The complete proof development uses Mathlib and contains
> no unresolved proof holes or nonstandard axioms.

**Covers.** An upper bound for every $k\ge3$:
$m(n,k)\le3(k-1)(2-1/(16k^3))^n+1$. For $k\ge4$ it is the first bound with
base below $2$; the earlier bounds the paper cites save only a factor
$2^{-\Omega(n/\log n)}$, from Alweiss, Lovett, Wu and Zhang with Rao's
refinement. For $k=3$ its base $2-1/432$ does not improve Naslund and Sawin's
$3/2^{2/3}$, recorded on
[[problems/set_systems/E0857/claims/2016_06_30_naslund_sawin|their claim page]],
as the paper notes. Not covered: an asymptotic formula, which the problem asks
for, and a matching lower bound; the paper cites constructions of Deuber,
Erdős, Gunderson, Kostochka and Meyer of size $(2-O(\log\log k)/k)^n$.

**Depends on.** Nothing in this wiki: the paper argues its lemmas, and its
reduction from vectors to sets adapts Naslund and Sawin's block construction
rather than citing a result.

**Formalization.** The repository `mbucic4/erdos-szemeredi-sunflowers`, at
the commit of 21 October 2026 that the registry archives, states in
`Challenge.lean`, which imports only Mathlib, the theorems
`ErdosSzemeredi.vector_bound` (Theorem 2), `ErdosSzemeredi.set_bound`
(Theorem 1, for $k\ge3$, $N\ge1$ and families of subsets of `Fin N` with no
$k$ distinct members sharing one pairwise intersection) and
`ErdosSzemeredi.sunflower_conjecture` (one $0<c<2$ bounding every such family
by $c^N$ for $N\ge k-1$), with their proofs in `Solution.lean`. The registry
entry records Lean `v4.35.0-rc2`, the Mathlib revision it pins, the permitted
axioms `propext`, `Quot.sound` and `Classical.choice`, a 74-line challenge
file, checks by two further kernels, and an automated review by a language
model with a neutral outcome. A search of the repository's 19 Lean files at
that commit found `sorry` only in the three statements of `Challenge.lean`
and no `axiom` declaration, `native_decide`, `implemented_by` or `extern`. Its
`formalization.yaml` says that agents running GPT-6 Astra Pro wrote and
reviewed the development, with no human reviewer, from a copy of the paper
supplied on 20 October 2026 whose bytes were not compared with the arXiv
file. This corpus has not built or replayed the development, and no
statement-fidelity review of its challenge file exists here, so it gives no
`formalized` evidence.

**AI use.** The paper's statement on the use of AI says that ChatGPT 6 Astra
Pro found the proof of Theorem 2, after the authors asked it to generalize
Naslund and Sawin's argument for $k=3$, that the authors rewrote that proof in
the language of the polynomial method, and that they have verified all the
results and take full responsibility for them. The paper does not print the
system as an author.

**Standing.** Claimed. The preprint has an arXiv record only, with no later
version on 2026-11-25, and no outside review is known; the registry's kernel
checks and model review are its own reports, not a review of the mathematics,
and were not reproduced here. Pull request 505 of the community database
teorth/erdosproblems, merged on 22 November 2026, marked the problem proved. The
pull request reports that erdosproblems.com reworded the problem on 20 October
2026 to ask whether $m(n,k)\le(2-c_k)^n$ and credits $m(n,k)\ll(2-1/(16k^3))^n$
to an account by Bucić, He and Lee. This page judges the claim against the
Statement the problem page shows, the erdosproblems.com wording accessed on
2026-09-04, which asks for an estimate or an asymptotic formula. A bound answers
neither in full, so the claim is partial and the problem stays open; accepted,
it would give the best known upper bound for every $k\ge4$. The reported
rewording has not been read here, and under it this claim would be full and the
problem claimed.
