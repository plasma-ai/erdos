---
name: factorials_binomials/kosters_2026_formal_conjectures_proofs
desc: |
  A Lean 4 repository whose library FormalConjecturesProofs states the
  formal-conjectures form of Problem 393, that the least spread f(n) tends to
  infinity, under a hypothesis copying the statement of OpenAI's explicit abc
  bound; a bridge file fills the hypothesis from OpenAI's statement-only
  challenge file, whose proof is sorry. Read at one commit, not built here.
license: MIT
created: 2026-12-19T00:25:48Z
updated: 2026-12-20T03:11:43Z
---

# factorials_binomials/kosters_2026_formal_conjectures_proofs

[[factorials_binomials/_index|..]]

[[factorials_binomials/kosters_2026_formal_conjectures_proofs/erdos_393|erdos_393]]: States in Lean that the least spread f(n) of Problem 393 tends to infinity,
under a hypothesis that copies the statement of the explicit abc bound in
OpenAI's Lean development; f is the formal-conjectures definition, and the
argument bounds the largest factor by the abc bound with delta = 1.

[[factorials_binomials/kosters_2026_formal_conjectures_proofs/verified_erdos_393|verified_erdos_393]]: States in Lean, with no hypothesis, that the least spread f(n) of Problem
393 tends to infinity, by applying the conditional theorem erdos_393 to the
explicit abc bound as OpenAI's challenge file declares it. That file proves
it by sorry, so with the imports as written the theorem rests on sorry, not
on OpenAI's proof.

***

Michiel Kosters, `FormalConjecturesProofs`, one of four Lean 4 libraries in
the repository [michielkosters/lean](https://github.com/michielkosters/lean),
read at commit `64b3b05ab7caa95a559dd23f83fa30646ab66f2e`, the head of its
default branch, dated 15 December 2026 (16:27 UTC). Hartley's preprint cites
the repository under this library's name at the same commit (its reference
[20]). The other libraries are `EffectiveRoth`, `Rohrlich` and
`TensorConsequences`, and the folder `bridge/` is a separate Lean package. The
card covers the library's theorem on Problem 393 and the bridge that
instantiates it; the rest of the repository is described only as its READMEs
list it. The repository names no paper, registry entry or other posting of
the work, and on 2026-12-19 the Palomar registry's search listed no entry
under the author's name or the repository's.

