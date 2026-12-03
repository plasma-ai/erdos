---
name: problems/diophantine_problems/E0676/claims/2025_09_19_zeraoulia
title: Finiteness of the exceptions by an entropy-sieve method
desc: |
  A 2025 preprint by Rafik Zeraoulia claims that only finitely many integers
  lack the form. It derives this from the generalized Riemann hypothesis for
  Dirichlet $L$-functions, which is a theorem, by a derivation that is
  unchecked and that the erdosproblems.com thread disputes.
authors:
- Rafik Zeraoulia
status: claimed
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
updated: 2026-11-25T11:12:42Z
---

***

**Claim.** The preprint *Entropy-Sieve Methods and Energy Functionals in the
Erdős Problem [Er79] on Quadratic Prime Representations* claims that only
finitely many integers are not of the form $ap^2+b$ with $p$ prime, $a\ge1$
and $0\le b<p$, so that
[[problems/diophantine_problems/E0676/_index|Problem 676]] would have a
positive answer. Its Theorem 9.14 (p. 29) and Theorem 12.2 (p. 35) assume
the Elliott-Halberstam conjecture or "the Generalized Riemann Hypothesis for
Dirichlet L-functions" and conclude that the exceptions are finite. The
generalized Riemann hypothesis for Dirichlet $L$-functions is a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]), so
the claim rests on no unproved hypothesis, only on the preprint's own
derivation, which is unrefereed and has not been checked here. Page numbers
are those of version 1 on Preprints.org (posted 22 September 2025, 39 pages).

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

**Argument.** The preprint reaches the finiteness through its Strong
Uniformity Hypothesis, which says that the residues of $n$ modulo the squares
of small primes are distributed almost independently, as measured by a
quadratic energy $E_2(P)$ of the residue counts modulo $M=\prod_{p\le Y}p^2$
and a relative entropy $D(P\|Q)$. Three things it prints bear on its
derivation of that hypothesis from the generalized Riemann hypothesis. Step 6
of the outline in its Section 6.4 (p. 11) says "We conjecture that" a strong
form of the Elliott-Halberstam conjecture or the generalized Riemann
hypothesis "would suffice to establish the required entropy growth", and
Remark 6.10 (p. 14) calls the Strong Uniformity Hypothesis "sharper than"
both. The preprint says (p. 29) that its Theorem 9.9 is "the only place where
the conjectures are invoked", and it gives Theorem 9.9 a proof sketch, not a
proof. Section 9.7 (p. 24) says that for $Y\asymp\sqrt x$ the modulus $M$ has
size $\exp(2\sqrt x/\log x)$, "astronomically larger than $x$", and that when
$M\gg x$ the divergence $D(P\|Q)$ "is infinite". Theorem 9.9, on the same
page, asserts under either hypothesis that $E_2(P)=(1+o(1))/M$, which the
preprint equates with $D(P\|Q)=o(1)$, for every $Y\le\sqrt x/(\log x)^A$ with
$A>0$ fixed. Its proof sketch, for the generalized Riemann hypothesis, sums
the pointwise bound $|\Delta(x;q,a)|\ll x^{1/2}\log(qx)$ for primes in
progressions over the residues and over the divisors $q$ of $M$; for the
Elliott-Halberstam conjecture it writes
"$q\le M\le\exp(2\sqrt x/\log x)=x^{o(1)}$".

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
conjectures $x^{2/3+o(1)}$ exceptions in the version with any modulus. No
acceptance evidence is on record: there is no journal publication, review or
formalization, and Bloom's catalog labeled the problem OPEN.

**Depends on.**
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|The
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]],
which gives the hypothesis of the preprint's Theorems 9.14 and 12.2;
otherwise the claim rests on the preprint alone.
