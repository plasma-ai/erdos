---
name: diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global
title: "Cyclic.Global: a height inequality for pairs of algebraic numbers"
desc: |
  The definition Cyclic.Global of OpenAI's Lean development for Beal's
  conjecture, a bound for a weighted sum of local gains at the primes by an
  archimedean size plus a constant, and the declarations that derive and use
  it. Claims checked only; nothing of the release was built.
created: 2026-12-19T00:39:02Z
updated: 2026-12-20T02:22:02Z
---

***

## Statement

`Cyclic.Global` is a definition in
`lean/OAI/NumberTheory/Beal/Cyclic/Global.lean` (lines 38--59): a proposition,
not a theorem. It takes a predicate `Local` for
the local gains, and the development uses it with `Local := Shape.Local`
(`Cyclic/Local.lean`, lines 40--55). Read in ordinary notation, with
$v_p(p)=1$ and $\overline{\mathbb Q}$ the algebraic closure of $\mathbb Q$, it
says the following.

There are two shapes: the square, with $n=2$ and $e=0$, and the hexagon, with
$n=3$ and $e=1$. Take a shape, an algebraic number $w$ with $w^2+ew+1=0$ (a
primitive fourth root of unity for the square, a primitive cube root of unity
for the hexagon), a finite set $R\subset\overline{\mathbb Q}$, a finite
nonempty family of pairs $(a_i,b_i)$ of algebraic numbers, reals $q$ and $A$,
and functions $g$ and $\mathrm{cap}$ on the primes, each nonzero at finitely
many primes. Suppose that:

1. $R$ contains none of $0$, $1$, $-1$, and is *inverse-stable*: for
   $t\in R$ and every automorphism $\sigma$ of $\overline{\mathbb Q}$,
   $\sigma(t)\in R$ if $\sigma(w)=w$ and $\sigma(t)^{-1}\in R$ if
   $\sigma(w)\ne w$;
2. every ratio $a_i/b_i$ lies in $R$, and $q>1$;
3. (archimedean term) for every $i$ and every embedding
   $\sigma:\overline{\mathbb Q}\to\mathbb C$,
   $\log\bigl(|\sigma(a_i)|^{2/n}+|\sigma(b_i)|^{2/n}\bigr)\le A$;
4. (local gains) for every prime $p$ and every embedding $\sigma$ of
   $\overline{\mathbb Q}$ into an algebraic closure of $\mathbb Q_p$ there are
   reals $d_i$ such that, with
   $\mu_i=\tfrac2n\min\{v_p(\sigma(a_i)),v_p(\sigma(b_i))\}$, each $i$ has
   $\mathrm{Local}(s,p,q,\sigma(a_i)/\sigma(b_i),d_i)$ and
   $\mu_i\le\mathrm{cap}(p)$, and $g(p)$ is at most the mean of the numbers
   $d_i+\mu_i$;
5. $9+\sum_p\mathrm{cap}(p)\log p\le A$.

Then

$$
\sum_p g(p)\log p\le A+\delta_s+\max\Bigl\{0,\log\frac{n|R|}{2}+B(q)\Bigr\},
$$

where $\delta_s=\log\sqrt{4-e^2}$ ($\log2$ for the square, $\tfrac12\log3$ for
the hexagon) and
$B(q)=2\log q+2\bigl(\tfrac{q}{q-1}\log q-\log(q-1)\bigr)-4.83$. The docstring
of `budget` says that $-4.83$ is a numerical upper bound for
$-2\gamma-2\log(2\pi)$.

So the weights $g(p)$ are lower bounds, prime by prime, for the mean local
gain of the points $(a_i:b_i)$ of the projective line, and $A$ bounds their
size at every complex embedding. The inequality bounds the weighted sum of the
gains by that size plus a constant depending only on the shape, $|R|$ and $q$.