**Dates.** GitHub's record of the repository, read on 2026-12-18, gives its
creation as 14 December 2026 (00:07 UTC) and its last push as 15 December
2026 (16:27 UTC). Its first commit is dated 14 December 2026 (00:07
UTC); in the author's time zone, eight hours behind UTC, that was 13
December. The file `FormalConjecturesProofs/Erdos393.lean` enters in a
commit dated 14 December 2026 (02:10 UTC), and `bridge/Bridge.lean` in
one dated 14 December 2026 (18:25 UTC); neither file changes between
its commit and the commit read. The history has 23 commits. GitHub's
[public events](https://api.github.com/repos/michielkosters/lean/events)
of 14 December 2026 record the pushes of `22ddc0bc` and `03545b68`
at 02:10 and 18:25 UTC respectively.

**Standing.** An outside development, unrefereed; no outside check of it was
found, and it reports none. The README says the repository was "built with
Gemini Neon", and the READMEs of `FormalConjecturesProofs`, `EffectiveRoth`
and `Rohrlich` each say the library was "Authored and verified using Gemini
Neon". The README says that all 79 Lean files "compile with 0 errors, 0
warnings", with no `sorry`, and depend only on `propext`, `Classical.choice`
and `Quot.sound`; 79 is the number of Lean files outside `bridge/` at the
commit read. It also says that every conditional theorem takes its hypothesis
from OpenAI's work as an explicit `Prop` parameter.

**The theorem on Problem 393.** `FormalConjecturesProofs/Erdos393.lean`
carries the Apache License header of "The Formal Conjectures Authors", and
its definitions `HasWidth` and `f`, docstrings included, are textually the
same as those of formal-conjectures' `FormalConjectures/ErdosProblems/393.lean`
as read from that project's default branch on 2026-12-18. There `f n` is the
least $m\ge1$ such that a finite set of natural numbers inside $[a,a+m]$ that
contains $a$ and $a+m$ has product $n!$; for $n\ge2$ this is the $f(n)$ of
Problem 393, and for $n\le1$ it is $0$. The theorem `Erdos393.erdos_393`
states $f(n)\to\infty$ under the hypothesis
`EffectiveRoth.OAI.ExplicitABCBound` (result page
[[factorials_binomials/kosters_2026_formal_conjectures_proofs/erdos_393|erdos_393]]).
Formal-conjectures states the same conclusion with no hypothesis, proved by
`sorry`, as its reading of the question "What is the behaviour of $f(n)$?".

**The hypothesis.** `EffectiveRoth/ABCInterface.lean` defines
`ExplicitABCBound` as a proposition: for every real $\delta>0$ and all
positive coprime $a,b$ with $a+b=c$,
$c\le\mathrm{cutoff}(\delta)\,\mathrm{rad}(abc)^{1+\delta}$, where
$\mathrm{cutoff}(\delta)=3^{H}$ with $H=2^{D^3}$, $D=2^{W^{50}}$,
$W=2^{\lceil64000/\eta\rceil}$ and $\eta=\delta/(1+2\delta)$. Its docstring
calls it the exact statement of OpenAI's
`OAI.NumberTheory.ABC.Effective.explicit_abc_bound`, and its definitions copy
those of OpenAI's `lean/ComparatorChallenges/EffectiveABC.lean`. Compared here
with that file at [openai/math](https://github.com/openai/math) commit
`0a7d702ba75db81ba09de7600adeefcd637588c1` (dated 12 December 2026, 17:28
UTC), the statement is the same, the only difference in spelling being the
type ascription `(64000 : ℝ)`. In OpenAI's development the statement is a
challenge: the file states it with `sorry`, and
`lean/OAI/NumberTheory/ABC/Effective/Main.lean` proves it, at that commit and
at `d8a83e95f2784780115951f4e26343f0de305676`
([[diophantine_problems/openai_2026_abc_conjecture_lean/explicit_abc_bound|result page]]).

**The proof.** If $f(n)\le M$, the least and greatest factors $a$ and $a+m$,
with $m\le M$, both divide $n!$. Dividing $a$, $m$ and $a+m$ by
$\gcd(a,m)$ gives a coprime sum whose radical is at most $m$ times the product
of the primes up to $n$, so at most $M\cdot4^n$. The hypothesis with
$\delta=1$ then bounds $a+m$ by $M^3\,\mathrm{cutoff}(1)\,16^n$, and $n!$, a
product of at most $M+1$ factors none above $a+m$, would be at most
$(M^3\,\mathrm{cutoff}(1)\,16^n)^{M+1}$, which fails for large $n$.

**The bridge.** `bridge/` is a Lake package on Lean `v4.36.0` that depends
on the main package and declares the libraries `ComparatorChallenges`,
`AlpogeStatements` and `Bridge`. The first two are not in the repository: the
bridge's `.gitignore` excludes them, and its README says that a script fetches
the upstream files and checks their SHA-256 digests against
`oai_manifest.json`, "To avoid redistributing third-party files". The
manifest pins
`EffectiveABC.lean` to OpenAI's commit above, with a digest that matches the
file at that commit; the file is identical at `d8a83e95`. `bridge/Bridge.lean`
imports `ComparatorChallenges.EffectiveABC` and declares
`explicitABCBound_bridge`, which fills `ExplicitABCBound` with
`OAI.NumberTheory.ABC.Effective.explicit_abc_bound`, and
`verified_erdos_393`, which applies `Erdos393.erdos_393` to it (result page
[[factorials_binomials/kosters_2026_formal_conjectures_proofs/verified_erdos_393|verified_erdos_393]]).
In that package the name resolves to the challenge file's declaration, whose
proof is `sorry`, since nothing in the package or the main package imports
OpenAI's proof. The bridge therefore checks that the hypothesis is OpenAI's
challenge statement. `verified_erdos_393` carries no hypothesis, but with the
imports as written it would depend on `sorryAx` (by reading; nothing was built
here): the bridge imports a challenge declaration whose proof is the placeholder
`sorry`, so the composition is not a completed unconditional Lean proof.
The bridge's README says that the 18 challenge files that work on
`v4.36.0` are bridged "with 0 errors", and the manifest marks
`EffectiveABC.lean` as compiling on that version; nothing in the repository
says that the bridge was compiled against OpenAI's proof, and OpenAI's
development pins Lean `v4.34.1` at both commits named here.

**Other Erdős problems.** Under the same hypothesis the repository also
states the formal-conjectures forms of Problem 935 part (iii), which uses a
definition from the namespace `Erdos367`, of Problem 936 for $2^n\pm1$ and
$n!\pm1$, and of the factorial variant of Problem 977 ($P(n!+1)/n\to\infty$,
`Erdos977.erdos_977.variants.factorial` in
`FormalConjecturesProofs/Erdos977.lean`), and in `TensorConsequences` the
finiteness of the set of Problem 850 with the Erdős–Woods conjecture.

**What it says is machine-checked.** `lean-toolchain` pins
`leanprover/lean4:v4.36.0`; the lakefile requires Mathlib at `v4.36.0`, and
the manifest pins it to one commit; `bridge/` has the same pins. The
tree holds no axiom report and no `#print axioms` command; the READMEs of
`EffectiveRoth` and `Rohrlich` quote the three standard axioms as the output
of `#print axioms` for their own theorems. A text search of the 93 Lean files
at the commit read found no `sorry`, `axiom` declaration, `native_decide`,
`unsafe`, `implemented_by`, `@[extern]`, `@[csimp]` or `ofReduceBool`; "admit"
four times, as a word in comments; and `import all` twice, in
`bridge/Bridge/MinimalFourTermException.lean`. `Erdos393.lean`,
`ABCInterface.lean`, `Erdos936.lean`, which `Erdos393.lean` imports, and
`Bridge.lean` contain none of these tokens. The `sorry` of the challenge files
that the bridge imports is outside the repository.

**Relation to the other work of the same week.** The public records named
here were read on 2026-12-18. Hartley's preprint
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|its card]])
credits Kosters with the Lean derivation of $f(n)\to\infty$ from OpenAI's abc
theorem. That card's account of the repository has the right files and dates,
but the bridge takes `explicit_abc_bound` from OpenAI's challenge file, a
statement whose proof is `sorry`, not from OpenAI's proof of it. The
formal-conjectures file links its own variant `luca`, $f(n)\to\infty$ under
the abc conjecture as that project states it, to the Palomar entry
PALOMAR-2026-11-02-000011, which was not read. M. V. Prizmic's Lean work on
the same statement has
[[factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/_index|its own card]];
it was not compared here.

