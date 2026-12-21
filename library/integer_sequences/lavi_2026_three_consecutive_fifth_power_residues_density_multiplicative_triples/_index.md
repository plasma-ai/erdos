---
name: integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples
desc: |
  States that every completely multiplicative function into the third or
  fifth roots of unity equals 1 at three consecutive integers for a set of
  starting points of positive lower density, and deduces that Lambda(5,3) is
  finite: every large prime has three consecutive fifth-power residues
  starting at or below an absolute constant, for which no value is given.
license: CC-BY-4.0
created: 2026-12-17T01:33:20Z
updated: 2026-12-17T07:45:12Z
---

# integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples

[[integer_sequences/_index|..]]

[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/corollary_1_2|corollary_1_2]]: States that some integer B_0, for which the paper gives no value, bounds the
least start of three consecutive ones for every completely multiplicative
function into the fifth roots of unity, and that Lambda(5,3) is therefore
finite: every large prime has three consecutive fifth-power residues
starting at or below B_0.

[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/proposition_2_2|proposition_2_2]]: States that in a compact metrizable connected abelian group there are no
subsets A, B, C, D of a set S, each of measure at least 1/5, such that
almost no three-term progression has its terms, in order, in A, S, B, or in
S, A, C, or in S, B, D. An example in the paper's Section 8 shows that this
fails when 1/5 is replaced by 1/6 or any smaller number.

[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/theorem_1_1|theorem_1_1]]: States that, for l = 3 or 5, every completely multiplicative function f
into the l-th roots of unity equals 1 at n, n+1 and n+2 for a set of n of
positive lower density, and that if f has infinite pretentious distance
from every Dirichlet character, then for every value c and every fixed step
h it equals c at n, n+h and n+2h for a set of n of positive lower density.

***

Yair Lavi, *Three consecutive fifth-power residues and the density of
multiplicative triples*, preprint (25 pp.), Zenodo, version 1, DOI
10.5281/zenodo.25309371. The record was created on 16 December 2026 (23:37
UTC) and gives the publication date 17 December 2026, which is also the date
the PDF prints. The edition read is that record's PDF; labels and pages below
are its own.

**Standing.** A preprint that has not been peer reviewed; no outside review of
it is known. Its Acknowledgments (p. 23) say that its proofs "were developed
by OpenAI's GPT models (Sol and Astra) and Anthropic's Claude Fable models
under the author's guidance", that the author "has reviewed the resulting
proof arguments", and that the author "takes full responsibility for the
contents of this paper". The results below are therefore what the preprint
states.

The paper concerns the second question of
[[../wiki/problems/integer_sequences/E0436/_index|Problem 436]], whether
$\Lambda(k,3)$ is finite for every odd $k$. Here $\Lambda(k,m)$ is the limsup,
over primes $p$, of the least start of $m$ consecutive nonzero $k$th powers
modulo $p$. Its main result,
[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/theorem_1_1|Theorem 1.1]]
(p. 2), is about completely multiplicative functions $f$ from the positive
integers to the $\ell$th roots of unity with $\ell\in\{3,5\}$: the $n$ with
$f(n)=f(n+1)=f(n+2)=1$ have positive lower natural density, and if $f$ has
infinite pretentious distance from every Dirichlet character, the same holds
for every $\ell$th root of unity in place of $1$ and for every fixed step.
[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/corollary_1_2|Corollary 1.2]]
(p. 2) takes $\ell=5$ and deduces by compactness one bound $B_0$ that serves
for every such $f$, and from it $\Lambda(5,3)<\infty$.

**The proof, by section.**

- Section 1 (pp. 1--4) states the results, proves the corollary and compares
  the paper with earlier work.
- Section 2 (pp. 4--10) proves
  [[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/proposition_2_2|Proposition 2.2]],
  the new step: on a compact connected abelian group, four subsets of one set,
  each of measure at least $1/5$, cannot satisfy three conditions on
  three-term progressions at once. This section uses no number theory.
- Section 3 (pp. 10--12) proves the first part of the theorem by a sieve when
  $f$ is at finite distance from a Dirichlet character (Lemma 3.1), and
  prepares the other case (Lemma 3.2).
- Section 4 (pp. 12--15) assumes that triples of some value have lower density
  zero and builds a shift-invariant limiting law from logarithmic averages
  over suitable intervals, together with the residues of $n$ to all moduli.
- Section 5 (pp. 15--18) projects the three-term averages of that law to a
  rotation on a compact group, whose connected part carries functions of
  integral $1/\ell$. For any countable set of steps that preserve the chosen
  value, their progression integrals vanish at each of those steps on almost
  every ergodic component (Proposition 5.1).
- Section 6 (pp. 19--20) shows that a proportion tending to $1/\ell$ of the
  sampled steps preserves the value (Lemma 6.1).
- Section 7 (pp. 20--22) takes two averages near zero, first over the
  position, using the retained steps, and then over the difference, obtains
  the four sets that Proposition 2.2 excludes, and passes from step $1$ to
  step $h$ by dilation.
- Section 8 (pp. 22--23) discusses the limits of the method.

