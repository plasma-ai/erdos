---
name: problems/diophantine_problems/E0676/claims/2025_09_19_zeraoulia
title: Finiteness of the exceptions by an entropy-sieve method
desc: |
  Zeraoulia's 2025 GRH argument has an error in Theorem 9.9. The claimed
  residue energy contradicts an exact count. The proof leaves finiteness
  unresolved.
authors:
- Rafik Zeraoulia
status: rejected
claim: proved
scope: full
published: 2025-09-19
submitted: 2025-09-20
links:
- url: https://doi.org/10.13140/RG.2.2.14599.05283
  kind: preprint
  date: 2025-09-19
- url: https://www.preprints.org/frontend/manuscript/153f8c91a08173c534c179334635eb24/download_pub
  kind: preprint
  date: 2025-09-22
- url: https://www.erdosproblems.com/forum/thread/676#post-621
  kind: discussion
  date: 2025-09-20
created: 2026-10-07T20:00:46Z
updated: 2026-12-22T05:37:09Z
---

***

**Claim.** The preprint *Entropy-Sieve Methods and Energy Functionals in the
Erdős Problem [Er79] on Quadratic Prime Representations* claims that only
finitely many integers are not of the form $ap^2+b$ with $p$ prime, $a\ge1$
and $0\le b<p$, so that
[[problems/diophantine_problems/E0676/_index|Problem 676]] would have a
positive answer. Its Theorem 9.14 (p. 29) and Theorem 12.2 (p. 35) assume
the Elliott-Halberstam conjecture or "the Generalized Riemann Hypothesis for
Dirichlet L-functions" and conclude that the exceptions are finite.

**Submission note.** Posted to the erdosproblems.com forum by Rafik Zeraoulia
(account Rafikzeraoulia2025) on 20 September 2025:

> Greeting! I would like to share a recent attempt on [79] (quadratic prime
> representations).
>
> In my preprint I introduce an \*\*Entropy--Sieve Method\*\*, which combines
> sieve theory with information-theoretic tools (relative entropy/KL
> divergence and a quadratic energy functional). The key reduction shows that
> finiteness of the exceptional set may follow if one can establish the
> uniformity estimate\[ E_2(P) \;=\; \frac{1+o(1)}{M}, \qquad M=\prod_{p\le Y}
> p^2, \]for the quadratic energy of the residue distribution. A
> change-of-measure argument via KL divergence then transforms this into a
> sharp tail bound for the sieve sum.
>
> What is important here is that this framework isolates precisely the
> analytic input needed: if the above uniformity holds, then the exceptional
> set $E$ (integers with no quadratic prime representation) is finite. In
> other words, only finitely many large integers could fail Erdős's
> representation. This directly addresses the central question of [79]. Our
> numerical experiments further confirm that many large numbers remain outside
> the representable set, showing that unconditional tools do not yet shrink
> $E$ to finite --- highlighting both the sharpness of our reduction and the
> difficulty of the problem.
>
> Thus, our contribution is twofold: (i) it provides a conditional path to
> prove finiteness of $E$ under standard distributional conjectures (EH or
> GRH), and (ii) it clarifies why unconditional finiteness is still out of
> reach, since in practice large integers without representation persist far
> beyond current analytic barriers.
>
> Preprint: ResearchGate link, DOI: 10.13140/RG.2.2.14599.05283.
>
> I would be especially grateful for feedback on two delicate analytic points:
>
> 1. The explicit derivation and control of the divisor-weights $w(q,M)$ in
>    the variance decomposition.
> 2. The uniform lower bound $Q_r \gg 1/M$ required when passing from $\chi^2$
>    divergence to KL divergence.
>
> Any references or suggestions regarding these aspects, or about related
> treatments of primes modulo $p^2$, would be very welcome.

