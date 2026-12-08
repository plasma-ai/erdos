---
name: group_theory/plasma_ai_2026_law_uniform_subgroup_orders/uniform_subgroup_order_laws
title: The order law of a uniformly random subgroup of the symmetric group
desc: |
  For a subgroup drawn uniformly from all subgroups of S_n, the order is a
  power of 2 for even n and 3 times a power of 2 for odd n with probability
  tending to 1, the exponent of 2 is asymptotically normal, and the law of the
  order tends in total variation to an explicit finite law; stated and proved
  in the separate Lean formalization.
created: 2026-12-05T05:46:45Z
updated: 2026-12-07T21:56:35Z
---

***

## Statement

**Uniform subgroup order laws.** For $n\ge0$ let $\mathcal S_n$ be the set of
all subgroups of the symmetric group $S_n$ on $n$ labelled points, each
subgroup counted once, so that conjugate subgroups count separately. For a
property $P$ of subgroups let
$\Pr_n(P)=\#\{H\in\mathcal S_n:P(H)\}/\#\mathcal S_n$. Put
$R=\lfloor n/2\rfloor$, write $v_2(m)$ for the exponent of $2$ in a positive
integer $m$, let $c_n=1$ and $Q_n=\{2\}$ when $n$ is even, and $c_n=3$ and
$Q_n=\{2,3\}$ when $n$ is odd. Then:

1. $\Pr_n\big(|H|=c_n2^k\text{ for some integer }k\ge0\big)\to1$ as
   $n\to\infty$;
2. $\Pr_n\big(\text{the set of prime factors of }|H|\text{ is }Q_n\big)\to1$ as
   $n\to\infty$;
3. there is a sequence of real numbers $r_n$ such that, for every $n\ge2$,
   $r_n>0$ and $R=r_n/2+r_n^2/3+r_n^4/96$, and such that for every real $t$
   $$
   \Pr_n\!\left(\frac{v_2(|H|)-\mu_n}{\sigma_n}\le t\right)\to\Phi(t)
   \quad(n\to\infty),
   $$
   where $\mu_n=3R/4+r_n^2/24-r_n/8$, $\sigma_n=r_n/\sqrt{24}$ and $\Phi$ is
   the distribution function of the standard normal law;
4. for every $\varepsilon>0$ there is $N$ such that for every $n\ge N$ and
   every set $A$ of natural numbers,
   $\big|\Pr_n(|H|\in A)-M_n(A)\big|<\varepsilon$, where $M_n$ is the finite
   law defined next.