**The local gains.** Write $x=\sigma(a_i)/\sigma(b_i)$. A *jet* (`Jets.lean`)
is a map $D$ from an algebraic closure of $\mathbb Q_p$ to $\mathbb C_p$ with
$|D(u+v)-D(u)-D(v)|_p\le\max\{|u|_p,|v|_p\}$ and
$|D(uv)-uD(v)-vD(u)|_p\le|u|_p|v|_p$. Put $\mathrm{wild}=1$ if $p=n$ and $0$
otherwise; $\mathrm{vd}=\mathrm{wild}$ for the square and $\mathrm{wild}/2$ for
the hexagon. A flag is *short*, with sign $\epsilon=+1$, or *long*, with
$\epsilon=-1$; the test at a flag measures how close $x$ is to $\epsilon$. Put
$\mathrm{vf}=\mathrm{vd}$ for a short flag, $\mathrm{vd}/2$ for a long flag of
the square and $0$ for a long flag of the hexagon, and
$\mathrm{depth}(m)=m-\mathrm{wild}+\mathrm{vd}-2\,\mathrm{vf}$. The flag weight
$\ell$ (`weightLog`) is $0$ and $\tfrac12\log2$ for the short and long flags of
the square, and $\tfrac14\log\tfrac43$ and $\tfrac14\log12$ for those of the
hexagon. Then $\mathrm{Local}(s,p,q,x,\mathrm{gain})$ holds in
three cases:

- *inactive*: $v_p(x)=m$ exactly and $v_p(D(x))\ge m-D_0$ for every jet, with
  $D_0\ge0$, and
  $\mathrm{gain}\le\min\{-\mathrm{vd},\ \mathrm{vd}-\mathrm{wild}-D_0+|m|/n\}$;
- *active*: for a flag of sign $\epsilon$, $v_p(x-\epsilon)\ge m$ and
  $v_p(D(x-\epsilon))\ge m-1$ for every jet, with $\mathrm{vd}<m-\mathrm{wild}$;
  then for reals $c,d$ with $c\le\mathrm{depth}(m)$,
  $d\le\mathrm{depth}(m)-1$ and $0\le d\le c$,
  $\mathrm{gain}\le2\,\mathrm{vf}+2(e^{-\ell/2}\sqrt{q\,d(2c-d)}-c)/(q-1)$;
- *light*: the same contact, and
  $\mathrm{gain}\le2\,\mathrm{vf}+\min\{0,\mathrm{depth}(m)-1\}$.

Away from $p=n$ all of $\mathrm{wild}$, $\mathrm{vd}$ and $\mathrm{vf}$ vanish,
the inactive case gives no positive gain, and a positive gain needs $x$ to be
$p$-adically close to $1$ or to $-1$.

**How the Brocard claims specialize it.** Version 2 of Berish's note
(Section 2.1) states the case it uses: the hexagon, $q=31/8$, an integer $X$
with $z^2=X$, the two pairs $(z,1)$ and $(-z,1)$, so that
$R=\{z,-z,z^{-1},-z^{-1}\}$, $\mathrm{cap}=0$ and
$A=\tfrac13\log|X|+1$. Its Proposition 2 is the resulting bound
$\sum_p g(v_p(X),v_p(X-1))\log p\le\tfrac13\log|X|+5$ for $\log|X|\ge27$, with a
weight $g$ that it defines. Applied to $X=(m+1)/2$ and to $X=-(m-1)/2$ when
$n!+1=m^2$, the pair $(|X|,|X-1|)$ is $\bigl((m+1)/2,(m-1)/2\bigr)$ in the
first case and the same two consecutive integers in the other order in the
second. That is the note's statement of what it applies, recorded here as its
own.

The declarations, as the source gives them:

```lean
def Global (Local : LocalPred) : Prop :=
  ∀ (s : Shape) (w : Qbar) (R : Finset Qbar)
    {ι : Type} [Fintype ι] [Nonempty ι]
    (a b : ι → Qbar) (q A : ℝ) (g cap : Nat.Primes → ℝ),
    s.Root w →
    inverseStable w R →
    (∀ t ∈ R, t ≠ 0 ∧ t ≠ 1 ∧ t ≠ -1) →
    (∀ i, a i / b i ∈ R) →
    1 < q →
    g.HasFiniteSupport → cap.HasFiniteSupport →
    (∀ i (σ : Qbar →+* ℂ),
      log (‖σ (a i)‖ ^ ((2:ℝ)/s.n) + ‖σ (b i)‖ ^ ((2:ℝ)/s.n)) ≤ A) →
    (∀ (p : Nat.Primes) (σ : Qbar →+* PadicAlgCl p.val),
      ∃ d : ι → ℝ,
        (∀ i, Local s p q (σ (a i) / σ (b i)) (d i) ∧
          s.padMin (σ (a i)) (σ (b i)) ≤ cap p) ∧
        Fintype.card ι * g p ≤
          ∑ i, (d i + s.padMin (σ (a i)) (σ (b i)))) →

    9 + primeSum cap ≤ A →
    primeSum g ≤
      A + s.delta + max 0 (log ((s.n : ℝ) * R.card / 2) + budget q)
```

```lean
-- Cyclic/Bridge.lean, lines 35--36
public theorem global_of_spectral (hsi : SpectralInequality) (hlb : LocalBridge) :
    Global Shape.Local := by

-- SpectralBound/Inequality.lean, line 21
public theorem inequality : SpectralInequality := by

-- Cyclic/LocalEstimate.lean, line 88 (in a public section)
theorem localBridge : LocalBridge := by

-- Main.lean, line 36, inside the proof of `conjecture`
  have height := global_of_spectral @Spectral.inequality localBridge
```

**Source.** OpenAI's mathematics release, <https://github.com/openai/math>,
commit `d8a83e95f2784780115951f4e26343f0de305676`, files under
`lean/OAI/NumberTheory/Beal`: `Cyclic/Global.lean`, `Cyclic/Cover.lean`,
`Cyclic/Local.lean`, `Jets.lean`, `Cyclic/Bridge.lean`,
`Cyclic/LocalBridge.lean`, `Cyclic/LocalEstimate.lean`, `Spectral.lean`,
`SpectralBound/Inequality.lean`, `Cyclic/DegreeSix.lean`,
`Cyclic/DegreeSixBound.lean` and `Main.lean`; and the manuscript *Beal's
conjecture and primes of order three* (December 14, 2026 edition), Section 4.
Provenance and attestations are on
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|the card]].

**Read status.** Claims checked: the definition and the declarations named
here were read in the Lean source at the commit above, and a text search of the
whole Lean tree located every use of `global_of_spectral` and `localBridge`.
The proofs of `Spectral.inequality` and `localBridge` were not followed below
their first lines. Nothing of the release was built, replayed or run through
Comparator here, and nothing here is independently reviewed. The replay of
Hartley's Lean tree on 2026-12-20
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt|receipt]])
compiled that tree's port of these files to Lean `v4.35.0-rc2` and checked
its own 18 theorems; it files no record that this declaration lies in their
closures.

## Proof pointer

No theorem of the release has the type `Global Shape.Local` without
hypotheses. `global_of_spectral` assumes two propositions. `SpectralInequality`
(`Spectral.lean`, lines 129--131) says that every input `s` over a Galois,
totally complex number field satisfies its bound `s.Bound`.
`LocalBridge` (`Cyclic/LocalBridge.lean`, lines 37--49) says that each case of
`Shape.Local` at a prime yields a flag whose contribution meets the conditions
`Credible` and a bound on the height correction `corr` at that prime. The proof
of `global_of_spectral` takes an $n$th root $z_i$ of each $a_i/b_i$, passes to
a finite Galois extension of $\mathbb Q$ containing $w$ and all $a_i$, $b_i$,
$z_i$ (totally complex because it contains $w$), and applies `field_bound`.
The theorem `Spectral.inequality` proves the first hypothesis, and
`localBridge`, by cases on `inactive`, `active` and `light`, the second.