**Covers.** The claimed finiteness would answer the whole question.
The review concerns the deduction from the generalized Riemann
hypothesis (GRH) for Dirichlet $L$-functions in
[Preprints.org v1](https://doi.org/10.20944/preprints202509.1804.v1)
of 22 September 2025. The printed pagination excludes the cover.
The publication date of 19 September 2025 belongs to the ResearchGate
posting.

**Depends on.** The
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|Dirichlet GRH result]]
supplies the hypothesis for this argument. Both readers checked the
statement against the supplied declaration and definition. They
granted the premise without inspecting or replaying its proof.

**Standing.** Rejected. The GRH argument has an error in Theorem 9.9
(p. 24), used in Theorem 9.11, step 3 (p. 25). On 22 December 2026 UTC
the [[problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim/report|independent GPT-6 review]]
returned **proof defective; statement unresolved** for the GRH route
in Theorems 9.14 and 12.2. A second GPT-6 reader in a separate fresh
context confirmed the residue count and the failure of the finiteness
argument and gave the review a
[[problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim/grade|grade of PASS]].
The question of eventual representation remains open.

**Residue count.** For the cutoff $Y=\lfloor\sqrt x/(\log x)^2\rfloor$
in Theorem 9.11, put $M=\prod_{p\le Y}p^2$ and let $R_r$ be the fraction
of integers in $[1,x]$ congruent to $r$ modulo $M$. Theorem 9.9 asserts
Hypothesis 9.8, which requires $M\sum_r R_r^2=1+o(1)$. Yet
$\log M=2\sum_{p\le Y}\log p\asymp Y$, so $M/x\to\infty$. For integer
$x<M$ the $x$ residues are distinct, giving

$$
M\sum_r R_r^2=Mx(1/x)^2=M/x.
$$

Even granting the proposed estimates for primes in reduced classes
cannot change this count of all integers. The block argument in
Theorem 12.2 invokes Lemma 12.1, where the upper bound (4) needs
control conditional on earlier blocks. Small divergences within the
individual blocks give no such control. The review constructs blocks
of the sieve indicators with vanishing individual divergences and
joint divergence bounded away from zero. This contradicts the
$o(1)$ step. Theorem 9.14's Strong Uniformity Hypothesis requires
only $o(\log\log X)$ as the prime cutoff $X$ grows. That estimate
remains unresolved.

**Finiteness.** Theorem 9.11, step 7, passes from bounds on proportions
through $2^k$ to summability of counts, losing the factor $2^k$.
Even summable proportions would allow an infinite set. For the powers
of two the proportions are $(k+1)/2^k$. Borel–Cantelli only controls
how often samples drawn from these ranges land in the set. Theorem
9.14 summarizes the failed argument, and Theorem 12.2 invokes it and
the same inference through Theorem 8.5. The powers of two illustrate
the error without giving a family of exceptions.

**Reading limits.** The
[[problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim/_index|review record]]
identifies the extracts. Both readers missed Theorem 1.2 of Dudek,
Grenié and Molteni [16], present on the second supplied page. The
record checks its statement separately. Neither error above depends
on that theorem. The review excludes the Elliott–Halberstam alternative,
experiments, unrelated unconditional estimates and the 2026 posting.

**Dispute.** A thread post of 2025-12-05 reports that an AI reading (ChatGPT
Pro) flagged potential issues, and it advises waiting until a journal accepts
the paper. A post of 2025-12-26 reports a ChatGPT reading with three
objections. First, the finiteness step, a Borel-Cantelli argument in the
paper's Theorem 6.9, gives at most an average bound. Second, near-independence
of the residues predicts about $x/\log x$ exceptions up to $x$, not finitely
many. Third, the Elliott-Halberstam conjecture and GRH concern primes in
progressions and do not bear on the hypothesis as the paper defines it. The
claimant's later postings predict infinitely many exceptions. A thread post of
2026-05-24 gives a heuristic count of order $x/\log x$, and
[[problems/diophantine_problems/E0676/claims/2026_07_25_zeraoulia|the 2026 write-up]]
conjectures $x^{2/3+o(1)}$ exceptions in the version with any modulus.
