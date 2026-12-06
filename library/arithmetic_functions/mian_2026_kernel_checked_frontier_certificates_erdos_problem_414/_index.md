---
name: arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414
desc: |
  A six-page preprint stating Lean 4 proofs, by certificates evaluated in the
  kernel, that any two positive integers below 10^8 have a common iterate
  under n + tau(n), with Lean proofs of elementary facts from Li's
  reformulation of Problem 414.
license: CC-BY-4.0
created: 2026-12-05T22:05:47Z
updated: 2026-12-05T22:12:25Z
---

# arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/theorem_4_1|theorem_4_1]]: For N = 10^5, 10^6, 10^7 and 10^8, any two positive integers below N have a
common iterate under n + tau(n); the paper says its authors' Lean checks the
certificates in the kernel.

***

Ibrahim Mian and Shayaan Siddique, *Kernel-Checked Frontier Certificates for
Erdős Problem 414*, arXiv:2609.22298v1 (14 September 2026), 6 pages,
math.GM, MSC 11A25, 11Y16, 03B35, 68V20; the authors' affiliation is printed
as Millennium Research. The arXiv record (<https://arxiv.org/abs/2609.22298>,
read 2026-12-05, when v1 was the only version) names the Creative Commons
Attribution 4.0 license (<https://creativecommons.org/licenses/by/4.0/>). No
file of this source is held here; the card cites the edition it names above.
The paper places its Lean sources, scripts, certificate ledgers and build
logs in the authors' repository
[hastatus](https://github.com/ibrahimmian36/hastatus), release `v1`, built
with Lean 4 v4.30.0 against Mathlib revision `c5ea003`. GitHub's record,
read on 2026-12-05, gives the release's publication at 22:20 UTC on 13
September 2026; the repository's files were not read here.

**Digest.** Section 1 (pp. 1--2) states the problem for $h(n)=n+\tau(n)$,
after Spiro, notes that no finite computation can settle it, and calls a
statement kernel-checked when it is a Lean 4 theorem of the authors'
repository whose axioms lie within `propext`, `Classical.choice` and
`Quot.sound`. Section 2 (pp. 2--3) formalizes three elementary facts from
[[arithmetic_functions/li_2026_square_annular_dynamics_coalescence_frontiers_n/_index|Li's paper]]:
coalescence is an equivalence relation (Lemma 2.1); $\tau(n)$ is odd exactly
when $n$ is a square, so that $h(n)$ has the parity of $n$ unless $n$ is a
square (Lemma 2.2, in this one-step form); and
$\tau(n)\le2\lfloor\sqrt n\rfloor$, with $h(n)<(\lfloor\sqrt n\rfloor+2)^2$
(Lemma 2.3). Section 3 (pp. 3--4) recasts Li's frontier lemma as a
certificate on the window of the $\lceil2\sqrt N\rceil$ integers just below
$N$, sound by Theorem 3.1, and Section 4 (p. 4) gives the four rungs of
[[arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/theorem_4_1|Theorem 4.1]]
with their certificate sizes (Table 2); a ledger at $10^9$ is reported as
computed and not certified. Section 5 (pp. 4--5) lists what a pair without a
common iterate would have to satisfy, Section 6 (p. 5) reports measurements
of Li's exit sets for $2\le k\le5000$, which the paper calls measurements and
not theorems, and Section 7 (p. 5) says that the problem is as open as
before. The paper cites OEIS A064491 for the orbit of $1$ and records no
earlier computed range; the range that OEIS A096335 records is given on
[[../wiki/problems/arithmetic_functions/E0414/claims/2026_09_14_mian_siddique|the claim page]].
The declaration of AI use (p. 6) says that Anthropic's Claude (Fable 5.1)
was used throughout the work, to draft arguments, text and programs and to
review the manuscript, and that the authors checked every proof.

**Read status.** The whole of v1 was read on its page images. Claims checked
for Theorem 4.1 and for Theorem 3.1, on which it rests; the proofs of Lemmas
2.1--2.3 and of Theorem 3.1 were read step by step. The certificates cannot
be checked by reading: neither the authors' Lean nor the collection's
formalization described below was built or replayed here, and nothing here
is independently reviewed.

**Formal proofs.** Two Lean developments are kept apart here. (a) The
authors' own: the paper (pp. 1--2, 4 and 5) says that its Lean 4
development, in release `v1` of hastatus, proves the theorems of its Table 1
under an axiom gate that admits `propext`, `Classical.choice` and
`Quot.sound` and no `sorry` or `native_decide`; that each $\tau$ value of a
certificate is proved from a prime factorization whose primes are re-proved
by `norm_num`; that the replay of the certificate is evaluated by the kernel
with `decide +kernel`; and that the build and audit logs are in the
repository. (b) The collection's: folder `arxiv/2609.22298` of Google
DeepMind's repository `formal-papers-2026`, read at its commit
[`18792c65c1a00793f457747d168fb4eef3dd5513`](https://github.com/google-deepmind/formal-papers-2026/tree/18792c65c1a00793f457747d168fb4eef3dd5513/arxiv/2609.22298),
is a separate Lean 4 formalization of v1 under the Apache-2.0 license, part
of a collection of AI-generated formalizations of research papers published
in December 2026, whose own README says to expect mistakes; that commit is
dated 2026-12-05, the day it was read. Its metadata
(`formalization.yaml`) names Google DeepMind as its author and the method
"autonomous" with the model Gemini 4, and records the paper's authors as
not contacted. Its theorem `coal_below_1e8` (`Rung1e8.lean`) states
`Coal a b` for all natural numbers `a` and `b` with `0 < a`, `a < 10 ^ 8`,
`0 < b` and `b < 10 ^ 8`, and with no other hypothesis, where `Coal a b`
asks for equal iterates of `h n = n + n.divisors.card` from `a` and from
`b`; `coal_below_1e5`,
`coal_below_1e6` and `coal_below_1e7` state the smaller rungs, and
`ErdosProblem414Conjecture`, the whole problem, is defined and not proved.
The certificate data, $20000$ window entries and $24530$ nodes above $10^8$,
are held in the Lean files as packed words, with primality certified by a
small-prime test and by coprimality to two primorials. Each of the nine
segments of the $10^8$ rung is a Boolean check closed by `decide +kernel`,
evaluation in Lean's kernel, and proved soundness lemmas carry the checks to
the theorem; no `native_decide` or other route through compiled code occurs
in the work's files. The metadata's `axioms` field lists `propext`,
`Classical.choice` and `Quot.sound` for the work as a whole, with a `sorry`
count of $0$, and its review status is "agent-reviewed". The work imports
one module of the collection's shared library,
`PaperLib.NumberTheory.ExplicitPrimeAbundancy.PrimeCertEngine`. A search of
2026-12-05, made without a build, for megatheorems (statements of that
library backed by an axiom of its own) found none, and no axiom is declared
in that module, which is the same byte for byte at the library revision the
work's manifest pins (`73c76b4ba5589d4214cc55baeacc7d3984d29c86`, committed
2026-12-04) and at the revision `642cfe616ff9cac7357068d0bb3f4043ef4a7be6`
of 2026-12-05; the search did not cover Mathlib. Neither development was
built or replayed here.

## Results

- [[arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/theorem_4_1|Theorem 4.1]]
  (p. 4): for $N=10^5,10^6,10^7,10^8$, any two positive integers below $N$
  have a common iterate under $h$, by certificates that the paper says its
  authors' Lean checks in the kernel.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0414/_index|Problem 414]]: the
  question answered yes for every pair of starting values below $10^8$, a
  finite range that leaves the problem open; recorded on
  [[../wiki/problems/arithmetic_functions/E0414/claims/2026_09_14_mian_siddique|Mian and Siddique's claim page]].
