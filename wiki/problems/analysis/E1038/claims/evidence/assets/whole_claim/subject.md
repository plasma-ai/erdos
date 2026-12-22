# Problem 1038

Frozen 2026-12-22 at 04:03:51 UTC.

The subject is the Darvas–Peng–Tao argument for the infimum, including
the proof calculations, and the passage from Elbert's polynomial theorem
to the supremum under the convention below. There are no native L-claim
rows. The contract is in `verification.md`.

## wiki/problems/analysis/E1038/_index.md

**Statement.** Determine the infimum and supremum of

$$
\lvert \{ x\in \mathbb{R} : \lvert f(x)\rvert < 1\}\rvert
$$

as $f\in \mathbb{R}[x]$ ranges over all non-constant monic polynomials, all of
whose roots are real and in the interval $[-1,1]$.

Here the outer bars denote Lebesgue measure. Both extrema range over
all positive degrees, with multiplicities allowed.

## wiki/problems/analysis/E1038/claims/2026_07_15_darvas_peng_tao.md

Tamás Darvas, Binghui Peng and Runzhou Tao, *A solution to a problem of
Erdős–Herzog–Piranian*, a manuscript posted on the Open Science Framework and
filed on the erdosproblems.com proof-claims tab on 15 July 2026, and posted in
the repository pipeline-math from 15 July 2026 (the move was announced in a
comment on the claim on 19 July, and the pinned revision is of 20 July), claims
the infimum. Writing $L_f=|\{x\in\mathbb R:|f(x)|<1\}|$ and, for a Borel
probability measure $\mu$ on $[-1,1]$ with logarithmic potential
$U_\mu(x)=\int\log|x-t|^{-1}d\mu(t)$, $L_\mu=|\{x:U_\mu(x)>0\}|$, Theorem 1.1
states that $\inf_fL_f=\inf_\mu L_\mu=D$, where
$D=1.834430475762661711090753635125\ldots$ is defined in the paper's Appendix A
as the solution of a system of nonlinear equations.

## Infimum proof and scope