**What it does not give.** No theorem of the repository that states
$f(n)\to\infty$ rests, with the imports as written, on OpenAI's proof:
`erdos_393` keeps its hypothesis, and `verified_erdos_393` rests on the
statement-only challenge file. Composing `erdos_393` with OpenAI's proof would
need both on one Lean version, which the repository does not do. Nothing on the
rate of growth of $f(n)$, on Problem 398 or on Problem 373.

**License.** The root `LICENSE`, read 2026-12-18 at the commit above, is the
MIT License, "Copyright (c) 2026 Michiel Kosters", and GitHub's record, read
the same day, names MIT. `FormalConjecturesProofs/Erdos393.lean` carries the
Apache License 2.0 header of the Formal Conjectures Authors. No file of this
source is held. The MIT License that the repository's root `LICENSE` file
states is open, but no file is held, and the card cites the commit it names
above.

**Read status.** Claims checked for `Erdos393.erdos_393`,
`Bridge.explicitABCBound_bridge` and `Bridge.verified_erdos_393`, read in the
Lean source at the commit above with `EffectiveRoth/ABCInterface.lean`, and
compared with the formal-conjectures file and OpenAI's challenge file. The
proof of `erdos_393` was read for its structure; no step was checked. The
top-level README, the READMEs of `FormalConjecturesProofs` and `bridge/`,
the lakefiles, the manifests and `oai_manifest.json` were read; the other
libraries only in the rows that name Erdős problems, and the fetch script
only through its README's description. Nothing was built or run.

Source: <https://github.com/michielkosters/lean>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0393/_index|#393]]:
  `erdos_393` states $f(n)\to\infty$, the formal-conjectures reading of the
  question, under an explicit abc bound that OpenAI's development states and
  proves; the repository holds no build of it on that proof.
