---
name: factorials_binomials/mahajan_2026_suranyi_conjecture
desc: |
  Mahajan's Lean development claims that $6!\,7!=10!$ is the only nontrivial
  product of two factorials equal to a factorial.
license: Apache-2.0
created: 2026-12-20T03:10:44Z
updated: 2026-12-20T03:10:44Z
---

# factorials_binomials/mahajan_2026_suranyi_conjecture

[[factorials_binomials/_index|..]]

[[factorials_binomials/mahajan_2026_suranyi_conjecture/suranyi|suranyi]]: Mahajan claims a singleton solution set after excluding $n=a+1$ and ordering
$a\ge b$.

***

Siddhartha Mahajan, *Surányi's Conjecture (Erdős Problem 373, suranyi
variant)*, [Lean repository](https://github.com/Siddhartha-Mahajan/suranyi-lean/tree/4bed305bd6c6483ccb9302893305b21e50e759c0),
16 December 2026. The project names Mahajan as author and credits Gemini
and Claude with development and review. Its README reports no independent
human review. The source is linked here. No copy is held.

**Scope.** The comparison covers one declaration in `Solution.lean`.
The README identifies the imported Beal modules as adaptations of
[OpenAI's development](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean).
It describes the changes as lemma renamings. The imports and the finite
certificates have not been checked here.

**Standing.** The [Palomar entry](https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000145-v1.json)
pins `4bed305b` on Lean `v4.35.0-rc2`. It reports verification by
`con-ron` and `nanoda` on 17 December 2026 at 00:26 UTC, allowing
`propext`, `Quot.sound` and `Classical.choice`. Its automated review
was neutral. It flags the account of earlier conditional and
computational results. The check was not replayed here.

## Bears on

- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]] for two factorials only.
