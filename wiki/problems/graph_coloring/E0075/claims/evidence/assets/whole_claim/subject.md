# Problem 75

Frozen on 22 December 2026 at 04:18:11 UTC. Neither claim consumes a
native L-claim.

## wiki/problems/graph_coloring/E0075/_index.md

**Statement.** Is there a graph of chromatic number $\aleph_1$ with $\aleph_1$
vertices such that for all $\epsilon>0$ if $n$ is sufficiently large and $H$ is
a subgraph on $n$ vertices then $H$ contains an independent set of size
$>n^{1-\epsilon}$?

What about an independent set of size $\gg n$?

## wiki/problems/graph_coloring/E0075/claims/2014_01_01_avart_luczak_rodl.md

**Claim.** The results of Avart, Łuczak and Rödl answer the first question
of [[problems/graph_coloring/E0075/_index|Problem 75]] yes. Their graph of type
$112122$ on the triples of $\omega_1$ has order and chromatic number
$\aleph_1$. Any $n$ of its vertices use at most $3n$ ordinals. Relabel
these in increasing order inside $[3n]$. For $n\ge2$ at most
$2\log_2(3n)$ colors suffice, so a largest color class has size at least
$n/(2\log_2(3n))$. This exceeds $n^{1-\epsilon}$ for each fixed
$\epsilon>0$ and all sufficiently large $n$.

## wiki/problems/graph_coloring/E0075/claims/2026_12_12_davis.md

**Claim.** Cinna Davis claims that the linear question of
[[problems/graph_coloring/E0075/_index|Problem 75]] is independent of ZFC if
ZFC is consistent. Under the continuum hypothesis a graph of order and
chromatic number $\aleph_1$ would have independent sets of size at least
$(n+1)/3$ on each nonempty finite set of $n$ vertices. In the proposed
forcing extension every graph on $\omega_1$ with a uniform positive
independence fraction on finite sets would be countably colorable.

## Combined subject

The questions are separate. For the first, `alr_2014.pdf` is Avart,
Łuczak and Rödl, [On generalized shift graphs](https://doi.org/10.4064/fm226-2-6),
pp. 173–180. The subject includes the definitions, §2 through Theorem
2.3(i) for triples, Lemma 3.8 and the deduction in the claim. Only an
upper bound on the finite chromatic number is required.

The second concerns both consistency directions from consistency of ZFC
alone in Cinna Davis's
[version of 12 December 2026](https://github.com/1337isnot1337/solved-conjectures/tree/8ebd7c689eba7df9732e9f3011c379deb9e5b403/results/erdos-hajnal-szemeredi-independence).
The extracts cover [continuum-tree.md](continuum-tree.md) through the
finite bound, [repetitions.md](repetitions.md) through the profile
corollary, [iteration.md](iteration.md) through its conclusion and the
extension argument in [coloring.md](coloring.md) through Properness.
The Proper Forcing Axiom conclusion is outside scope.

## Literature inputs

- `am.pdf`, Asperó and Mota, [arXiv:1712.07724v7](https://arxiv.org/pdf/1712.07724v7),
  pp. 9–12, Definition 2.2 and Lemma 2.3.
- `ms.pdf`, [Mildenberger and Shelah](https://shelah.logic.at/files/94579/951.pdf),
  PDF pp. 10–11, Definition 2.12. The comparison with `sz.pdf`,
  [Shelah and Zapletal](https://shelah.logic.at/files/95269/561.pdf),
  PDF pp. 16–17, Definition 31 and Fact 32, includes the match between
  the condition proved and the iteration hypothesis.
- For Jech 31.7 the substitute is [Shelah, Iterated forcing and changing
  cofinalities](https://shelah.logic.at/files/95523/119.pdf), Israel J.
  Math. 40 (1981), Definition 2.1 on p. 7 (sh119.pdf pp. 1, 7).
  Shelah writes stronger conditions above weaker ones. The countable
  elementary models with a well-order in the language remain elementary
  on forgetting the order. For a maximal antichain I in such a model W,
  the set of conditions extending some member of I is dense and in W.
  Each member of that dense set in W extends a member of I in W by
  elementarity. Thus predensity of the dense set's trace below a master
  condition implies predensity of the antichain's trace there. This
  suffices for the definition. For preservation of ω₁, put a name for a
  proposed enumeration of the ground-model ω₁ and the condition forcing
  it into W. Below that condition take names in W for its ordinal
  values at each natural number, using zero elsewhere. The ordinal
  clause forces all those values into the countable W under one master
  condition, precluding surjectivity.
- For Jech 31.15 the substitute is [Kellner and Shelah, A Sacks real out of
  nowhere](https://shelah.logic.at/files/95361/905.pdf), J. Symbolic
  Logic 75 (2010), §1 p. 51 and reference [6] p. 75 (sh905.pdf).
  The opening iteration convention and the preservation theorem with
  citation [6] give properness of the countable support iteration
  whenever each stage forces the next iterand proper.
- Gödel's constructibility theorem gives consistency of ZFC with GCH
  from consistency of ZFC.