A text search of the Lean tree at the commit above finds `global_of_spectral`
and `localBridge` used in one place only: line 36 of `Main.lean`, inside the
proof of `OAI.NumberTheory.Beal.conjecture`, where the local fact `height` is
the term `global_of_spectral @Spectral.inequality localBridge`. That term is
built from public declarations and has the type `Global Shape.Local`, but the
release names no declaration for it. Every other declaration that needs the
inequality takes it as a hypothesis `Global Shape.Local`: the theorems
`degreeSix_of_global` (`Cyclic/DegreeSixBound.lean`, line 316),
`degreeTwelve_of_global` (`Cyclic/DegreeTwelveEstimate.lean`, line 45),
`via_global` (`Cyclic/DegreeTwelveBound.lean`, line 192), `rationalBounds`
(`Cyclic/Rational.lean`, line 179), `bound_norm` (`TwoCubes/Height.lean`, line
281), `exclude33k` (`TwoCubes/Main.lean`, line 25) and `bound`
(`Cyclic/FiberGlobal.lean`, line 144), and private lemmas in the same files.
`Main.lean` passes `height` to `rationalBounds`, `degreeSix_of_global`,
`degreeTwelve_of_global` and `exclude33k`.

`degreeSix_of_global` applies the hypothesis in the hexagonal case with
$q=4$ and a single pair, built from square roots of the signed terms of a
primitive sum, and concludes the structure `DegreeSix`
(`Cyclic/DegreeSix.lean`, lines 25--29): for a primitive sum of an $a$-full,
a $b$-full and a $3$-full term $A$, $J$, $C$ and tabulated weights $i$, $j$
(for $a,b\in\{4,5,7,11\}$),
$i\log A+j\log J\le\max\{\tfrac13\log\mathrm{Ht},10\}+2.333$, where
$\log\mathrm{Ht}$ is the development's `logHt A J C`.

```lean
public theorem degreeSix_of_global (hg : Global Shape.Local) : DegreeSix where
```

**The manuscript.** The release pairs `Global` with no statement of the
manuscript, and the manuscript does not state an inequality in this form.
Read side by side, the nearest statements are in Section 4. Equation (4.3)
(p. 14), "Comparison at a single point", bounds
$\sum_p\sum_{v\mid p}n_vg_v\log p$ by $h(P)+\Phi$ for a point $P$ in a fiber of
the cover $D$ or $X$, deduced from Theorem 3.3 of the companion manuscript on
absolute spectral height inequalities. Equation (4.4) bounds $\Phi$ by
$f_D=-.256040$ on $D$ and $f_X=-.31891$ on $X$, and Equation (4.6) (p. 15)
averages the comparison over the fiber. Those statements concern the covers of
degree six and twelve of Section 3; `Global` is stated for the square and
hexagonal shapes, and `lean/docs/385.md` says that the Lean proof of Beal's
conjecture differs from the manuscript's.

## Dependencies

Inside the release: `Spectral.inequality` and the modules it imports, among
them the `Gauss`, `WindowPrice`, `Calibration` and `JetBounds` folders of the
Beal development, and the local estimates of `Cyclic/LocalEstimate.lean` and
`Cyclic/LocalInactive.lean`. The import closure of the solution module
`OAI.NumberTheory.Beal.GCD` (924 modules) also reaches modules of
`OAI/NumberTheory/Transcendence` and
`OAI/NumberTheory/ExtendedRiemannHypothesis`; the card gives its make-up.
Mathlib is at the revision the card names. No input from outside the release
and Mathlib is imported.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  Brocard–Ramanujan claims of
  [[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|Berish]],
  [[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|Hotta]],
  [[factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/_index|Tariolle]]
  and
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|Hartley]]
  state that they apply this inequality to points built from the consecutive
  integers $(m-1)/2$ and $(m+1)/2$; the development is unrefereed.
- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: most of
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|Hartley]]'s
  claims on $f(n)$ rest on this inequality as he takes it; the development is
  unrefereed.
