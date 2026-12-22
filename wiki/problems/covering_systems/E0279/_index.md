---
name: problems/covering_systems/E0279
title: Problem 279
desc: |
  For each $k\ge3$ one fixed choice of least residues $a_p$ modulo
  the primes represents every sufficiently large integer as $a_p+tp$
  with $t\ge k$.
tags:
- Number theory
- Covering systems
- Primes
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:33:45Z
---

# Problem 279

[[problems/covering_systems/_index|..]]

[[problems/covering_systems/E0279/claims/_index|claims/]]: The 1 claim page of Problem 279, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $k\geq 3$. Is there a choice of congruence classes
$a_p\pmod{p}$ for every prime $p$ such that all sufficiently large integers can
be written as $a_p+tp$ for some prime $p$ and integer $t\geq k$?

**Formulation.** erdosproblems.com, like its source (Erdős and Graham's 1980
monograph, p. 29), does not say which integer represents each class, and the
condition $t\ge k$ needs one: with $a_p=-kp$, every $n\ge2$ is $a_p+tp$ for a
prime factor $p$ of $n$ and $t=k+n/p$. The page reads $a_p$ as the least
residue, $0\le a_p<p$. This is the reading under which the source's remark that
the condition $t\ge1$ already rules out some sequences of moduli makes sense,
and the normalization that Chen's manuscript and the formal-conjectures
statement use. Any other nonnegative representative $a_p+sp$ with $s\ge1$
represents only integers that the least residue already represents, so the
reading $a_p\ge0$ asks the same question.

