---
name: factorials_binomials/mahajan_2026_suranyi_conjecture/suranyi
title: "Surányi's conjecture for two factorials"
desc: |
  Mahajan claims a singleton solution set after excluding $n=a+1$ and ordering
  $a\ge b$.
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:10:44Z
---

***

## Statement

For natural numbers $n,a,b$ with $1<n$, $1<b\le a$ and $a+1\ne n$,
the equation $n!=a!\,b!$ holds if and only if $(n,a,b)=(10,7,6)$.

**Source.** `Erdos373.erdos_373.variants.suranyi` in `Challenge.lean`
and `Solution.lean` of [[factorials_binomials/mahajan_2026_suranyi_conjecture/_index|Mahajan's repository]].

**Read status.** Claims checked. The target and the solution's reduction to
`Suranyi.suranyi_complete` were read as text. No Lean build was run.

## Proof pointer

Since $b!\ge2$, the equation forces $a<n$. Excluding $a+1=n$ gives
$a+2\le n$. The solution invokes `Suranyi.suranyi_complete` with the
smaller index first, reverses the order and checks the converse directly.

## Dependencies

`SuranyiProof.Suranyi`, including the imported Beal development and
the finite checks described in the README.

## Bears on

- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]] in the case $k=2$.
