---
name: problems/arithmetic_functions/E0456/claims/2026_09_23_turturean
title: Turturean's answers no, no and yes
desc: |
  Turturean’s May theorem with the reviewer’s correction gives two
  negative answers. His September bound gives infinitely many uniqueness primes.
authors:
- David Turturean
status: accepted
claim: answered
scope: full
evidence:
- reviewed
published: 2026-09-23
submitted: 2026-09-23
links:
- url: https://www.erdosproblems.com/forum/thread/456/proof-claims#proof-claim-345
  kind: discussion
  date: 2026-09-23
- url: https://www.overleaf.com/read/fhqfmykkcmpb#7c626d
  kind: preprint
  date: 2026-09-23
- url: https://github.com/davidturturean/erdos-456/tree/f819787ad14f199902aeef8d9c425d53cc9af32c
  kind: formalization
created: 2026-10-07T10:44:32Z
updated: 2026-12-22T07:29:40Z
---

***

**Claim.** With $p_n$ the least prime $\equiv1\pmod n$ and $m_n$ the least
integer with $n\mid\varphi(m_n)$ (so $m_n\le p_n$ always), the claimant
answers the three questions of
[[problems/arithmetic_functions/E0456/_index|Problem 456]] no, no and yes,
unconditionally. First and second questions: the equality set
$\{n:m_n=p_n\}$ has positive lower density, that is,
$\#\{n\le x:m_n=p_n\}\ge cx$ for some $c>0$ and all large $x$, so
$m_n<p_n$ fails on a positive proportion of $n$ and $p_n/m_n$, equal to $1$
there, does not tend to infinity for almost all $n$. The argument, as the
claim's summary describes it, combines a weighted logarithmic tightness
estimate for an auxiliary cofactor sum with sieve bounds and a second-moment
count; the earlier manuscript described below counts base triples $(b,s,P)$
with $n=sP$, $p=bsP+1$ prime and $P^2>p$, so that any smaller totient cover
of $n$ would contain a prime $aP+1$ (its Definition 4.1). Third
question: call $p$ a uniqueness prime when $p-1$ is the only $n$ with
$m_n=p$; the claim is that
$\#\{p\le X:p\text{ a uniqueness prime}\}\gg X/(\log X)^{55}$, through
explicit totient identities for a family of $54$ linear forms, a
multidimensional sieve with one rough composite auxiliary value, and a
count over disjoint fibers of $n\mapsto m_n$. The claim was registered on
the erdosproblems.com proof-claims page on 2026-09-23 by David Turturean, who
names GPT-6-Astra Pro as the system used, with earlier work by ChatGPT-5.5-Pro
and Claude; the write-up is the Overleaf document linked above.

**Acceptance.** Plasma AI accepted the three answers on written evidence
on 22 December 2026 UTC. The first two follow from Turturean's
[[problems/arithmetic_functions/E0456/claims/2026_05_04_turturean|May result]]
with the reviewer's correction to (5.37). For the third, Turturean
announced the quantitative bound and outlined the method in the
submission below. Plasma AI reconstructed the proof from that outline.
The linked September manuscript was inaccessible. Its text and the
details of its proof were neither examined nor certified. No priority
claim is made for the reconstruction.

An independent mathematical reviewer (GPT-6) examined both proof
files in full against the quantitative third claim and returned
**refutation-failed** in the
[[problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/report|written review]].
A distinct mathematical grader (GPT-6) in a separate fresh context
confirmed the verdict with a
[[problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/grade|grade of PASS]].
The [[problems/arithmetic_functions/E0456/claims/evidence/verify/uniqueness_primes/_index|review record]]
identifies the unchanged proof frozen at 07:12:16 UTC that day.
The verdict covers the bound for every sufficiently large real $X$
and hence infinitude. The separate May review supplies the other two
answers.

**Submission note.** Posted to erdosproblems.com as a proof claim by David
Turturean (account DavidTurturean) on 23 September 2026, giving "GPT-6-Astra
Pro; earlier work: ChatGPT-5.5-Pro and Claude" as the AI used:

