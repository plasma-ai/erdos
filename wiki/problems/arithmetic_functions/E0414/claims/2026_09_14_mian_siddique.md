---
name: problems/arithmetic_functions/E0414/claims/2026_09_14_mian_siddique
title: Mian and Siddique's certificate that all pairs below 10^8 coalesce
desc: |
  Mian and Siddique's September 2026 preprint claims a Lean 4 proof, by
  certificates evaluated in the kernel, that any two positive integers below
  $10^8$ have a common iterate under $n+\tau(n)$. A finite range leaves the
  problem open, and neither Lean development has been built here.
authors:
- Ibrahim Mian
- Shayaan Siddique
status: claimed
claim: proved
scope: partial
published: 2026-09-14
submitted: null
links:
- url: https://github.com/ibrahimmian36/hastatus/releases/tag/v1
  kind: formalization
  date: 2026-09-13
- url: https://arxiv.org/abs/2609.22298v1
  kind: preprint
  date: 2026-09-14
- url: https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2609.22298
  kind: formalization
  date: 2026-12
created: 2026-12-05T22:05:36Z
updated: 2026-12-05T22:05:36Z
---

***

**Claim.** Any two positive integers $a,b<10^8$ have a common iterate under
$h(n)=n+\tau(n)$: there are $i,j\ge0$ with $h^{[i]}(a)=h^{[j]}(b)$. This is
Theorem 4.1 of I. Mian and S. Siddique, *Kernel-Checked Frontier
Certificates for Erdős Problem 414*, arXiv:2609.22298v1, submitted
2026-09-14, stated for $N=10^5,10^6,10^7,10^8$, of which $N=10^8$ contains
the others; the library restates it on
[[../library/arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/theorem_4_1|its result page]].
Equal iterates with $i,j\ge0$ give equal iterates with $i,j\ge1$, the
indexing of the problem's statement, by one more step of $h$. The proof is a
certificate built on a window form of Li's frontier lemma: every orbit
started below $N$ has a point among the $\lceil2\sqrt N\rceil$ integers just
below $N$, so it suffices that the orbits leaving those integers merge. By
the paper's Table 2 (p. 4), the certificate at $N=10^8$ gives $\tau$ at the
$20000$ window integers and at $24530$ orbit points above $10^8$, after which
every one of those orbits has reached $100180126$. The authors state that
their Lean 4 development, in release `v1` of their repository, proves the
theorem by evaluating this certificate in the Lean kernel with
`decide +kernel`, under an axiom gate that admits only `propext`,
`Classical.choice` and `Quot.sound`. The paper's declaration of AI use says
that Anthropic's Claude (Fable 5.1) was used throughout the work, including
to write its programs.

**Covers.** The pairs of starting values below $10^8$ in
[[problems/arithmetic_functions/E0414/_index|Problem 414]]: each such pair
has a common iterate. A smaller range was recorded before. An unsigned
comment of [OEIS A096335](https://oeis.org/A096335), an entry credited to
Jason Earls (28 June 2004) and read on 2026-12-05, reads: "Conjecture: For
any positive integer starting value n, iterations of n -> n + tau(n) will
eventually join A064491 (verified for all n up to 50000)." Since A064491 is
the orbit of $1$, every two starting values up to $50000$ have a common
iterate by that computation. The paper does not cite that range. No finite
range answers the problem: a counterexample is a pair whose orbits never
meet, and the claim implies only that at least one member of such a pair
lies in a component with no positive integer below $10^8$ (the paper's
Section 5, item 1, p. 4). The unrestricted question stays open.

**Depends on.**
[[../library/arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/theorem_4_1|Theorem 4.1]],
whose read status its page records, and the certificate data of the
authors' repository. Nothing in this wiki.

**Formalization.** Two Lean developments state the theorem, and neither has
been built or replayed here, so the page lists no `formalized` evidence. The
authors' own is in release `v1` of their repository (the first link); the
build and axiom-audit logs that the paper says it holds were not read. The
other (the third link) is the formalization of this paper in Google
DeepMind's collection of AI-generated Lean formalizations of research
papers, published in December 2026 and read on 2026-12-05; its metadata
names Google DeepMind and the
model Gemini 4 and gives its review status as "agent-reviewed". Its theorem
`coal_below_1e8` states the claim for positive natural numbers below
`10 ^ 8`, its certificate is held in its Lean files and checked by
`decide +kernel`, and a search of its import from the collection's shared
library found no megatheorem; the
[[../library/arithmetic_functions/mian_2026_kernel_checked_frontier_certificates_erdos_problem_414/_index|source card]]
gives the details. Because it formalizes this paper's result, it is a link
on this page and not a claim of its own.

**Dating.** The page is dated 14 September 2026 by the submission of arXiv
v1 (the second link), at 15:07 UTC, the first day on which the work can be
shown to have been public. Release `v1` of the authors' repository (the
first link), which the paper names as holding its Lean sources and
certificates, is recorded a day earlier: GitHub's record of the release, read
on 2026-12-05, gives its publication at 22:20 UTC on 13 September 2026 and
the repository's creation in the same minute, and does not show whether the
repository was public on that day. The repository's commit "Erdős 414:
kernel-checked frontier certificates to 10^8" is dated 21:54 UTC on 13
September; a commit date shows when a file was written, not when it was
public.

**Standing.** Claimed. The preprint is not refereed, no outside review of it
is known, and neither Lean development has been built or replayed here, so
the claim is not accepted and the page lists no evidence. Being partial, it
would leave the problem open even if accepted.