**Status.** Solved. [[problems/covering_systems/E0279/claims/2026_07_28_chen|Wanfang Chen]]
gives an affirmative answer for every fixed $k\ge3$ under the
least-residue convention. One assignment works for every integer
beyond a single threshold. The
[[problems/covering_systems/E0279/claims/evidence/verify/whole_claim/report|independent written review]]
and [[problems/covering_systems/E0279/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 cover Theorem 1.1 through its proof on p. 10.
The OPEN label on erdosproblems.com is the one read on 5 December
2026.

**Source.** [erdosproblems.com/279](https://www.erdosproblems.com/279), accessed
2026-12-05: the problem page (last edited 17 April 2026; source key [ErGr80,
p.29]; a formalized statement), its discussion thread of twelve comments (16
April to 5 September 2026) and its empty proof-claim tab. Cite as: T. F. Bloom,
Erdős Problem #279, https://www.erdosproblems.com/279, accessed 2026-12-05.

**References.**

- [ErGr80] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathématique
  28, Université de Genève, 1980; §3, "Covering congruences", printed p. 29
  (PDF p. 25 of the scan the library reads). Library home:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].
- [Ch26] Chen, W., One residue class modulo each prime can cover every
  sufficiently large integer. Manuscript with a Lean 4 development, posted
  28 July 2026 at <https://github.com/WanfangChen/Erdos>, read at the
  commit of 30 July 2026; Theorem 1.1 and Lemma 1.2, p. 1; Proposition 2.1,
  p. 3; Section 3.1, p. 8; Lemma 3.1, p. 9; Proposition 4.1, p. 10;
  Declarations, pp. 11--12. Library home:
  [[../library/covering_systems/chen_2026_one_residue_class_modulo_each_prime_cover/_index|chen_2026_one_residue_class_modulo_each_prime_cover]];
  result page
  [[../library/covering_systems/chen_2026_one_residue_class_modulo_each_prime_cover/theorem_1_1|Theorem 1.1]].
- [Cho26] A corrected completion note for Erdős Problem #279, an unsigned
  note dated 16 April 2026, <https://www.ulam.ai/research/erdos279.pdf>,
  posted by Przemek Chojecki on the erdosproblems.com thread that day;
  Lemma 2, p. 2; Lemma 4 and Corollary 5, p. 3; Theorem 7, p. 4. No library
  card.

**Formalization.** The formal-conjectures file
[`ErdosProblems/279.lean`](https://github.com/google-deepmind/formal-conjectures/blob/7db2ea3b91bfbd0ab620215163e6c488bbb916d5/FormalConjectures/ErdosProblems/279.lean),
read on 2026-12-05 (last changed 14 October 2026), states the yes answer as
`erdos_279`, with residues `a p < p`, tagged as an open research problem and
without proof. Chen's Lean 4 development states the same assertion with least
residues as `Erdos279.globalAffirmative`; it has not been built or audited
here, as
[[problems/covering_systems/E0279/claims/2026_07_28_chen|Chen's claim page]]
records. The community database
([teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/a3a50107c64d70acc03ff720250062c25a785cd0/data/problems.yaml),
read 2026-12-05) records the problem open (an entry of 31 August 2025), the
statement formalized (15 May 2026) and no formal proof.

## Current assessment

**The question.** Under the least-residue reading, a prime $p$ with class
$a_p$ represents $n$ exactly when $n\equiv a_p\pmod p$ and $n\ge kp$ ([Ch26],
Lemma 1.2, an immediate check). So each prime serves only the integers from
$kp$ on, and an integer $n$ can be served only by primes $p\le n/k$. A cover at
level $k$ is a cover at every lower level, so the question gets harder as $k$
grows, and a yes answer needs a cover for each $k\ge3$. Erdős and Graham pose
it [ErGr80, p. 29] as one of several competing definitions of an infinite
covering system. They note that the condition $t\ge1$ already keeps some
sequences of moduli from carrying such a system, and that if
$\sum_i1/n_i=\infty$ then almost all integers are $a_i+tn_i$ with $t\ge2$,
"but this is certainly not the case for *all* large integers". They ask
whether the primes form the moduli of such a system for every $k$, write that
"Even the case $k = 3$ already seems to be difficult", and suggest that any
moduli with $\sum_{n_i<x}1/n_i-\log\log x\to\infty$ and
$\sum_{n_i<x}1>cx/\log x$ admit one. The erdosproblems.com commentary repeats
these remarks and states the almost-all weakening for any $k\ge2$.

**Why the primes are the difficulty.** With $a_p=0$ for every prime, each
composite $n\ge k^2$ is represented through its least prime factor $q$, since
$q\le\sqrt n$ gives $n/q\ge k$; no prime is represented, since a prime $n$ is
$\equiv0$ only modulo itself. So the weakening to almost all integers is
immediate for the primes, and the question is whether the primes can be
covered as well: a prime $n$ needs some prime $p\le n/k$ with the nonzero class
$n\bmod p$, and each prime moved off the class $0$ gives up the multiples it
represented. On the thread on 16 April 2026, the account Woett observed that
constant classes $a_p=c$ settle $k=1$, and that $a_2=1$ with $a_p=0$ for odd
$p$ misses only the powers of $2$ at $k=2$.

**Chen's proof.** [Ch26] proves the yes answer for every $k\ge3$
([[../library/covering_systems/chen_2026_one_residue_class_modulo_each_prime_cover/theorem_1_1|Theorem 1.1]],
p. 1). In the shifted variable $m=n-1$, a large prime $h>k$ takes
the class $1$. The primes congruent to $1$ modulo $h$ get nonzero
classes. Every remaining prime takes class $0$. The class at $h$ and
the zero classes suffice for every sufficiently large $m$ unless
it is a prime or $m=h^eu$ with $e\ge1$ and $u$ a product of primes
$\equiv1\pmod h$ (Proposition 4.1, p. 10). The primes are covered by a finite
set of primes $\equiv1\pmod h$ with class $1$ and a periodic pool of such
primes. For all sufficiently large $i$, its $i$th prime takes
the residue of the $i$th remaining prime target
(Section 3.1, p. 8). For the integers $h^eu$, a sieve bound uniform in the
classes already chosen (Proposition 2.1, p. 3), resting on Fouvry and
Tenenbaum's Bombieri--Vinogradov theorem for multiplicative functions, a
Selberg--Delange estimate of de la Bretèche and Tenenbaum and the fundamental
lemma of the beta-sieve, leaves fewer survivors in each range
$(X_j,X_{j+1}]$ than there are unused primes $\equiv1\pmod h$ in
$(X_{j+1}/h,X_j/k]$, where $X_{j+1}=\sqrt{h/k}\,X_j$. Each survivor $m$ gets
its own such prime $p$ with the class $m\bmod p$, which is nonzero and mature
because $m/h<p\le m/k$ (Lemma 3.1, p. 9).

The open lower endpoint gives $hp>X_{j+1}$. Thus a positive multiple
$cp$ at or below the end of this block has $c<h$. For $c=1$ the
fixed class at $h$ covers $p$, and for $c>1$ a prime divisor of $c$
has permanent class zero and is small enough to cover $cp$ (Lemma 3.2).
Each prime receives its final class at a finite stage. Adding one
modulo $p$ to each shifted class gives the least residues in the
question. All early exceptions fit below one threshold.

**Attribution.** The manuscript says that the proof was generated
by OpenAI's GPT-5.6-sol model, operating as Codex, that further
instances of the model made its internal checks, and that the named author
takes responsibility for it (Declarations, pp. 11--12). The repository's README
reports that the Lean theorem `Erdos279.globalAffirmative` depends only on the
axioms `propext`, `Classical.choice` and `Quot.sound`, and that its last
analytic step uses a direct two-residue Selberg sieve in place of the
manuscript's Bombieri--Vinogradov and Selberg--Delange inputs. On the
erdosproblems.com thread on 5 September 2026, Johan Land pointed to the work.
He wrote that "it seems to be a complete and unconditional proof", but that
"The lean proof deviates substantially from the manuscript" and that the work
"needs quite significant improvements". The written review covers
the manuscript's proof alone.

**Forum items (leads, not status).** On 16 April 2026 Przemek Chojecki posted
on the thread the note [Cho26], after running the problem through a GPT-5.4
Pro instance. It states that if each of $m$ disjoint sets of moduli carries a
cover at level $K$, their union carries one at level $mK$ (Lemma 2, p. 2), and
that a level-$2$ cover by a set $B$ of odd moduli gives a level-$3$ cover by
$B\cup\{2\}$ (Lemma 4, p. 3); so a level-$2$ theorem for every set of odd
moduli with divergent reciprocal sum would answer the case $k=3$ (Corollary 5,
p. 3). Its Theorem 7 (p. 4) states the almost-all weakening at every level for
every set of moduli with divergent reciprocal sum. On 17 April 2026 Nat
Sothanaphan pointed out a gap near the end of its proof, which he thought may
be repairable: the bound $\sum_{j\le J}|I_j|\ll x$ does not follow from
$x\in I_J$. Chojecki replied that the note concerned the earlier
erdosproblems.com remark on general sets of moduli and could be disregarded
now that the remark was corrected. Earlier that day he wrote that the
Ford--Green--Konyagin--Tao machinery for long gaps between primes already
gives the prime-only statement on arbitrarily long overlapping finite windows,
and that it might be made global; he gave no argument.

**Scope.** The Erdős–Graham suggestion for general moduli of
prime-like density
[ErGr80, p. 29] is a wider question; Chen's construction uses the primes in
progressions modulo $h$ and is stated only for the primes.

**Search scope and read depth.** The search of 2026-12-05 covered the
erdosproblems.com problem page, thread and proof-claim tab as saved that day,
compared with copies saved on 2026-09-04, 2026-09-05 and 2026-10-13; the
erdosproblems.ai discussion record of the problem (no claim beyond Chen's);
the formal-conjectures file and its history; the community database; Chen's
repository (its commits through 30 July 2026 and its pull requests); arXiv's
search page for the problem number and for infinite covering systems with
prime moduli; zbMATH Open; and general web searches. The arXiv and Semantic
Scholar programming interfaces refused queries that day for rate limits. Not
searched: MathSciNet, Google Scholar, X. No refereed or published work on the
question was found. Read depth: [ErGr80] p. 29 was checked against the scan.
The [[problems/covering_systems/E0279/claims/evidence/verify/whole_claim/_index|graded review]]
checked Chen's written proof through Proposition 4.1 and the
deduction of Theorem 1.1. It checked the statements and applications
of the analytic inputs. The proofs of those inputs and the separate
compactness reformulation in Section 5 were outside its scope.
Only the statement file and README of the Lean development were
read. [Cho26] was read in full.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/covering_systems/chen_2026_one_residue_class_modulo_each_prime_cover/_index|chen_2026_one_residue_class_modulo_each_prime_cover]]
- [[../library/covering_systems/chen_2026_one_residue_class_modulo_each_prime_cover/theorem_1_1|chen_2026_one_residue_class_modulo_each_prime_cover / theorem_1_1]]

<!-- END problem library links -->