> I claim unconditional answers to all three questions: no, no, and yes. The
> equality set $\{n:m_n=p_n\}$ has positive lower density: for some $c>0$,
> $$
> \#\{n\le x:m_n=p_n\}\ge cx
> $$
> for all sufficiently large $x$. This refutes the first two assertions, which
> have now been autoformalized down to results from literature. The argument,
> which I had posted in Spring of 2026, combines weighted logarithmic tightness
> for an auxiliary cofactor sum with sieve estimates and a second-moment count.
> For the third question, call $p$ a uniqueness prime when $p-1$ is the unique
> positive integer $n$ satisfying $m_n=p$. We(?) prove
> $$
> \#\{p\le X:p\text{ is a uniqueness prime}\}\gg\frac{X}{(\log X)^{55}}.
> $$
> The proof combines explicit totient identities for a family of 54 linear
> forms, a multidimensional sieve with one rough composite auxiliary value, and
> a count using disjoint fibers of $n\mapsto m_n$. No prime-tuple conjecture is
> required anymore, as my previous solution in the comments did. Notes: My
> earlier comment solved the first two questions. The full manuscript now proves
> the third unconditionally. Three fresh simple Pro audits of the corrected
> proof: 1, 2, 3. The Lean repository formalizes the first two answers with ten
> stated literature assumptions. The unconditional third is coming soon. The
> remaining question took a few hours with GPT-6-Astra Pro in a harness.

**Depends on.** In Turturean's May manuscript,
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_1|Theorem 1.1]]
and [[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/corollary_1_2|Corollary 1.2]]
give exactly the density bound and both negative answers above.
The [[problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/report|May manuscript review]]
replaces the upper cutoff in (5.37) on p. 31 by $(\log(2X))^\delta$
for $X<e\le2X$. Its [[problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/grade|grade]]
confirms the conclusions with that correction.
For the third answer the [sieve proof](evidence/assets/uniqueness_primes/sieve.md)
uses D. H. J. Polymath's
[[../library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/theorem_23_vii|Theorem 23(vii)]]
on p. 14 of the journal edition, the
[[../library/integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/prime_number_theorem_p78|prime number theorem]]
on p. 78 and
[[../library/primes/maynard_2015_small_gaps_between_primes/bombieri_vinogradov|Bombieri–Vinogradov in Maynard's formulation]]
on pp. 1–2 of arXiv:1311.4600v3. The review checked these statements
and their applications. It assumes the strict bound $M_{54}>4.00238$
without reproducing Polymath's numerical proof.

**Conditional result.** Infinitude in
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_4|Theorem 1.4]]
assumes Dickson's conjecture for $t,2t+1,8t+1$. The reconstruction
does not use this implication.

**Reconstruction.** The sieve gives $\gg X/(\log X)^{55}$ distinct
composite $n$ in $(X,2X]$ with at least two primes among $36^j n+1$,
$1\le j\le54$. Every prime factor of $n$ and of all 54 other values
exceeds $X^\epsilon$ for some fixed $\epsilon>0$. The zero integral
of the auxiliary factor in the sieve weight preserves the variational
margin and forces the weight to vanish on prime $n$.

The [arithmetic proof](evidence/assets/uniqueness_primes/arithmetic.md)
reproves the criterion of Turturean's
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/lemma_2_3|Lemma 2.3]].
For a prime pair $q'=36^i n+1<p=36^j n+1$, put $h=j-i$. For
$r=2,3$ the proof constructs $C<36^h$ with $\varphi(C)=36^h/r$.
Then $Cq'<p$ and $\varphi(Cq')=(p-1)/r$ for large $X$.
If $p$ fails uniqueness, some prime $r\mid n$ therefore gives
$m_{(p-1)/r}=p$. The indices witnessing failure are distinct for
distinct $p$ and at most $2\cdot36^{54}X/(\log X)^{60}$.
At most 54 input integers give the same larger prime. Removing all
failures leaves $\gg X/(\log X)^{55}$ distinct uniqueness primes at
most $2\cdot36^{54}X+1$, which gives the announced bound by rescaling.

**Formalization.** The linked repository at the commit of
2 September 2026 concerns the May manuscript. By its README, the
first two answers (`erdos_456_questions_one_two`) rest on ten cited
literature results stated as axioms. The third is proved there only
under the Dickson-triple hypothesis
(`erdos_456_question_three_of_dickson`). No build, axiom audit or
statement audit of that repository was made in this corpus. Neither
that development nor the author's reported audits supply acceptance
evidence here.
