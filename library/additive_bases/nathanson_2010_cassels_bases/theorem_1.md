---
name: additive_bases/nathanson_2010_cassels_bases/theorem_1
title: "Theorem 1 (p. 2): an asymptotic basis of order h has A(x) >> x^(1/h) and a_k << k^h"
desc: |
  Nathanson's lower bound for an asymptotic basis A of order h: its counting
  function is at least a constant times x^(1/h) for large x, and its kth element
  is at most a constant times k^h.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Theorem 1, p. 2 (proof pp. 2--3), of Melvyn B. Nathanson,
*Cassels bases*, arXiv:0905.3144v1, as identified on the
[[additive_bases/nathanson_2010_cassels_bases/_index|source card]].

## Statement

Setting (pp. 1--2). $A(x)$ counts the positive elements of $A$ up to $x$. A
set $A$ of nonnegative integers is an asymptotic basis of order $h$ when all
but finitely many nonnegative integers are sums of exactly $h$ elements of
$A$, repetitions allowed, and a basis of order $h$ when all of them are.

**Theorem 1** (p. 2). Let $h\ge2$ and let $A=\{a_k\}_{k\ge1}$ be a strictly
increasing sequence of nonnegative integers. If $A$ is an asymptotic basis of
order $h$, then $A(x)\gg x^{1/h}$ for all sufficiently large $x$, and
$a_k\ll k^h$ for all $k\ge1$. If $A$ is a basis of order $h$, the first bound
holds for all $x\ge1$.

The paper then calls an asymptotic basis of order $h$ thin when also
$A(x)\ll x^{1/h}$ (p. 3).

## Proof pointer

Pp. 2--3. If every integer in $[n_0,n]$ is a sum of $h$ elements of $A$, all
of them at most $n$, then counting the multisets of $h$ elements from the at
most $A(n)+1$ elements of $A\cap[0,n]$ gives
$n+1-n_0\le\binom{A(n)+h}{h}<(A(n)+h)^h/h!$, hence $A(n)\gg n^{1/h}$.
Taking $x=a_k$, where $A(a_k)\le k$, gives $a_k\ll k^h$.

**Read status.** Claims checked: the statement was read clause by clause on
p. 2 and the proof read through on pp. 2--3. Nothing here is independently
reviewed.

## Dependencies

None.

## Bears on

- [[../wiki/problems/additive_bases/E0326/_index|Problem 326]]: for an
  asymptotic basis of order $2$, $a_k\ll k^2$, so a limit of $a_k/k^2$ is
  finite when it exists; the problem asks whether a minimal basis can have it
  positive, which forces $A(x)\sim c^{-1/2}\sqrt x$, so that the basis is
  thin with a regular counting function.
