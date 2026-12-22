---
name: problems/unit_fractions/E0311/claims/evidence/verify/rational_specialization/report
title: Problem 311 · From the external tangent inequality to Lemma 1
desc: |
  Review of 22 December 2026. The verdict is refutation-failed for the
  deduction of Lemma 1 from the named external theorem and for the
  mathematical restatement of that theorem.
created: 2026-12-22T05:12:08Z
updated: 2026-12-22T05:12:08Z
---

# Problem 311 · From the external tangent inequality to Lemma 1

***

## Subject and independence

Independent mathematical reviewer (GPT-6), in a fresh context, with no role in constructing or using the argument. Frozen 2026-12-22 05:01 UTC. Examination on 2026-12-22 from 05:04 to 05:06 UTC. The question is whether the statement of `Arithmetic.V.SharpForm.towerCondition_5` implies the labelled height inequality in Section 2 of the specified paper, with natural logarithms. I also checked the secondary statement and looked for a source dependency path from the Vojta target. The independent derivations and attacks are below. This is a written review with no computational component.

I read the supplied `subject.md` and `verification.md` and all the allowed reading copies listed below, including only the supplied excerpts where indicated. I used the frozen text unchanged. I saw no author discussion, private work, sibling conclusions or excluded search results. I made no outside inspection, build or replay. Source versions and extraction provenance are as supplied.

