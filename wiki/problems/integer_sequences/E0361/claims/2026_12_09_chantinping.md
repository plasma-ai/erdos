---
name: problems/integer_sequences/E0361/claims/2026_12_09_chantinping
title: The lower limit at every positive real cutoff
desc: |
  The project under the account ChanTinPing claims an explicit lower limit
  for every positive real cutoff and combines it with the known upper
  limit.
authors: []
status: claimed
claim: proved
scope: partial
published: 2026-12-09
submitted: null
links:
- url: https://github.com/ChanTinPing/Erdos-361/blob/a38a1eef97dee85f04db2d99a90a4cf3857c71c7/paper/main.pdf
  kind: preprint
  date: 2026-12-09
- url: https://github.com/ChanTinPing/Erdos-361/tree/a38a1eef97dee85f04db2d99a90a4cf3857c71c7/lean
  kind: formalization
  date: 2026-12-09
created: 2026-12-17T10:01:00Z
updated: 2026-12-17T10:01:00Z
---

***

**Claim.** The manuscript *The lower envelope for forbidden subset sums in a
linear interval* under the account ChanTinPing claims a formula for
$B(c)=\liminf f_c(n)/n$ in [[problems/integer_sequences/E0361/_index|Problem 361]]. For $0<c\le1/4$ and $m=\lceil1/c\rceil$ it gives
$\max\{1/(m(m+1)),c-1/m\}$. It lists twelve pieces up to $1/2$, uses
$B(c)=c-1/2+B(1-c)$ for $1/2<c<1$ and gives $c-1/2$ for $c\ge1$.

**Covers.** The manuscript claims convergence to $B(c)$ on every sequence
tending to infinity on which each fixed positive integer eventually divides
the target. Its Lean project combines this with Matijasevick's upper limit.
Up to one quarter the formula matches the earlier lower bound of
[Adenwalla](https://www.erdosproblems.com/forum/thread/361#post-962).
The two endpoints do not determine the exact counts.

**Dating.** The [manuscript and Lean development](https://github.com/ChanTinPing/Erdos-361/commit/be7603b17cb427225108d5f8cf4861fe24badebc)
appeared on 9 December 2026. The manuscript names no author.

**Standing.** The claim is unrefereed. No independent verification is
recorded here.

**Depends on.** Nothing in this wiki.
