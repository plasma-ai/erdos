# Premises and scope of the common argument

The two applications use the same version of the same theorem. Neither
application assumes the other. There are no native L-claim dependencies,
pending premise grades, computational certificates or formal proofs in
this argument.

## Primary text

Hexagon 2612.02598v2, pp. 1–68, supplies the proof being examined.
Theorem 1.1 is the proposed result. Lemma 1.2 is internal to that proof.
Neither may be assumed in a whole review. Use the statement as printed
on pp. 1–2, including (1.1)–(1.3), and the conventions and notation in
§§1.6–1.7, pp. 6–8. The refinement and induction appear in §§1.2–1.3,
pp. 3–4. The construction and estimates for the splitting lemma occupy
§§2–13, pp. 10–68. Some cross-references use “theorem” for a numbered
lemma, proposition or corollary. Match the number to the printed statement.

The three bibliographic citations on p. 1 identify the question and
related formulations. They are [1] Erdős, Hajnal and Rado (1965), §16,
p. 140 after (16.4), [2] Conlon, Fox and Sudakov, arXiv:1501.02474v3,
Conjecture 2.6, and [3] Bloom, Problem 564. No result of these works
is invoked to bound a Ramsey number in this proof. The targets are the
two supplied Statements with their respective Formulations. Historical
bounds in the Formulations are context only.

The following print extracts documented the formulations.

- [Printed pp. 139–140](https://doi.org/10.1007/BF01886396) show §16, from its
  start through the sentence containing (1), in Erdős, Hajnal and Rado,
  *Partition relations for cardinal numbers*, Acta Math. Acad. Sci.
  Hungar. 16 (1965), 93–196, DOI 10.1007/BF01886396, scan pp. 47–48.
- [Page 7](https://arxiv.org/pdf/1501.02474v3#page=7) shows Conjecture 2.6 in
  Conlon, Fox and Sudakov,
  *Recent developments in graph Ramsey theory*, arXiv:1501.02474v3,
  §2.2, p. 7, with $r_3(t)$ the diagonal two-color number $r_3(t,t)$.

## Elementary background

The paper uses finite sums, probability and conditional expectations,
elementary calculus, convexity, Jensen, Hölder, Cauchy–Schwarz, Markov,
union bounds and finite-dimensional linear algebra. Relevant forms of
the background facts follow. Their applications are part of the subject.

- On a finite space with probabilities $P,R$, use
  $D(P\Vert R)=\sum_{P(x)>0}P(x)\log(P(x)/R(x))$, infinite if $P$ charges
  a zero of $R$. For joint laws with $P\ll R$, expanding the log ratio
  gives $D(P\Vert R)=D(P_X\Vert R_X)+
  \sum_xP_X(x)D(P_{Y\mid x}\Vert R_{Y\mid x})$, with zero-mass
  summands omitted. Nonnegativity follows by Jensen. Passing to a
  marginal therefore cannot increase divergence.
- For a finite nonnegative measure $R$ and $0<Z=\sum_x e^{f(x)}R(x)<\infty$,
  the probability $S=e^f R/Z$ gives
  $D(P\Vert R)-P(f)+\log Z=D(P\Vert S)$ on the positive support.
  This yields the entropy inequality and the variational supremum
  $\log Z=\sup_P(P(f)-D(P\Vert R))$ with equality at $S$. One can
  restrict the supremum to laws supported where $e^fR>0$. Zero
  normalizers require separate treatment. See §1.6 and (4.1)–(4.3).
- The norm $\|P-R\|_1$ in §1.6 is the sum of the absolute differences.
  For probabilities, projecting to the indicator of $\{P>R\}$ gives
  Bernoulli parameters differing by half this norm. At a fixed second
  parameter in $(0,1)$ the binary divergence has second derivative
  $1/(x(1-x))\ge4$ in its first parameter, and minimum zero at equality.
  Thus $\|P-R\|_1^2\le2D(P\Vert R)$, with endpoints by continuity or
  the support convention.
- Finite real matrices between weighted Euclidean spaces have singular
  value decompositions after null coordinates are suppressed. The
  positive eigenvalues of $A^*A$ and $AA^*$ agree with multiplicity,
  by applying $A$ and $A^*$ on each positive eigenspace. The trace
  and product estimates in §§2.2–2.3 are part of the paper's argument.
- A lower semicontinuous extended-real function on a nonempty compact
  set attains its minimum. Existence and support assertions for the
  particular optimization in §§4.1–4.2 must be checked from its definitions.
- For a nonnegative supermartingale $M_j$ with $\mathbb E M_0\le1$,
  $\Pr(\max_{0\le j\le k}M_j\ge b)\le1/b$ for every $b>0$ and finite
  $k$. Freeze at the first crossing and take expectations by conditioning
  one step at a time. Increasing $k$ gives the corresponding bound for
  ever crossing. The processes, filtrations, rejection rules and finite
  termination in §5 remain to be examined.

Uniform dependence on the parameters, all comparisons of supports and
all choices of tolerances and exponents in this particular manuscript
belong to the argument under examination.