**The finite law.** For $n\ge0$ and $R=\lfloor n/2\rfloor$, a profile is a
tuple $(b,v,a,e,s)$ of integers $b,v,a,e\ge0$ and $s\in\{0,1\}$ with
$a+2(b+v)+s+4e=R$, and with $s=0$ when $n$ is even. Its weight is
$$
w(b,v,a,e,s)=\frac{(1/8)^b}{b!}\,\frac{(1/24)^v}{v!}\,\frac{(1/2)^a}{a!}\,
\frac{(1/384)^e}{e!}\,(1/6)^s .
$$
Let $\mathcal U_R$ be the set of all linear subspaces of
$\mathbb F_2^{\,R}$. For a set $A$ of natural numbers,
$$
M_n(A)=\frac{\sum_{p}w(p)\,\#\{u\in\mathcal U_R:2^{\dim u+b+e}\,3^{s}\in A\}
/\#\mathcal U_R}{\sum_{p}w(p)},
$$
both sums over all profiles $p=(b,v,a,e,s)$. The profile with $a=R$ and the
other entries $0$ always exists, so the denominator is positive.

**Scope of the statements.** Item 1 allows $k=0$, so its event includes the
order $1$ in even degree and the order $3$ in odd degree. The module
documentation of `Challenge.lean` speaks of a "positive power of two"; the
statement of item 1 does not say so, and item 2, whose sets $Q_n$ contain $2$,
excludes the orders $1$ and $3$ from its event. Item 3 asserts that a sequence
$r_n$ exists. For $n\ge2$ its two conditions fix $r_n$: $R\ge1$, and the right
side of the saddle equation increases strictly and continuously from $0$ to
$\infty$ on $r>0$, so the equation has exactly one positive root. The values
of $r_0$ and $r_1$ are free and do not affect the limit. That $\sigma_n$ tends
to infinity and that $\mu_n$ is asymptotic to $3n/8$ are not part of the
statement. Item 4 compares the law of $|H|$ with the explicit finite formula
$M_n$, uniformly over all sets $A$; it gives no closed form for $M_n$ and no
limit of it, and the identification of $M_n$ with the law of the order of a
uniform labelled configuration is a lemma of the development, not part of the
compared statement. No item gives a rate, and every limit runs along all $n$.

**Lean.** `Solution.lean` exports, in the order of items 1 to 4,
`Erdos1163.uniform_subgroup_order`, `Erdos1163.uniform_subgroup_prime_factors`,
`Erdos1163.uniform_subgroup_exponent_gaussian` and
`Erdos1163.uniform_subgroup_order_total_variation_model`; `Challenge.lean`
states them. There $S_n$ is `Equiv.Perm (Fin n)` and $\Pr_n(P)$ is
`fraction n P`, the cardinality of the subgroups satisfying `P` over the
cardinality of all subgroups, as real numbers. The event of item 1 is
`goodOrder n (Nat.card H)`, with `goodOrder n m` meaning
`∃ k : ℕ, m = (if n % 2 = 0 then 1 else 3) * 2 ^ k`. Item 2 compares
`(Nat.card H).primeFactors` with `{2}` or `{2, 3}` by the parity of `n`.
In item 3, $v_2(|H|)$ is `(Nat.card H).factorization 2`, $\mu_n$ is
`exponentCenter n (r n)` with `exponentCenter n r` equal to
`3 * ((n / 2 : ℕ) : ℝ) / 4 + r ^ 2 / 24 - r / 8`, and $\Phi(t)$ is
`((gaussianReal 0 1) (Set.Iic t)).toReal`. $M_n(A)$ is
`orderModelProbability n A`, whose profiles are the tuples
`((((b, v), a), e), s)` of the docstring's numbers of dihedral, Klein,
two-point and eight-point orbits and the Boolean marker of a three-point
orbit, each of the four numbers taken in $\{0,\ldots,R\}$, a range the profile
equation already implies; it sets the additive group of `ZMod 2` by
`Ring.toAddCommGroup` and takes $\dim u$ as `Module.finrank (ZMod 2) u`. The
development repeats `fraction`, `goodOrder` and `exponentCenter` in
`Erdos1163/Statement.lean` and `orderModelProbability` in
`Erdos1163/PalomarOrderModel.lean`, and `comparator.json` selects the four
names with `propext`, `Quot.sound` and `Classical.choice` as the permitted
axioms.

**Proof pointer.** The vendored Problem 1162 counting asymptotic shows that
the number of subgroups is asymptotic to the number of labelled
configurations, and all but a vanishing share of configurations embed
injectively into the subgroups, preserving the order; this gives the
total-variation limit (`Erdos1163/OrderDistribution.lean`), and
`Erdos1163/PalomarOrderModel.lean` identifies $M_n$ with the configuration law
(`orderModelProbability_eq_configuration`). The README describes $M_n$ by
independent Poisson variables $a,v,b,e$ with means $r/2$, $r^2/24$, $r^2/8$ and
$r^4/384$ and, in odd degree, a marker $s$ with odds $r/6$, conditioned on
$a+2(v+b)+4e+s=R$; the weights above are those of that description with the
common factor $r^R$ removed. The parity law is proved for configurations and
transferred (`Erdos1163/Model.lean`, `Erdos1163/Transfer.lean`); the Gaussian
law for $\log_2|H|$ from the Problem 1162 development is transferred to the
exponent of $2$ (`Erdos1163/Exponent.lean`); and concentration of
$\log_2|H|/n$ near $3/8$ excludes the orders $1$ and $3$
(`Erdos1163/PrimeFactors.lean`). `Erdos1163/FinalAssembly.lean` assembles the
results, and sections 1 to 4 of the source's `blueprint/proof.md` give the
argument in prose.

**Read status.** Claims checked: the four target statements and the four
definitions they use were read clause by clause in `Challenge.lean` on
2026-12-05 against the Statement above, with `Solution.lean`,
`Erdos1163/Statement.lean` and the definition in
`Erdos1163/PalomarOrderModel.lean`. The proofs were not read line by line. The
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/replay_receipt|mechanical receipt]]
records the build, Comparator, the empty-environment kernel replay and the
standard-axiom closure of all four targets. The
[[group_theory/plasma_ai_2026_law_uniform_subgroup_orders/evidence/verify/statement_fidelity/_index|graded statement review]]
of 2026-12-05 finds that the four targets state what this page's Statement
says (verdict refutation-failed). One sentence of the paragraph "Scope of the
statements", on the orders $1$ and $3$, differs from the reviewed text: it was
changed word for word as the second grade of that review asks. Together the
receipt and the review support acceptance of this external result, with no
numerical tier. The prose proofs in the source's `blueprint/` are accepted by
no check here.

**Bears on.**

- [[../wiki/problems/group_theory/E1163/_index|Problem 1163]]: the question as
  the problem page's Formulation reads it, limit laws for the factorization of
  the order of a uniformly random subgroup; the claim page records the four
  items as a full answer in that reading.
- [[../wiki/problems/group_theory/E1162/_index|Problem 1162]]: statements on
  the law of the order of a uniformly random subgroup, the object of the
  second question as that page reads it; whether they answer it is not
  assessed here.