**Outside theorems.** Besides standard facts the paper takes four inputs from
other papers without proving them. Tao's sumset inequality on connected groups
and its inverse theorem (arXiv:1711.04337, Theorems 1.1 and 1.5; the second is
the paper's Theorem A, p. 5) give the sumset lemma behind Proposition 2.2.
Tao's theorem on logarithmically averaged two-point correlations
(arXiv:1509.05422, Corollary 1.5; Theorem B, p. 13) makes the values of $f$ at
two places uncorrelated in the limiting law. The structure theorem of Tao and
Teräväinen for logarithmically averaged correlations (arXiv:1708.02610,
Theorem 1.2; Theorem C, p. 14) says how triple frequencies change when the
step is multiplied by a unit. A distance estimate of Klurman, Mangerel and
Teräväinen (arXiv:2304.05344, Lemma 5.1, which the paper gives as Lemma 6.1 of
the published version) enters Lemma 3.2 (p. 11). None of these papers is held
in this library.

**What it does not give.** The compactness argument yields no value of $B_0$
(p. 22), so the paper has no explicit upper bound for $\Lambda(5,3)$. It
proves no finiteness for odd $k\ge7$, and nothing on the growth of
$\Lambda(k,3)$. The method stops short of $k=7$ because it needs sets of
measure $1/\ell\ge1/5$: Section 8 gives arcs on the circle, of length $1/k$
for any $k\ge6$, that satisfy all the conditions of Proposition 2.2 except the
measure bound, so the proposition fails with $1/6$ in place of $1/5$. The
arguments do not decide the thresholds strictly between $1/6$ and $1/5$
(p. 23). The method also uses that $\ell$ is prime (p. 3).

**Relation to earlier work** (pp. 1--4, 10--11, 23 and reference [16], p. 24,
as the paper tells it). Finiteness for pairs is Hildebrand's theorem
([[integer_sequences/hildebrand_1991_consecutive_kth_power_residues_ii/_index|card]]),
and for triples the paper cites $\Lambda(3,3)=23532$ of Lehmer, Lehmer, Mills
and Selfridge and $\Lambda(k,3)=\infty$ for even $k$. It credits Plasma AI's
research notes on this problem, which are this corpus's
[[../wiki/research/leads/odd_multiplicative_triples/_index|lead on odd-order triples]],
with the finite-distance case, Lemma 3.1, which is the bounded-distance case
of Theorem W there; with the case $C=1$ of Lemma 3.2, which is Lemma U there;
with a conditional argument from a three-point correlation conjecture; with a
ternary model at odd orders $k\ge7$ that illustrates the limits of
correlation and dilation information; and with the exclusion of one arc model
at order five. The paper proves both lemmas itself and does not rest on the
notes. It also credits E. Sufiyanov with the finite-distance case, with a
precursor of Sections 4 and 5 and with a computational lower bound
$\Lambda(5,3)\ge3669607237$, which it does not use; and notes in C. Davis's
collection, whose proofs it says are credited there to OpenAI Codex, with
Lemma 3.2 for every fixed $C\ge1$, with a precursor of Sections 4 and 5 and
with the two averages that Section 7 adapts. It says that, for $\ell=3$ and
$5$, the constraints in that collection already imply the configuration of
four sets and, for $\ell=5$, confine the measure of the common set to
$[2/5,3/5]$; it names the exclusion of that configuration as its own
contribution in Proposition 2.2 (p. 4). It also says that, to the author's
knowledge, the positive lower density of the triples of ones is new in this
generality (p. 3). The works of Sufiyanov and Davis are not held in this
library.

**License.** The file prints no notice. The Zenodo record,
<https://doi.org/10.5281/zenodo.25309371>, read 2026-12-17, names the Creative
Commons Attribution 4.0 International license, so the term is CC-BY-4.0. The
author's page for the paper,
<https://yair-lavi.com/publications/three-consecutive-fifth-power-residues/>,
read the same day, names no license and shows a copyright line of 2026 in the
author's name. The library holds the record's PDF and its transcription.

**Read status.** Claims checked for Theorem 1.1, Corollary 1.2 and Proposition
2.2, read clause by clause on the print. The proof was also read step by step,
by Claude Opus 5.5 and separately by Claude Fable 5.2, and no error was found.
The paper says that its proofs were developed by OpenAI's GPT models and
Anthropic's Claude Fable models, so the Fable reading is not independent of
it. Both readings are the corpus's own, not a filed check or an outside
review, and the results are recorded as stated, not as verified here. The
statements of the four outside inputs above were compared with their arXiv
texts, and the paper applies them within their hypotheses; their proofs were
not read.

Source: <https://doi.org/10.5281/zenodo.25309371>.

**Bears on.** [[../wiki/problems/integer_sequences/E0436/_index|#436]]

**Results.**

- Theorem 1.1 (p. 2): for a completely multiplicative function into the third
  or fifth roots of unity, the triples of ones at consecutive integers have
  positive lower density; if the function has infinite pretentious distance
  from every Dirichlet character, so do the triples of every value at every
  fixed step (result page
  [[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/theorem_1_1|theorem_1_1]]).
- Corollary 1.2 (p. 2): the uniform bound $B_0$ for completely multiplicative
  functions into the fifth roots of unity, and $\Lambda(5,3)<\infty$ (result
  page
  [[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/corollary_1_2|corollary_1_2]]).
- Proposition 2.2 (p. 6): the obstruction on compact connected abelian groups,
  with the example that shows it fails at $1/6$ (result page
  [[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/proposition_2_2|proposition_2_2]]).
