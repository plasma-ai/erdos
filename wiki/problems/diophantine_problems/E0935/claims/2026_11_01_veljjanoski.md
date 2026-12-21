---
name: problems/diophantine_problems/E0935/claims/2026_11_01_veljjanoski
title: Veljjanoski's Lean proof of the infinite limsup
desc: |
  Daniel Veljjanoski claims that $Q_2(n(n+1)\cdots(n+\ell))/n^2$ has
  infinite limsup for every $\ell\ge2$, using a Pell solution with a large
  power of three in $n+1$.
authors:
- Daniel Veljjanoski
status: claimed
claim: proved
scope: partial
settles:
- limsup
published: 2026-11-01
submitted: 2026-11-01
links:
- url: https://github.com/veljjanoski/formal-conjectures-proofs/blob/03e17cd05ef4d72abf00c889294efcfe9feb0d5f/FcProofs/Erdos935.lean
  kind: formalization
- url: https://github.com/veljjanoski/erdos935-palomar
  kind: formalization
  date: 2026-11-01
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-11-01-000027&version=1
  kind: record
  date: 2026-11-01
created: 2026-12-20T02:40:53Z
updated: 2026-12-20T02:40:53Z
---

***

**Claim.** Daniel Veljjanoski claims a Lean proof of the second assertion of
[[problems/diophantine_problems/E0935/_index|Problem 935]]. For each integer
$\ell\ge2$ and real $C$, arbitrarily large $n$ satisfy
$Q_2(n(n+1)\cdots(n+\ell))>Cn^2$.

**Submission note.** Palomar registered PALOMAR-2026-11-01-000027, version 1,
on 1 November 2026. It identifies the submitter as the maintainer of
`veljjanoski/erdos935-palomar` and gives no account name. Its abstract reads

> For the powerful part Q_2(m) of m, this formalization proves that limsup
> Q_2(n(n+1)...(n+l))/n^2 is infinite for every l >= 2 (the second question of
> Erdős Problem 935), and at least 1 for every l >= 1 (a consequence of a
> result of Mahler noted by Erdős). Both use solutions of the Pell equation
> x^2 = 8y^2 + 1.

**Covers.** The infinite limsup only. The eventual upper bound and the
limit after division by $n^{\ell+1}$ are outside the claim.

**Depends on.** Veljjanoski's
[[../library/diophantine_problems/veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers/erdos_935_parts_ii|Pell construction]]
sets $n=x-1$ for $x^2-8y^2=1$. This puts the large prime power in the
middle factor.

**Related work.** The
[[problems/diophantine_problems/E0935/claims/2026_01_29_feng|construction reported by Feng and coauthors]]
sets $n=8y^2$ and seeks a large square factor in $n+2$.

**Dating.** The earlier `FcProofs/Erdos935.lean` commit is dated 30 October
2026. Its public posting date is unknown. The first documented public date
is the registration on 1 November, also used for `submitted`.

**Standing.** Claimed. Palomar reports verification with `nanoda` and
`con-ron` on 1 November 2026 at 13:09 UTC. The statement and proof steps
were read on 2026-12-20. The Lean development was not rebuilt or replayed
here.