Tamás Darvas, Binghui Peng and Runzhou Tao,
[A solution to a problem of Erdős–Herzog–Piranian](https://github.com/Pengbinghui/pipeline-math/blob/0804de278fdf1d355aea7b584ac5b67e0955f27b/papers/erdos1038/Erdos_1038.pdf),
`papers/erdos1038/Erdos_1038.pdf` at the revision of 20 July 2026.

- `dpt-1-f.png`, `dpt-1-mu.png` and `dpt-2.png` show the conventions
  and Theorem 1.1. The same constant is claimed for the two infima.
- `dpt-3.png`, `dpt-4-27.pdf` and `dpt-28.png` contain §§2–7 and
  Appendices A–C in order, from the start of §2 through the end of
  Appendix C. Use the printed page numbers.
- Section 2 includes the approximation in Lemma 2.2, Corollary 2.3
  and the duality statement in Lemma 2.4. Sections 3–6 contain the
  lower bound through p. 18. Section 7 gives the candidate probability
  measure and the sharpness argument on pp. 18–22. The subject includes
  the measure claim and the transfer to polynomials. There is no extra
  claim of a minimizing polynomial or a unique minimizing measure.
- The exact definition of $D$ uses Lemma A.1 and Definition A.2,
  pp. 22–24. Choose a solution in the stated box to (A.8)–(A.10),
  with the construction in Lemma A.1, and take
  $D=X_{q_*}(u_*)-X_{q_*}(v_*)$ as in (A.17).
  Keep the exact value and the precision of the displayed numerical
  approximations on pp. 2 and 24 distinct.

## Premises from Terence Tao

Darvas–Peng–Tao [11] is Terence Tao,
[Superlevel sets of logarithmic potentials](https://terrytao.wordpress.com/wp-content/uploads/2025/12/erdos-1038-2.pdf),
27 December 2025. `tao-1.png` and `tao-2.png` give the definitions,
lower semicontinuity and notation. `tao-3.png` contains the duality
lemma cited in connection with Darvas–Peng–Tao Lemma 2.4, whose own
statement and proof are on p. 5.

`tao-7.png` and `tao-8.png` give §3, including barycentric replacement,
Lemma 3.2 and the discussion following it. The positivity on $(-1,0)$
for a probability on $[-1,1]$ of nonpositive mean, or on $(0,1)$
for nonnegative mean, is used at (2.2). The normalization of the
distinguished component and its endpoints is used in Lemma 3.1 on
pp. 5–6. Tao discusses a minimizer and the paper applies the argument
to finite atomic measures with $L_\mu<D$. The passage between those
settings is part of the subject. The paper gives its own construction
in §7. No supremum calculation from Tao is a premise here.

## Proof calculations

The [certificates directory](https://github.com/Pengbinghui/pipeline-math/tree/0804de278fdf1d355aea7b584ac5b67e0955f27b/papers/erdos1038/certificates)
is part of the same revision. The supplied reading copies under
`certificates/` had an extra `.txt` on their names. Appendix C on
p. 28 identifies the following inputs.

| Source | Intended use |
| --- | --- |
| `contact_existence.py` | Lemma A.1, signs at (A.12)–(A.14), (A.16), enclosures and comparisons for the constants |
| `erdos1038_forcing_exact.py` | Uniform comparisons for the three-atom potential in Lemma 3.2, pp. 6–7 |
| `erdos1038_exact_endpoint_certificate.py` | Lemma 6.1, (6.4)–(6.7), p. 17, with parameter enclosures imported from `contact_existence.py` |
| `symbolic_endpoint_verifier.py` | Endpoint formulas (B.6) and associated identities, pp. 24–26 |
| `symbolic_contact_verifier.py` | Reductions in Lemma B.1, pp. 26–28 |
| `run_all_certificates.py` | Driver, ordering, environment defaults and output handling for those five programs |

The paper specifies Python 3.13, python-flint 0.8.0 with Arb at
384 bits, and SymPy 1.14. For the driver with no environment overrides,
`ERDOS1038_PHI_TERMS` is set to 50. The standalone endpoint file
defaults to 40. The endpoint argument is `--workers 1`. Default
bisection count is 80 and the forcing and endpoint depth limits are
34 and 22 respectively. All constants and boxes are in the source.
No execution record or computational conclusion is supplied.

For the inclusion property of interval arithmetic, `arb-7.png` is
p. 7, §5 of Fredrik Johansson,
[Arb: Efficient Arbitrary-Precision Midpoint-Radius Interval Arithmetic](https://arxiv.org/pdf/1611.02831v1),
arXiv:1611.02831v1, the preprint for the article cited as [8].
`arb.pyx.txt` contains lines 151–214, 327–352, 500–529, 750–769,
818–838 and 2530–2544 of the
[python-flint 0.8.0 Arb binding](https://github.com/flintlib/python-flint/blob/4920921499af6a70c70b8465f65f5015257b472d/src/flint/types/arb.pyx).
These cover construction, endpoint rounding, comparisons, square root,
logarithm and union. Its MIT notice is in `python-flint-LICENSE.txt`.
The software implementations are external dependencies.

## wiki/problems/analysis/E1038/claims/1966_01_01_elbert.md

The polynomial premise for the supremum is Á. Elbert,
*Über eine Vermutung von Erdős betreffs Polynome, II*,
[Studia Scientiarum Mathematicarum Hungarica 3 (1968), 299–324](https://real-j.mtak.hu/5454/1/StudScientMath_03.pdf#page=301),
Darvas–Peng–Tao [4]. `elbert-299.png` gives the definitions and
(0.1). `elbert-320.png` gives the conclusion of §2, last paragraph.
The two pages are 301 and 322 in the issue scan.

For each $n\ge1$ Elbert takes $f(x)=\prod_{i=1}^n(x-x_i)$ with
$-1\le x_i\le1$, and $E_n$ the supremum of the total length of
$\{x\in\mathbb R:|f(x)|\le1\}$ in this class. The stated bound is
$E_n\le2\sqrt2$, with equality for even degrees at
$(x^2-1)^{n/2}$. This is a literature premise at statement depth.
The application to the present problem uses the strict sublevel set.
For a nonconstant polynomial the equality set lies among the finitely
many roots of $f-1$ and $f+1$. The degree-two witness $x^2-1$ gives
$(-\sqrt2,0)\cup(0,\sqrt2)$ under the strict convention.
