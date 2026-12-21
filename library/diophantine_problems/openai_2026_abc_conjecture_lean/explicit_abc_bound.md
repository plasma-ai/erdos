---
name: diophantine_problems/openai_2026_abc_conjecture_lean/explicit_abc_bound
title: "explicit_abc_bound: an explicit multiplier in the abc inequality"
desc: |
  The comparator statements log_radical_bound and explicit_abc_bound of
  OpenAI's release, an explicit height threshold above which the radical of
  abc exceeds c^(1-eta), and an explicit tower-type multiplier in the abc
  inequality. Claims checked only; nothing was built.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

The comparator file `lean/ComparatorChallenges/EffectiveABC.lean` states, with
each proof left as `sorry`, two theorems in the namespace
`OAI.NumberTheory.ABC.Effective` (lines 59--64 and 67--70); the solution module
`lean/OAI/NumberTheory/ABC/Effective/Main.lean` gives them with the release's
proofs (lines 24--29 and 56--59). Their constants are defined in the comparator
file (lines 19--31), with the same text in the solution's
`ABC/Effective/Statement.lean`:

- `eta δ` is $\eta(\delta)=\delta/(1+2\delta)$;
- `wittLength η` is $W(\eta)=2^{\lceil64000/\eta\rceil}$;
- `digitCount η` is $D(\eta)=2^{W(\eta)^{50}}$;
- `heightThreshold η` is $H(\eta)=2^{D(\eta)^3}$;
- `cutoff δ` is $3^{H(\eta(\delta))}$.

Here $\lceil x\rceil$ is the natural-number ceiling (`⌈x⌉₊`), and
$\operatorname{rad}(n)$ is the product of the distinct primes dividing $n$.

**`log_radical_bound`.** Let $0<\eta<1/2$ be real, and let $a,b$ be coprime
positive integers with $c=a+b$. If $\log c\ge H(\eta)$, then
$(1-\eta)\log c<\log\operatorname{rad}(abc)$, that is,
$\operatorname{rad}(abc)>c^{1-\eta}$.

```lean
theorem log_radical_bound :
  ∀ η : ℝ, 0 < η → η < 1 / 2 → ∀ a b c : ℕ,
    0 < a → 0 < b → a + b = c → Nat.Coprime a b →
    (heightThreshold η : ℝ) ≤ Real.log c →
    (1 - η) * Real.log c < Real.log (radical (a * b * c))
```

**`explicit_abc_bound`.** Let $\delta>0$ be real, and let $a,b$ be coprime
positive integers with $c=a+b$. Then
$c\le\operatorname{cutoff}(\delta)\operatorname{rad}(abc)^{1+\delta}$, where,
written out, $\operatorname{cutoff}(\delta)=
3^{2^{(2^{(2^{\lceil64000/\eta\rceil})^{50}})^3}}$ with
$\eta=\delta/(1+2\delta)$.

```lean
theorem explicit_abc_bound (δ : ℝ) (hδ : 0 < δ) (a b c : ℕ)
    (ha : 0 < a) (hb : 0 < b) (hadd : a + b = c) (hcop : Nat.Coprime a b) :
    (c : ℝ) ≤ (cutoff δ : ℝ) * (radical (a * b * c) : ℝ) ^ (1 + δ)
```

Only $a$ and $b$ are assumed coprime; since $c=a+b$, the triple is then
pairwise coprime. These constants are not those of the manuscript: its
Theorem A (p. 1) bounds $c$ by
$\max\{\operatorname{tow}_6(10^{15}N),\operatorname{rad}(abc)^{1+\varepsilon}\}$
with $N=1+\lceil1/\varepsilon\rceil$ and
$\operatorname{tow}_{j+1}(t)=2^{\operatorname{tow}_j(t)}$, as does Theorem A.1
of *Vojta's conjecture and strong Bombieri–Lang* (p. 96). No statement with
the Lean constants was found in either manuscript. The release's other four
effective statements (`strict_cutoff`, `optimal_multiplier`,
`primrec_maximizers`, `primrec_optimum`) say that triples with $c$ at or
beyond the cutoff have a smaller ratio $c/\operatorname{rad}(abc)^{1+\delta}$
than $(1,1,2)$, that the least multiplier is attained below the cutoff, and
that for rational $\delta=p/q$ with $p,q>0$ primitive recursive functions of
$(p,q)$ give the cutoff, the list of all maximizing triples, the optimum's
$q$th power as a rational number, and $\lfloor2^n\cdot\text{optimum}\rfloor$
for every $n$; they were read as statements only.

