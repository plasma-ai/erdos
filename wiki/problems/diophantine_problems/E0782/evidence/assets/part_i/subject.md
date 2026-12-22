# Problem 782 · Square quasi-progressions

Frozen 2026-12-22T02:48:38Z.

## Statements and formulation

`wiki/problems/diophantine_problems/E0782/_index.md`
(T. F. Bloom, [Problem 782](https://www.erdosproblems.com/782),
accessed 2026-09-04).

**Statement.** Do the squares contain arbitrarily long quasi-progressions? That
is, does there exist some constant $C>0$ such that, for any $k$, the squares
contain a sequence $x_1,\ldots,x_k$ where, for some $d$ and all $1\leq i<k$,

$$
x_i+d\leq x_{i+1}\leq x_i+d+C.
$$

Do the squares contain arbitrarily large cubes

$$
a+\left\{ \sum_i \epsilon_ib_i : \epsilon_i\in \{0,1\}\right\}?
$$

**Statement (modified).** Do the squares contain arbitrarily long
quasi-progressions? That is, does there exist some constant $C>0$ such that, for
any $k$, the squares contain a sequence $x_1,\ldots,x_k$ where, for some
$d\geq1$ and all $1\leq i<k$,

$$
x_i+d\leq x_{i+1}\leq x_i+d+C.
$$

Do the squares contain arbitrarily large cubes

$$
a+\left\{ \sum_i \epsilon_ib_i : \epsilon_i\in \{0,1\}\right\}?
$$

Only part (i) of the modified statement is in question. Squares are
integer squares, including zero. Without the lower bound on $d$ or an
increase condition, repeating a single square with $d=0$ would work for
every length. Brown, Erdős and Freedman, *Quasi-progressions and
descending waves* (1990), authors' copy, p. 2, define a quasi-progression
of diameter $C$ by strict increase and a spread of at most $C$ among the
successive gaps. For an increasing sequence of integer squares of length
at least two, the smallest gap is an integer at least one. Using it as
$d$ gives the modified inequalities whenever the spread is at most $C$.
Conversely those inequalities imply strict increase and that spread
bound. Length one imposes no gap constraint.

## Claim

`wiki/problems/diophantine_problems/E0782/claims/2026_11_18_kitamura.md`

For every real $C>0$ there exists a finite integer $L(C)$ such that for
every positive integer $k$, every real $d\ge1$ and every sequence of
integer squares satisfying the modified inequalities, $k\le L(C)$.
Thus the modified part (i) has answer no. There is no claim about cubes.

The written deduction below expands the argument attributed to Kenta
Kitamura in the claim's mathematical text, citing
`KitaKen1/erdos782-square-quasiprogressions`, README, 20 November 2026.
It concerns the mathematical argument alone.

## External premises

1. J. L. Gerver and L. Thomas Ramsey, *On certain sequences of lattice
   points*, Pacific J. Math. 83 (1979), 357–363,
   [Theorem 1, p. 357](https://doi.org/10.2140/pjm.1979.83.357).
   Let $S$ be a nonempty finite subset of $\mathbb Z^2$ and let
   $M=\max_{v\in S}\|v\|_2$. For integers $K\ge2$, $N\ge1$ satisfying

   $$
   \log_2 N\ge 2^{13}M^4(K-1)^4+\log_2(K-1),
   $$

   every sequence $z_0,\ldots,z_N$ with $z_{i+1}-z_i\in S$ at each
   step has a line containing $z_i$ for at least $K$ distinct indices.

2. Faltings's theorem (Mordell's conjecture), in the form used here.
   A smooth projective geometrically integral curve of genus at least
   two over a number field has finitely many points over that field.
   We use only the field $\mathbb Q$. See J. Solymosi and F. de Zeeuw,
   [*On a question of Erdős and Ulam*](https://arxiv.org/abs/0806.3095v2),
   version 2, §3.1, p. 2, Theorem (Faltings), citing G. Faltings,
   *Invent. Math.* 73 (1983), 349–366, reference [14].

3. For a nonconstant map of degree $b$ between smooth projective
   integral curves over an algebraically closed field of characteristic
   zero, Riemann–Hurwitz gives
   $2g_{\rm source}-2=b(2g_{\rm target}-2)+\sum_P(e_P-1)$,
   where $e_P$ is the ramification index at a source point $P$.
   See Solymosi and de Zeeuw, same version, §3.5, pp. 3–4, smooth case.
   Their §4, p. 7, states the special genus calculation for a double
   cover $y^2=\prod_{j=1}^6(t-\alpha_j)$ with six distinct roots.

## Written deduction

Fix $C>0$ and set $H=\lceil C\rceil$. For $k\ge2$, replace the lower
gap by the smallest actual gap $D$. This is a positive integer with
$d\le D$ and all gaps between $D$ and $D+H$, even if $d$ is real.
Use indices $0,\ldots,k-1$ for the squares.

Take $S=\{(1,u):u\in\mathbb Z,\ 0\le u\le H\}$ and $K=6$.
Then $M=\sqrt{1+H^2}$. Choose an integer $N\ge5$ satisfying the
displayed Gerver–Ramsey hypothesis, depending only on $H$. For
$k\ge N+1$ let $m=k-1-N$, so that indices $m,\ldots,m+N$ form the
last $N+1$ terms. Consider

$$
z_i=\big(i,x_{m+i}-(m+i)D\big),\qquad 0\le i\le N.
$$

These are lattice points, and their steps lie in $S$ by the gap
bounds. The theorem gives indices $0\le i_1<\cdots<i_6\le N$ whose
points lie on one line. Their distinct first coordinates exclude a
vertical line. Its slope $s$ is rational, and $0\le s\le H$ because
between any two selected indices it is the average of the intervening
second-coordinate increments. Put

$$
h_j=i_j-i_1,\qquad X=x_{m+i_1},\qquad q=D+s.
$$

Then $0=h_1<\cdots<h_6\le N$, $q\in\mathbb Q$ and $D\le q\le D+H$.
Subtracting the second coordinates on the line and restoring the
removed linear term gives

$$
r_j^2=x_{m+i_j}=X+qh_j\qquad (1\le j\le6)
$$

for integers $r_j$. Since $q>0$, the rational pair

$$
(t,y)=\left(\frac Xq,\frac{\prod_{j=1}^6 r_j}{q^3}\right)
$$

satisfies $y^2=\prod_{j=1}^6(t+h_j)$ by multiplication of the six
equalities and division by $q^6$.

For each such offset tuple $h$ let $f_h(t)=\prod_{j=1}^6(t+h_j)$.
Its six simple roots ensure that $f_h$ is not a square even in
$\overline{\mathbb Q}(t)$. Thus the equation gives a geometrically
integral double cover. Its affine chart is smooth because a singular
point would require $y=0$ and $f_h(t)=f_h'(t)=0$. At infinity take
$u=1/t$ and $v=y/t^3$, giving $v^2=\prod_{j=1}^6(1+h_ju)$. At
$u=0$ the two values $v=\pm1$ are smooth and unramified, as $2v\ne0$.
These charts give the smooth projective model over $\mathbb Q$ by a
finite map to the projective line (both equations are monic quadratics
in the second coordinate). Each finite root gives ramification index
two, since $y$ is a local parameter there and $t+h_j$ is $y^2$ times
a unit. At every other finite point $2y\ne0$, so the projection is
unramified. Riemann–Hurwitz over $\overline{\mathbb Q}$ now gives
$2g-2=2(-2)+6=2$, hence $g=2$.

Faltings's theorem makes the set of rational points on each such model
finite. There are only finitely many increasing integer tuples
$0=h_1<\cdots<h_6\le N$. Let $T$ be the maximum of zero and all
affine first coordinates of rational points on these finitely many
curves. This is finite and depends only on $N$. In particular
$0\le X/q\le T$. The nonnegative initial square and the lower gap give
$X\ge (m+i_1)D\ge mD$. Consequently

$$
mD\le X\le qT\le(D+H)T,\qquad
m\le(1+H/D)T\le(1+H)T.
$$

It follows that $L(C)=\lfloor N+1+(1+H)T\rfloor$ works, since
$k=m+N+1$ in this case and $k\le N$ already satisfies the bound.
This uses finiteness on a fixed finite list of curves for each $C$.
