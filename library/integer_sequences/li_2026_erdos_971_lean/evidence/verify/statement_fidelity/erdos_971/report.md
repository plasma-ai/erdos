---
name: integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971/report
title: "Problem 971 — statement fidelity"
desc: |
  Independent comparison of the Problem 971 result, claim and question
  with the selected Lean statement.
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

# Problem 971 — statement fidelity

***

## Subject and independence

I am the independent statement reviewer (GPT-6). I examined the packet on
2026-12-22 at 04:37:55 UTC. Its freeze time was 2026-12-22 at 04:36:54 UTC.
My charge was to refute equivalence of the entire selected challenge type to
the result, the claim and the affirmative answer to the problem, including
the convention for counting residues. The derivations and witnesses below
are the independent evidence. There was no computational leg.

The frozen mathematical inputs were the excerpts in `subject.md` from

- `wiki/problems/integer_sequences/E0971/_index.md`, Statement, lines 25–32,
- `wiki/problems/integer_sequences/E0971/claims/2026_09_28_li.md`, lines 34–37,
- `library/integer_sequences/li_2026_erdos_971_lean/erdos_971.md`, Statement,
  lines 18–29.

Relative to `library/integer_sequences/li_2026_erdos_971_lean/`, I read
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json` in their entirety. I read the
packet's `subject.md` and the full contract `docs/verification.md` supplied as
`verification.md`. These were all my substantive reads. The packet alone was
allowed. I saw the listing of the accompanying license and did not use it.
I had a fresh, isolated assignment, with no participation in constructing the
statement, comparison file or proof, no prior work relying on this subject,
and no author narrative, other verdict, excluded communication or outside
search. I used the frozen texts unchanged and observed no change to them.
I take the supplied attribution of the extracts as given.

### Selection and coverage

Under items 5 and 7 of “A separate Lean formalization”, the supplied
comparison file is the subject. Its only import is `Mathlib`. It imports no
source project module. The configuration pairs `Erdos971.Challenge` with
`Erdos971.Main` and names only `Erdos971.erdos_971`. This matches the namespace
and declaration at lines 17 and 29. The unparameterized type is
`Erdos971.Erdos971Statement`. There are no separately selected
definitions. I checked both local definitions reached through the theorem's
type, regardless of the empty `definition_names` list. The local Classical
scope gives the theorem no additional hypothesis. Its placeholder proof
supplies no evidence.

The designated solution is `Erdos971/Main.lean` line 46 in
`evidence/assets/erdos_971_formalization.tar.gz` under the same card. The
packet identifies Lean 4.33.1 and project files `lean-toolchain`,
`lake-manifest.json` and `lakefile.toml`. I did not inspect that archive,
those files, the solution, imported library sources or a receipt. Equality
of the solution's elaborated type and reached definitions with the challenge
requires the separate comparison and replay.

## Restatement

For some fixed real numbers $c>0$ and $C>0$ there is an integer $D\ge2$
such that for **each** integer $d\ge D$ the following count is at least
$C\varphi(d)$. Count each $a\in\{0,\ldots,d-1\}$ once if $\gcd(a,d)=1$
and the smallest positive prime in the class of $a$ modulo $d$ exceeds
$T=(1+c)\varphi(d)\ln d$. A prime representative itself is eligible to be
the minimum. Both constants are independent of $d$ and $a$.

## Weakest steps and clause checks

1. **The order of the choices.** Lines 23–24 expand the closed proposition
   into real existential binders with strict positivity, followed by
   eventuality in $d$. The natural arguments of `leastCongruentPrime` fix
   $a,d$ as naturals. The upper tails form a basis of `atTop` on the
   naturals, since a finite intersection of tails is the tail at their
   maximum. Thus the predicate holds from one natural cutoff $N$ onwards.
   Taking $D=\max(2,N)$ gives the result's integer cutoff. Conversely its
   $D$ is a natural cutoff. This removes any issue at $d=0$ (empty range)
   or $d=1$ (zero logarithm). No infinite exceptional sequence is allowed.
   The positive implied constant in $\gg$ may depend on the chosen $c$,
   exactly as the inner existential allows.

2. **The minimum and its domain.** Lines 20–21 form
   $S=\{p\in\mathbb N:p\text{ prime},\ p\bmod d=a\bmod d\}$.
   For $d\ge2$ and $0\le a<d$, its elements have the form $a+kd$ for
   $k\in\mathbb N$. In particular $k=0$ is possible. If $S$ is nonempty,
   well-ordering gives a member $m$ below every member. Every lower bound
   is at most $m$, so the natural infimum is exactly this attained prime.
   If $S$ is empty, natural `sInf` gives zero. Since $T>0$, in either case
   the formal test is equivalent to “some prime is in this class and no
   prime in it is at most $T$”. This directly captures having a least
   prime above $T$ without needing a theorem about primes in progressions.
   The empty case cannot create a success. For example $4$ modulo $8$
   contains no prime. It also fails coprimality.

3. **Counting and comparison.** Lines 25–26 count the finite set of naturals
   strictly below $d$ satisfying a conjunction. Its first test,
   `a.Coprime d`, requires gcd one. For $d\ge2$ zero fails
   coprimality, and every reduced class has exactly one representative in
   this range by Euclidean division. There are $\varphi(d)$ such classes
   before testing primes, precisely the meaning of `d.totient`. The left
   side uses a real product, so the natural cardinality is compared as a
   real. The lower bound includes equality and amounts to at least
   $\lceil C\varphi(d)\rceil$ successes, even when the product is below
   one. The count is at most the positive totient, so any witness has $C\le1$.
   The other comparison is strict. The cast of the minimum, the real $c$
   and `Real.log` give the real threshold $T$, with the totient multiplied
   outside the natural logarithm. There is no rounding of this threshold.

As a boundary test take $d=5$, $c=11/(4\ln 5)-1>0$ and $C=1/4$.
Here $\ln 5<2$ since $e^2>1+2+2=5$. The four minima in order are
$11,2,3,19$, as seen by stepping by five from each representative.
Exactly $19$ clears $T=11$. The count equals $C\varphi(5)=1$ and passes.
A weak prime test would also count $11$, a strict count test would fail,
and omitting prime representatives would incorrectly admit the class
of $3$ through $13$. The class of $2$ would still fail through $7$.
This tests the translation at one modulus only.

## Strongest attack

The problem says “values of $a$” without expressly requiring coprimality.
Could counting all classes with a least prime change the answer? If
$\gcd(a,d)>1$ and $p\equiv a\pmod d$ is prime, that gcd divides $p$,
so it equals $p$ and $p\mid d$. Such a prime is at most $d$.

In fact $T>d$ eventually. For the distinct prime factors
$q_1<\cdots<q_k$ of $d$, inclusion-exclusion on their multiples gives
$$
\frac{d}{\varphi(d)}
=\prod_{i=1}^k\frac{q_i}{q_i-1}
\le\prod_{i=1}^k\frac{i+1}{i}=k+1,
$$
since $q_i\ge i+1$. All but at most two primes $q_i$ are at least four,
so $k\le 2+\ln(d)/\ln 4$. As $\ln 4>1$ (integrate $1/x$ over
$[1,2]$ and $[2,4]$), eventually $3+\ln(d)/\ln 4<\ln d$.
Thus even $\varphi(d)\ln d>d$ on a tail. A nonunit with a least prime
therefore contributes nothing there, and a class lacking a prime does
not have a least prime. The two counts agree on that tail.

Counting unrestricted integer representatives with multiplicity would
repeat any successful class infinitely often. Assigning $+\infty$ to
classes without primes would also change the predicate. Neither convention
is specified by “least prime”, and the claim and result explicitly count
distinct reduced residues. I use the residue-class interpretation of the
problem, with natural logarithms as specified on the result page.

## Checklist

- **Quantifiers and scope — match.** Every modulus on a tail is covered.
  The proportion is within each modulus. No density exception, limit
  superior or limit inferior replaces this condition.
- **Circularity — clear for fidelity.** Neither the solution nor the
  existence of suitable constants was used to derive equivalence. No
  induction or termination assumption enters.
- **Model and convention changes — match.** The minimum and count concern
  actual primes and classes. The preceding argument supplies the transfer
  from unrestricted classes having a least prime. No averaging or abstract
  model classification enters.
- **Finite and statistical overreach — clear.** The example discriminates
  boundary conventions only. No sampling or heuristic inference enters.
- **Uniformity — match.** Both constants precede the cutoff. The extra
  restriction to large moduli in the nonunit argument works uniformly
  for every positive $c$. There is no exchange of limits or sums.
- **Extremal conclusions — match.** The minimum is attained in natural
  prime units whenever the test succeeds. No sharp constant is asserted.
- **Consequences and composition — match.** The two definitions furnish
  all local clauses. The positive-proportion inference and nonunit issue
  are checked above. The excerpts have no further corollary or inventory
  hypothesis.
- **Computation — inapplicable.** There is no numerical routine, certified
  enclosure, iteration cap, period choice or executable test harness.
- **Reproduction — inapplicable.** No rerun, gate, cache or success report
  supports this semantic comparison. The hand checks are given in full.
- **Source and verdict fidelity — match within the extracts.** The problem
  asks a question and the other texts assert its affirmative answer.
  No prior verifier quotation was supplied or relied upon.

## Premises

I assume ordinary Lean and Mathlib meanings for the displayed primitives,
notation and coercions, and the conventional number-theoretic meanings
specified above. I checked their application by reading the challenge.
No local claim or ledger row is consumed, no pending dependency or batch
order applies, and no external proof is used. If one additionally wants
totality of $p(a,d)$ for every reduced class, the usual Dirichlet theorem
for $d>0$ and $\gcd(a,d)=1$ supplies infinitely many primes there. I did
not consult or verify a source for that theorem. The two-sided predicate
argument above makes the fidelity finding independent of this extra fact.

## Verdict and grading

The verdict for statement fidelity is **refutation-failed**.
The sole selected challenge
type matches the full result statement and the full claim excerpt. It gives
a **full affirmative answer** to Problem 971 under the stated interpretation
of residue classes. No quantitative or scope restriction remains. This
verdict concerns the challenge statement alone. Proof checking, solution
identity, acceptance and independent grading remain separate.