**Source.** OpenAI's mathematics release, <https://github.com/openai/math>,
commit `d8a83e95f2784780115951f4e26343f0de305676`: the comparator file and its
configuration `EffectiveABC.json` (solution module
`OAI.NumberTheory.ABC.Effective.Main`, permitted axioms `propext`,
`Quot.sound`, `Classical.choice`), the solution module named above, and the
catalog `lean/formalization.yaml`, which lists both declarations under
`status.main_results`. The manuscript's Theorem A is in *The abc conjecture*,
`build/main.tex` lines 128--137, with its proof in Section 13.2 (lines
4996--5073, pp. 59--60). Provenance and attestations are on
[[diophantine_problems/openai_2026_abc_conjecture_lean/_index|the card]].

**Read status.** Claims checked: both statements and the five definitions were
read clause by clause in the comparator file and in the solution module and
compared; the manuscript's Theorem A and the Vojta manuscript's Theorem A.1
were read as statements. The proofs were followed one level down and no
further. Nothing was built, replayed or run through
Comparator here, and nothing here is independently reviewed.

## Proof pointer

In the solution module, `log_radical_bound` is
`Rational.log_radical_bound_of_nonvanishing Line.nonvanishing one_target`;
the module's docstring says that nonvanishing on the line and a one-target
obstruction give a strict radical bound at each height beyond the threshold.
`effective_abc` is `effective_abc_of_log_radical_bound log_radical_bound`, and
`explicit_abc_bound` is its field `bound`.

The step from the first theorem to the second is elementary; it is set out
here and not taken from the release. If $c\ge\operatorname{cutoff}(\delta)$,
then $\log c\ge H(\eta)\log3>H(\eta)$, so $\log\operatorname{rad}(abc)>
(1-\eta)\log c$, and $1/(1-\eta)=(1+2\delta)/(1+\delta)\le1+\delta$ gives
$c<\operatorname{rad}(abc)^{1+\delta}$. If $c<\operatorname{cutoff}(\delta)$,
the bound holds because $\operatorname{rad}(abc)\ge1$. Since
$\eta(\delta)<1/2$ for every $\delta>0$, the first theorem applies.

The manuscript derives its Theorem A from two results of the Vojta
manuscript, its Theorem A (a computable multiplier) and its Theorem A.1 in
Appendix A (the explicit threshold), applied on the projective line marked at
$0,1,\infty$ to the point $[a:c]$. The
docstring of `ABC/Effective/Main.lean` instead cites Theorem A of a title,
*Effective abc and exceptional hypersurfaces for higher sums*, that is not
among the release's manuscript folders at the commit read.

## Dependencies

Inside the release: `OAI.NumberTheory.ABC.Effective.Line.Nonvanishing`,
`OAI.NumberTheory.ABC.Effective.OneTarget` and the modules of
`ABC/Effective/Rational`, with an import closure of 569 modules (the card gives
its make-up), on Mathlib at the revision the card names. No input from outside
the release, Mathlib and Lean's own libraries is imported.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0368/_index|Problem 368]]:
  `log_radical_bound` at $(a,b,c)=(n,1,n+1)$ gives
  $\operatorname{rad}(n(n+1))>(n+1)^{1-\eta}$ once $\log(n+1)\ge H(\eta)$, a
  lower bound for the radical from which a lower bound for the largest prime
  factor $F(n)$ of $n(n+1)$ follows; the release does not state one;
  unrefereed.
- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]:
  [[factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|Kosters]]'s
  Lean derivation of $f(n)\to\infty$ takes its abc hypothesis from the
  statement of `explicit_abc_bound` in the comparator challenge file, where
  its proof is `sorry`; unrefereed.