- `lemma.md` covers Astra, *No positive limiting exponential rate for reciprocal subset sums near one*, 18 December 2026, [paper/reciprocal-gap.md, lines 27–60](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/blob/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7/paper/reciprocal-gap.md#L27-L60), except the two verification sentences omitted at line 44.
- `tower.md` is the statement extract from `library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5.md`. It is an object of comparison only.
- [AV, Sutherland's readable edition, 16 December 2026](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta). I read the following modules under `projects/06-vojta/src/`, each with suffix `.lean`, supplied under the final component with `.lean.txt`. Only `Point` is partial, lines 1–27.
  - `P/VojtaSharpForm/GermDepthBounds/AdjoinRange` and `P/VojtaSharpForm/GermDepthBounds/TowerCondition`
  - `P/AbcPolynomialMethod/AbcStatements/Tower`
  - `P/EffectiveFaltingsCosets/EffectiveSpecialisation/Bounded` and `P/EffectiveFaltingsCosets/IntegralSpecialisations/Point`
  - `P/EffectiveVojtaInequality/VojtaBoundAssembly/Tangent`
  - `Statements/VojtaConjectureProved`
  - `P/VarietiesOverNumberFields/LocalHeightSums/VojtaConjecture` and `P/VarietiesOverNumberFields/LocalHeightSums/LogGt`
  - `P/VarietiesOverNumberFields/LogWronskianCovers/LogCondition`
  - `P/ArithmeticVariants/ExplicitTowerBounds/ValueHNSupportIdentity`
- `references.tsv` supplies selected local and external references from that edition's `explorer/data/views/VojtaConjecture/graph.json.gz` and `explorer/data/project-06~VojtaConjectureProved/ext.json.gz`. I read those rows only, alongside the sources.
- `Mathlib.txt` contains excerpts of [the specified Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612). Paths below omit `Mathlib/` and `.lean`. `Lean.txt` contains excerpts of Lean v4.34.1 under `src/lean/Init/Data/`. I use the printed original line numbers.

## Restatement

Assume the external declaration at its stated type. For each integer $t\ge3$ and finite $T\subset\mathbb Z$ one can fix a single nonzero $P\in\mathbb Z[X_1,\ldots,X_t]$ and a real $C$. Take any $x\in(\mathbb Z\setminus\{0\})^t$, any real $H\ge\max_i\log |x_i|$, and any finite set $S$ of positive primes. Require at each $p\in S$ some nonzero integer vector $v$ of length $t$ with entries in $T$ and $p\mid x_iv_j-x_jv_i$ for all $i,j$. The vectors may vary with $p$. No primitivity or nonzero reduction is required. Then whenever $P(x)\ne0$,

$$
(t-2)\sum_{p\in S}\log p\le(t+1)H+C .
$$

## Premises and exact source statement

No native claim, standing row, pending premise or batch order is needed. The outside theorem belongs to the unrefereed development by Levent Alpöge, an anonymous collaborator and Claude. Reading depth for AV and the Mathlib inputs throughout is **claims checked**, with definitions and applications checked, without independent verification of their proofs. The implication assumes the theorem. Ordinary background used below includes integer prime factorization, the description and multiplication of ideals of $\mathbb Z$, transport by ring isomorphisms, rational arithmetic, finite sums and products, polynomial rings over domains, elementary determinants and the natural logarithm laws. I use standard Lean arithmetic, finite type, sum and field conventions. No geometric interpretation of the Vojta target is assumed.

### Declaration and binding check

`AdjoinRange` 32, 44 places `towerCondition_5` in `Arithmetic.V.SharpForm` with type `TowerCondition_5`. The proof expression applies `towerCondition_2` to `hGGIndepHspanHsize`, `boundedParameters` and `parametersRegUnfoldHJdef`. The unsuffixed theorem at 46 has a different type. `TowerCondition` 12–29 and the matching reference rows give the following expansion.

For any $n,\beta\in\mathbb N$ and finite types $\sigma,\nu$ with decidable equality, let $R_l$, for $l\in\nu$, be integer polynomials on `Option σ`. Require $|\sigma|\le n$, $|\nu|\le 2^\beta$, and each $R_l$ bounded at $2^\beta$. For a bound $g$, total degree must be at most $g$ and the sum of the absolute values of the coefficients at most $2^g$. In equation $l$, `dualNumber_3` renames `some i` to the left variable $i$ and `none` to the right variable $l$. Write the resulting polynomial as $\rho_l$.

For every field $F$ with `NumberField` structure, every $z\in F^{\sigma\sqcup\nu}$ and every $\sigma$-indexed array of vectors $u_s$ on this disjoint union, assume

$$
 \rho_l(z)=0,\quad
 \det\big(\partial_{\mathrm{right}\ j}\rho_l(z)\big)_{l,j\in\nu}\ne0,\quad
 u_s(\mathrm{left}\ i)=\delta_{si},\quad
 \sum_r u_s(r)\partial_r\rho_l(z)=0
$$

for all relevant indices, the sum over **both** blocks. Put $d=\dim_{\mathbb Q} F$, $T_0(y)=y,\ T_{h+1}(y)=2^{T_h(y)}$, and

$$
 E=T_4\!\left(2^{10^4(n+d+1)^3}(\beta+1)\right).
$$

Indeed `TowerCondition_5` is `ArithmeticCondition_599 towerInProof`. This supplies `MvPolynomialCardCondition_34` with exception bound `towerInProof (n + d) β` and error $L+E$ for $L=\log|\operatorname{discr}F|$. The $\beta+1$ factor is outside the inner exponent. See `TowerCondition` 24–29 and `AbcStatement.tower` in `Tower` 8–10.

Either a nonzero integer polynomial on the left variables bounded at $E$ evaluates to zero on the left part of $z$, or the following holds for **every pair** of functions assigning lists $A_w:\sigma\to\sigma\sqcup\nu$ separately to infinite and finite places. Require
$D_w=\det(u_s(A_w(i))/z_{A_w(i)})_{s,i\in\sigma}\ne0$
at all places in each family. Then

$$
 \sum_{w\mid\infty} m_w\log w(D_w)
 +\sum_{w\ \mathrm{finite}}^{\mathrm f}\!
 \left(\log w(D_w)
 -\mathbf1_{\exists i:\ w(z_{A_w(i)})\ne1}\log N\mathfrak p_w\right)
 \le
 2^{-\beta}\sum_{i\in\sigma}\operatorname{logHeight}_1(z_{\mathrm{left}\ i})
 +L+E .
$$

The superscript on the second sum denotes the finite-support convention checked below. Here $m_w$ is the infinite-place multiplicity, and $N\mathfrak p_w$ is the absolute norm of the maximal ideal attached to the finite place. `Point` 22–27, `Arithmetic.V.infinitePlaceMult`, receives the determinant as its first function, and the function taking a list to its **selected values** as its second. The finite subtraction uses a single existential test. `Tangent` 12–18 gives `Arithmetic.V.EffectiveForm.TangentImpl` and `matrixDet_3`. `Bounded` 19–26 gives `Bounded` and `Exceptional` in that same namespace. These are the bindings in the corresponding `references.tsv` rows, including `Height.logHeight₁` with `NumberField.instAdmissibleAbsValues`, `Module.finrank`, `NumberField.discr`, and `finsum`. The coefficient $1/2^\beta$ is real. The error is added once outside the base sum.

### Secondary statement

The mathematics of `tower.md` 10–45 agrees with this type. “Tangent” requires the last displayed differential equations above. The place choices are universally quantified subject to nonvanishing. The height is the named field-element height, with the number field's own place weights and no division by $d$. The disjunction allows both alternatives. A zero selected value would give a zero column under Lean's totalized division and is excluded by nonvanishing. For the application all denominators are independently nonzero. I checked the theorem and definition locators, without checking publication, licensing or replay assertions.

### Relationship to the target

The visible import path, using the module names above, is `VojtaConjectureProved` 2 → `VojtaConjecture` 2 → `LogGt` 1 → `LogCondition` 4 → `ValueHNSupportIdentity` 4 → `AdjoinRange`. The `AdjoinRange` at `LogCondition` 3 lies in a different directory.

There is also a shorter **declaration** path. `VojtaConjectureProof.theoremProved` (`VojtaConjectureProved` 4–5) uses `LtaModOfTheory.iff.mpr` on the pair of `Arithmetic.TowerBounds.vojtaExplicit` and `vojtaBothDegrees`. `VojtaConjecture` 299, 310–317 shows the latter uses the former, and the former supplies `adjoinRange.2` to `atlasFactorialBound`. The corresponding reference row resolves it to `Arithmetic.V.SharpForm.adjoinRange`, whose proof at `AdjoinRange` 50 projects the second component of `transferReg` applied with `towerCondition_5`. The selected rows confirm all edges from the target through `vojtaExplicit` to the cited theorem. This establishes a source reference path beyond mere imports. It establishes neither logical necessity nor a converse implication from the target statement. No full dependency or axiom audit, coverage of any checker, or equivalence to an informal conjecture follows.

## Weakest steps and independent reconstruction

### 1. Identify the weights, absolute values and sum

`NumberTheory/NumberField/Basic` 42–47, 423–443 gives the number field instance on $\mathbb Q$ and `Rat.ringOfIntegersEquiv` from its ring of integers to $\mathbb Z$, compatible in both directions with inclusion in $\mathbb Q$. `LinearAlgebra/Dimension/Finrank` 49–63 and `StrongRankCondition` 469–477 in that directory give $d=1$ by `finrank_self` for a field over itself. `NumberTheory/NumberField/Discriminant/Defs` 35–36, 69–89 gives `Rat.numberField_discr`, so $\operatorname{discr}\mathbb Q=1$ and $L=0$.

In `NumberTheory/NumberField/InfinitePlace/Basic` 56–65, 80–100, 185–189, 273–281, 322–342 and 553–569, a place is the absolute value induced by a complex embedding. Its multiplicity is one if real and two otherwise. `Rat.infinitePlace_apply`, the uniqueness instance and `Rat.isReal_infinitePlace` give exactly one place on $\mathbb Q$, ordinary absolute value, weight one. The sum of multiplicities also equals the degree.

Write `FP` for `NumberTheory/NumberField/Completion/FinitePlace`. Lines 335–346, 359–420 identify finite places with nonzero prime ideals by `equivHeightOneSpectrum`, via `maximalIdeal` with inverse `mk`. See also `RingTheory/DedekindDomain/Ideal/Lemmas` 488–506. Under the integer equivalence these ideals are exactly $(p)$ for positive primes $p$, once each. `RingTheory/Ideal/Norm/AbsNorm` 58–65, 257–263, 281–291 identifies `Ideal.absNorm` with the quotient cardinality here. There are $p$ residue classes. The exceptional infinite-quotient convention never applies.

For $m\ne0$ integral, transport $m$ back to an algebraic integer. `FP` 509–513, `apply_mul_absNorm_pow_eq_one`, gives

$$
 w_p(m)\,p^{\operatorname{multiplicity}((p),(m))}=1.
$$

In `RingTheory/Multiplicity` 36–48 the exponent is the least $r$ for which $(p)^{r+1}$ fails to divide $(m)$ when such $r$ exists. Every ideal of $\mathbb Z$ is principal and $(p)^a(b)=(p^a b)$, so this is exactly $\operatorname{ord}_p(m)$, finite by nonvanishing. Multiplicativity (`FP` 364–367) extends the formula to $q\in\mathbb Q^\times$ by division. Thus $w_p(q)=p^{-\operatorname{ord}_p(q)}$ and $\log w_p(q)=-\operatorname{ord}_p(q)\log p$. As a sign and scale check, `FP` 296–300, 373, 389–391 imply that $p$ is a unit in absolute value at every other finite place. The product formula at $p$ in `NumberTheory/Height/Basic` 78–89 and `NumberTheory/Height/NumberField` 49–83 then forces $p\,w_p(p)=1$.

`Algebra/BigOperators/Finprod` 97–119 makes `∑ᶠ` zero for infinite additive support. Even for place-dependent lists there are only finitely many possible lists. Each admissible determinant and each selected coordinate is nonzero. Each has absolute value one outside a finite set of finite places (`FP` 446–452, or factor numerator and denominator). A finite union over those lists suffices. In the lemma one can simply take $S$ together with the prime divisors of $\prod_i|x_i|$, since the base list is used everywhere else. Thus the sum is the ordinary finite sum of its nonzero terms. `Analysis/SpecialFunctions/Log/Basic` 39–53, 103–108 gives the natural logarithm on positive inputs and $\log1=0$. No logarithm of zero is used.

`NumberTheory/Height/Basic` 113–119, 146–147 and `NumberTheory/Height/NumberField` 49–83, 111–124 give the log of a product of maxima with one, using the same multiplicities at infinity and the finite places once each. For reduced $q=m/b$, $b>0$, the finite factors greater than one are exactly $p^{\operatorname{ord}_p(b)}$ at primes dividing $b$, since these primes do not divide $m$. Their product is $b$ and the infinite factor is $\max(1,|m|/b)$. This also works at $q=0$ with $b=1$. It matches `Rat.logHeight₁_eq_log_max` at 547–551 of the latter file and Lean `Rat/Basic` 26–46, `Rat/Lemmas` 981–983. Every nonzero integral input therefore has height $\log|x_i|$.

### 2. Realize one graph and one exception polynomial

Use $n=t,\ \sigma=\{1,\dots,t\}$ and all ordered tuples $l=(a,b,k,j)$ with $a\in T\setminus\{0\}$, $b\in T$, $k,j\in\sigma,\ k\ne j$ as $\nu$. These are finite with decidable equality. Let $M=\max(\{0\}\cup\{|a|:a\in T\})$. Choose $\beta$ with

$$
 2^\beta\ge\max\{t,\ |T\setminus\{0\}|\,|T|\,t(t-1),\ 1+2M\}.
$$

Take $R_l=U-aX_j+bX_k$, with $U$ the `none` variable. Its degree is one, and the coefficient sum $1+|a|+|b|\le 2^{2^\beta}$ meets the bound before renaming. The renamed variable is precisely $Y_l$. This follows from Lean `Option/Basic` 372–374, `Int/Basic` 328–332 and Mathlib `Algebra/MvPolynomial/Rename` 53–63. The coefficient and support semantics are in `Algebra/MonoidAlgebra/Defs` 60–69, `Algebra/MvPolynomial/Basic` 80–83, 461–463, 512–516, 532–534, and `Degrees` 431–443 in the latter directory. They count the maximum **sum** of exponents and the absolute coefficients over the actual support.

Assign $z=(x,(a x_j-b x_k)_l)$. Use $u_s(X_i)=\delta_{si}$, $u_s(Y_l)=a\delta_{sj}-b\delta_{sk}$. The equations evaluate to zero. Their right derivative matrix is the identity and the directional value in row $l$ is $u_s(Y_l)-a\delta_{sj}+b\delta_{sk}=0$. Here `Algebra/MvPolynomial/Eval` 567–573, 586–591 gives evaluation on variables and constants, `Algebra/Algebra/Basic` 297–310 gives ordinary integer casts, and `Algebra/MvPolynomial/PDeriv` 60–70, 86–101, 110–112 gives formal derivatives, in particular zero on constants and Kronecker values on variables. `LinearAlgebra/Matrix/Defs` 54–58, 88–93 and `LinearAlgebra/Matrix/Determinant/Basic` 49–68 give the row-column and signed permutation conventions. For empty $\nu$, the unique empty permutation gives determinant one.

Now $E=T_4(2^{10^4(t+2)^3}(\beta+1))$ is fixed. Take all nonzero integer base polynomials bounded at **this** $E$. There are at most $(E+1)^t$ possible monomial slots and each coefficient is an integer in $[-2^E,2^E]$. Multiply the resulting finite family and all forms $aX_j-bX_k$. Every form has nonzero $X_j$ coefficient, even at $b=0$. Repetitions cause no problem in this domain. The product $P$ is nonzero, with empty products one. If $P(x)\ne0$, injection into $\mathbb Q$ rules out the first disjunct, and all auxiliary values are nonzero. The product need not itself obey the exceptional size bound. Neither it nor the graph depends on $x,H,S$ or the labels.

### 3. Local determinants, the losses and the aggregate

Choose the base list at infinity and outside $S$. Its matrix is diagonal with determinant $\prod_i x_i^{-1}$. At infinity the term is exactly $-\sum_i\log|x_i|\ge-tH$. Elsewhere off $S$, with $r_i=\operatorname{ord}_p(x_i)\ge0$, the term divided by $\log p$ is $\sum_i r_i-\mathbf1_{\exists i:r_i>0}\ge0$.

For each $p\in S$, take any witness and any $k$ with $v_k\ne0$ **in the integers**. Put $X_k$ in position $k$ and the auxiliary variable with index $(v_k,v_j,k,j)$ in every position $j\ne k$. Its value $y_j=v_kx_j-v_jx_k$ is the negative of the minor with indices $k,j$, hence is divisible by $p$ and nonzero by the product condition. The $k$-column is $e_k/x_k$. Adding $x_k v_j/y_j$ times this column to column $j$ leaves $v_k e_j/y_j$, with no determinant change. Thus

$$
 D_p=\frac{v_k^{t-1}}{x_k\prod_{j\ne k}y_j}\ne0.
$$

The local norm is taken after computing this determinant over $\mathbb Q$. Since a selected $y_j$ is a nonunit, the exact finite term in units of $\log p$ is

$$
 r_k+\sum_{j\ne k}\operatorname{ord}_p(y_j)
 -(t-1)\operatorname{ord}_p(v_k)-1
 \ \ge\ t-2-(t-1)\operatorname{ord}_p(Q_T),\qquad
 Q_T=\prod_{a\in T\setminus\{0\}}|a|\ge1.
$$

Indeed there are $t-1$ valuations at least one, and $|v_k|\mid Q_T$. Distinct primes in the set permit the simultaneous estimate
$\sum_{p\in S}\operatorname{ord}_p(Q_T)\log p\le\log Q_T$,
even with unrelated witnesses. Consequently the common left side lies between

$$
 (t-2)\sum_{p\in S}\log p -(t-1)\log Q_T-tH
 \quad\text{and}\quad
 2^{-\beta}\sum_i\log|x_i|+E\le H+E .
$$

Here $H\ge0$ and $t\le2^\beta$. Rearranging gives exactly (1) with $C=E+(t-1)\log Q_T$. Only the source inequality and the arithmetic just described enter this specialization.

## Strongest attack

I tried to break the local lower bound by making the entire label zero modulo $p$. Take $T=\{0,p\}$, $t\ge3$, $v=(p,0,\ldots,0)$, and $x_i\equiv1\bmod p$ for all $i$. The condition on the minors holds automatically. This test survives the exception restriction for suitable $x$, since a nonzero polynomial cannot vanish on the entire Cartesian power of an infinite progression. Induct on the variable count by specializing so a nonzero coefficient polynomial stays nonzero, then avoid finitely many roots in the last variable.

The only pivot is the first. Each selected auxiliary value is $p x_j$. The determinant is a $p$-unit, yet the charge is paid, so the contribution is $-\log p$. A claimed gain of $(t-2)\log p$ there would be false. The proposed correction is exact since $Q_T=p$. A charge triggered by the determinant would give zero here. Charging per bad coordinate would give $-(t-1)\log p$. Both disagree with the source.

Conversely if $p$ divides every $x_i$, the $r_k$ term helps and the other divisibilities persist. A label exactly proportional to $x$ over $\mathbb Q$ could label every prime, but would force all its selected forms to vanish, contradicting $P(x)\ne0$. If $T$ is empty or contained in $\{0\}$, there are no labels, $S$ is empty, the auxiliary block is empty and $Q_T=1$. Negative signs and repeated coefficient values do not alter the divisibility estimate.

## Checklist verdicts

- **Quantifiers and scope — passes.** All admissible tuples, height bounds and finite sets are covered. No almost-all or eventual inference occurs. No density argument or dropped exceptional set occurs. The polynomial exclusion is explicit.
- **Circularity — passes.** The external type is assumed independently. No equivalent labelled statement or termination assumption is used. The progression test uses induction on strictly fewer variables.
- **Model and convention changes — passes.** The graph satisfies the actual derivative conditions. Field, list, place and height conventions are traced above. There is no relaxation or convergence argument and no classification of an axiom extension by syntax. The displayed specialization gives entailment.
- **Finite and statistical overreach — passes.** Finite lists and a finite polynomial family follow from the cardinal and integer bounds. No probabilistic, averaged, correlated-sample or finite-test inference is used.
- **Uniformity — passes.** The choices of $\beta,E,P,Q_T,C$ depend only on $t,T$. The support argument is pointwise, sufficient for each finite sum. No limiting interchange or extrapolation from instances occurs.
- **Extremal conclusions — inapplicable beyond finite bounds.** The base maximum exists since $t\ge3$, and the bound for $T$ includes zero. No optimality, infinite extremum or attainment is claimed.
- **Consequences and composition — passes under the explicit premise.** The nonexceptional branch, inventory of all ordered auxiliaries, nonvanishing at every place, single charge, global loss, height bound and final constant are checked separately above. No further local-height or geometric premise is consumed.
- **Computation — inapplicable.** No numerical certification, capped brackets, executable harness, failure-exit test or cache-based gate supports the result. The negative local example is exact.
- **Reproduction — inapplicable.** No computation, rerun instruction or coverage claim is relied on. The reference extracts aid source reading and do not substitute for a replay.
- **Source and verdict fidelity — passes within scope.** The cited names, types, definitions and prose specialization agree as detailed above. Verifier quotations are outside the supplied mathematical extract and no verifier ruling is used. Verdict words are written in full.

## Verdict and limits

**refutation-failed** for the conditional deduction of Lemma 1 and the mathematical restatement in `tower.md`. The printed source and selected references support the dependency path described above. This assesses neither the internal proof of AV, its verification history, the interpretation of the full Vojta statement, nor the remainder of the paper. Grading is separate.
