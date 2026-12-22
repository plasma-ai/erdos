## The estimate at issue

Fix positive real $A,B,L,c$. Let $N$ grow and take **any** six integral
affine forms $\psi_i(n)=\ell_i n+b_i$ on $\mathbb Z^2$, with pairwise
nonproportional rows, satisfying
$$
 \sum_i \left(|b_i|/N+\|\ell_i\|_1\right)\le L\log^B N.
$$
Let $K\subset[-N,N]^2$ be convex of area $V\ge cN^2/\log^A N$,
with every $\psi_i\ge N^{9/10}$ on $K$. For each prime $p$ let
$$
 \beta_p=(1-1/p)^{-6}\Pr_{n\bmod p}(\forall i,\ p\nmid\psi_i(n)).
$$
Assume every $\beta_p>0$. Writing $\Lambda'$ for $\log p$ at a positive
prime and zero elsewhere, the assertion needed is
$$
 \sum_{n\in K\cap\mathbb Z^2}\prod_i\Lambda'(\psi_i(n))
   = V\prod_p\beta_p\,(1+o(1)).                                      \tag{1}
$$
The supremum of the absolute *relative* error tends to zero over all the
data with these fixed bounds. There is no requirement that the constants,
slopes or body be fixed as $N$ varies. At each unexceptional prime every
single zero set has density $1/p$ and each pair intersects in density
$1/p^2$. The first two inclusion-exclusion bounds give
$\beta_p=1+O(p^{-2})$. Only divisors of the product of the fifteen
nonzero determinants can be exceptional. This proves the convergence and
positivity needed from Lemma 1.2. Even at an exceptional prime a form
cannot vanish identically, by admissibility. Thus for $p>6$ the lower bound
$(1-6/p)(1-1/p)^{-6}=1-15/p^2+O(p^{-3})$ holds, and the finitely many
smaller primes have the bound $p^{-2}(1-1/p)^{-6}$. In particular the
product has an absolute positive lower bound, without any bound from above.

Bienvenu p. 83 specifies the limiting variable and parameter subscripts.
Page 84 has a multiplicative $1+o_{d,t,A,B,L}(1)$ and the prime-supported
weight. Changing $A$ to $A+1$ absorbs $c$ for $c\log N\ge1$. A purported
bad sequence at unbounded scales would itself be data satisfying these
fixed bounds. Thus Li's single threshold in Proposition 7.1 follows from
the literal source statement. The lower bound on the forms makes the
archimedean factor exactly $V$. Definition 1.1 is phrased for $d,t\ge2$.
Li's words “positive integers” in Proposition 7.1 reach beyond that
definition at 1. No such case is needed here.

## Independent derivation of (1)

### Explicit literature hypotheses and their limits

The only deep inputs below are these versions of the two results cited
on Bienvenu pp. 83, 94, 100 as [7], [6], and in Li as [5], [4].

* **Inverse theorem, GI(4).** For each $\delta>0$, any 1-bounded function
  on an integer interval of growing length with normalized $U^5$ norm at
  least $\delta$ correlates in normalized absolute average by at least
  $c(\delta)>0$ with $F(g^n x)$ on a member of a finite list of compact
  nilmanifolds $G/\Gamma$ of step at most 4. Here $G$ is connected,
  simply connected and nilpotent, $\Gamma$ a discrete cocompact lattice,
  and $F$ is 1-bounded and Lipschitz with norm bounded in terms of
  $\delta$ in fixed metrics. The interval norm is the cube average on
  internal integer cubes, normalized by their count, to power $1/32$
  with alternating conjugations. This is the bounded-function inverse
  theorem of Green, Tao and Ziegler, *An inverse theorem for the Gowers
  $U^{s+1}[N]$-norm*, Ann. of Math. 176 (2012), 1231–1372, at $s=4$.
* **Möbius orthogonality.** On each fixed such nilmanifold, including
  finite products and a circle, uniformly over $g,x$ and $F$ with fixed
  Lipschitz and supremum bounds, for each fixed $J>0$,
  $|\sum_{d\le U}\mu(d)F(g^d x)|\ll_J U\log^{-J}U$ for $U\ge 3$.
  Dependence on the space and function bounds is allowed. This is the
  linear-orbit instance of Green and Tao, *The Möbius function is strongly
  orthogonal to nilsequences*, Ann. of Math. 175 (2012), 541–566.

These are explicit hypotheses for this repair. No short-interval prime
estimate or unbounded-function inverse theorem is assumed.

Throughout, a fixed logarithmic power may change from line to line.
All dimensions, numbers of factors, and logarithmic exponents in a limit
are fixed first. Put $w=\log\log N$. A modulus $D$ below is at most a
fixed power of $\log N$ and divisible by all primes up to $w$.
Write $\rho_D=\varphi(D)/D$.

### 1. Divisor estimates for the precise weights used

Choose a real smooth $\chi$ supported in $[-1,1]$, equal to 1 near 0.
Set $c_\chi=\int_0^\infty\chi'(u)^2\,du$, $R=N^\gamma$, and
$$
 S(y)=-\sum_{d\mid y}\mu(d)\log d\,\chi(\log d/\log R),\qquad
 V_R(y)=\frac{\log R}{c_\chi}
      \left(\sum_{d\mid y}\mu(d)\chi(\log d/\log R)\right)^2.
$$
For positive $y$ between $N^{4/5}$ and $N\log^{O(1)}N$ and fixed
small $\gamma$, $\rho_D\Lambda'(y)$ is bounded by a constant times
$\rho_D V_R(y)$, since only $d=1$ contributes inside the square at a
prime. Use the nonnegative majorant
$\nu(y)=(1+\rho_D V_R(y))/2$ for the centered weight, up to a constant.

Consider $m$ arguments $y_i=b_i+D L_i(z)>0$ with $(b_i,D)=1$,
where the $L_i$ have integral linear parts nonzero and pairwise
independent modulo every $p\nmid D$. On a cube of side
$H\ge N/\log^{O(1)}N$ of integer variables, any product taking one
factor $\rho_D S$ or $\rho_D V_R$ at each argument has mean $1+o(1)$
if $4m\gamma<1/2$. On a convex piece of this cube, with the same
normalization by $H^{\dim z}$, the main term is its volume fraction
with additive $o(1)$. This also holds with factors $\nu$ by expansion.
Here and below fixed-dimensional convex boundary errors follow by
covering the boundary by grid cells. For mesh $s\le H$, there are
$O((H/s)^{\dim z-1})$ such cells. Indeed group boundary points by
a largest normal component and its sign. Within one group their heights
in that direction differ by at most a fixed multiple of the distance
of their projections, by the two supporting inequalities. Each projected
grid column therefore meets only boundedly many cells of that group.

To prove the estimate, expand at most $2m$ divisor sums. For each tuple
its common period is at most $R^{2m}$. Complete period cells give the
Chinese remainder density with total normalized boundary error
$O(R^{4m}\log^m N/H)=o(1)$ after summing. To evaluate the density put
$\eta(u)=-u\chi(u)$ for a single sum and $\eta=\chi$ for both sums
in a square. Extract $\log R$ per argument and $1/c_\chi$ per square.
Use Fourier inversion
$$
 \eta(u)=\int_{\mathbb R}\widehat\eta_*(t)e^{-(1+it)u}\,dt,
 \qquad z_j=(1+it_j)/\log R,
$$
where the transform of $e^u\eta(u)$ uses this normalization and decays
faster than any power. Extend the density sums to all divisors before
integrating, since the cutoff vanishes beyond $R$. Absolute convergence
after insertion follows from the Euler bound
$\prod_p(1+O_m(p^{-1-1/\log R}))\ll_m(\log R)^{O_m(1)}$, by the zeta
Euler product. Thus $|t_j|>\sqrt{\log R}$ in any variable costs $o(1)$
including the extracted powers.

At $p\mid D$ the local sum is 1. Elsewhere, selections involving two
different arguments contribute $O_m(p^{-2})$ by independence of the two
rows. A single divisor selection contributes $-p^{-1-z_j}$, and choosing
both at the same square contributes $p^{-1-z_j-z_k}$. The product thus
equals, up to relative $1+O_m(1/w)$, the product of
$\zeta(1+z_j)^{-1}$ for each slot and
$\zeta(1+z_j+z_k)$ for each square, with factors at $p\mid D$ omitted.
Restoring complete zeta functions costs the multiplier
$\rho_D^{-m}(1+o(1))$, since at $z=0$ the local zeta product is
$(1-1/p)^m$ and
$\max |z_j|\sum_{p\mid D}(\log p)/(p-1)=o(1)$.
Use $\zeta(1+z)=1/z+O(1)$ in the remaining range. With the extracted
$\log R$, a single argument leaves the multiplier $1+it_j$ and a
square leaves
$(1+it_j)(1+it_k)/(2+it_j+it_k)$ before dividing by $c_\chi$.
These grow at most polynomially, so integration preserves the $o(1)$
errors. The first integral is $-\eta'(0)=1$. The second is
$\int_0^\infty\chi'(u)^2du=c_\chi$, by writing the reciprocal denominator
as the integral of $\exp(-(2+it_j+it_k)u)$ over $u\ge0$.
This proves the estimate with the claimed uniformity.

It applies also on $\mathbb Z/M$ represented by $[M]=\{1,\ldots,M\}$
with $M\ge N/\log^{O(1)}N$, to bounded-coefficient linear expressions
reduced into $[M]$. Partition by the finitely many possible wrap integers.
Each piece is convex, the added constants are multiples of $D$ in
the prime arguments, and the linear parts are unchanged.

### 2. Translated prime weights on intervals

Fix any $C$. Suppose $N/\log^C N\le M\le N\log^C N$ is integral,
$D\le\log^C N$ is as above, $(a,D)=1$, and
$$
       N^{4/5}\le Dn+a\le N\log^C N \quad (1\le n\le M).
$$
There is **no reduction of $a$ into $[D]$**. On the cyclic group
$G_M=\mathbb Z/M$ using representatives $[M]$, I claim
$$
       f(n)=\rho_D\Lambda'(Dn+a)-1,\qquad \|f\|_{U^5(G_M)}=o(1).
                                                                    \tag{2}
$$
Use $r=5$. Cube averages use uniform independent $x,h_1,\ldots,h_r$
and vertices $x+\omega\cdot h$ for $\omega\in\{0,1\}^r$.
The Gowers norm is the $2^{-r}$ power of the average of the alternatingly
conjugated vertex product. I use the elementary cube Cauchy–Schwarz
inequality bounding a mixed average in absolute value by the product of
the vertex norms. Indeed put $x=\sum u_j^0$, $h_j=u_j^1-u_j^0$ with all
$u_j^b$ independent uniform. Each vertex becomes $\sum u_j^{\omega_j}$.
Cauchy–Schwarz in all variables except the two copies of coordinate $j$
bounds the average by the geometric mean of the two averages formed by
reflecting each side into the other, with conjugation. Repeat for every
$j$. This proves both the box and the group versions, and expansion gives
the norm triangle inequality.

Use $\gamma$ small enough for $2^r$ forms in step 1. The cube rows
$(1,\omega)$ have the required independence. Expanding centered products
therefore gives
$$
 \|\rho_D S(D\,\cdot+a)-1\|_{U^r}=o(1),\qquad
 \|\nu(D\,\cdot+a)-1\|_{U^r}=o(1).
                                                                    \tag{3}
$$
Denote the latter majorant before subtracting 1 by $\nu_0$.
Then $|f|\le C_0\nu_0$ with fixed $C_0$ and $\|f\|_{U^r}=O(1)$, by
the full positive cube estimate.

**Bounded approximation.** Put
$$
 T_{\mathbf u}(x)=\mathbb E_h\prod_{\omega\ne0}
                         u_\omega(x+\omega\cdot h),\qquad
 T_f=T_{(f,\ldots,f)}.
$$
Use as real tests $T_f$ and the real and imaginary parts of every
$T_{\mathbf u}$ with $|u_\omega|\le1$. These tests are uniformly
bounded. For $T_f$, fix $x$ and apply step 1 to the distinct nonzero
binary rows $\omega$ in $h$ and the majorant of $f$.

For any fixed number $m$ of tests their product $P$ satisfies
$$
                |\mathbb E_x b(x)P(x)|\ll_m \|b\|_{U^r}.              \tag{4}
$$
Expand complex parts, and write the independent increments of the $m$
tests as $h+k^{(j)}$ with $h,k^{(1)},\ldots,k^{(m)}$ independent uniform.
For fixed $k$, cube Cauchy–Schwarz gives the right side without its
constant, times
$\prod_{\omega\ne0}\|\prod_j u_{j,\omega}(\,\cdot+\omega\cdot k^{(j)})\|_{U^r}$.
Hölder in $k$ uses moments of order $2^r$. In such a moment the
potentially unbounded factors are bounded by products of $|f|$ at
$$
          x+\alpha\cdot h'+\omega\cdot k^{(j)}
             \qquad(\alpha\in\{0,1\}^r).
$$
The rows are distinct with initial coefficient 1 and independent in
pairs over every prime field, since $\omega\ne0$ and the $k$ blocks
are separate. Step 1 bounds each such moment by $O_m(1)$, using a
new, smaller fixed $\gamma_m$ for at most $m2^r$ forms. This is legitimate
because the factors being bounded are the actual primes and 1. The
original $\nu_0$ and $C_0$ in (3) stay fixed. This proves (4).

For any fixed $\epsilon>0$ there is a real function $g$ with
$|g|\le C_0$ and
$|\mathbb E(f-g)T|\le\epsilon$ for all tests once $N$ is large.
Otherwise finite-dimensional separation of the vector of test pairings
from the image of the bounded functions plus the $\epsilon$ cube gives
a signed convex combination $P$ of tests with
$\mathbb E fP>C_0\mathbb E|P|+\epsilon$.
A finite obstructing set suffices by compactness. But the left side is
at most $C_0\mathbb E\nu_0|P|$. Uniformly approximate $|u|$ on the
fixed test range by a polynomial to accuracy less than
$\epsilon/(4C_0)$. For the polynomial the difference of the two means
is $o(1)$ by (3), (4) and expansion, since the sum of absolute coefficients
of the signed combination is at most 1. The approximation costs at most
$(2+o(1))\epsilon/(4C_0)$ before multiplication by $C_0$. This contradicts
separation.

If (2) fails along a sequence, choose these approximations with
$\epsilon\to0$ sufficiently slowly. Then
$\mathbb E gT_f=\|f\|_{U^r}^{2^r}+o(1)$ stays bounded below along a
subsequence. Cube Cauchy–Schwarz and $\|f\|_{U^r}=O(1)$ imply
$\|g\|_{U^r}\gg1$.

**What the inverse theorem detects.** Partition $[M]$ into 16 consecutive
near-equal intervals. One interval $I$ has $\|g1_I\|_{U^r(G_M)}\gg1$
by the triangle inequality. Its cubes are precisely the ordinary integer
cubes inside $I$, since all additive square relations lift from residues
when twice the length is less than $M$. The number of these cubes is at
most $M^{r+1}$. Thus the normalized interval norm of $g/C_0$ is bounded
below. GI(4) gives
$$
        |\mathbb E_{n\in[M]} g(n)1_I(n)F(u^n x)|\gg1               \tag{5}
$$
with the uniform bounds above. A translate of the starting point handles
the choice of $I$.

Here are details converting (5) to tests, to avoid assuming any inverse
theorem for unbounded weights. For a fixed such nilmanifold the missing
vertex of a cube $(u^{n+\omega\cdot h}x)_\omega$ is continuously
determined by the others, including on the closure of all such cubes.
To see this, write $G_0=G_1=G$, $G_{j+1}=[G,G_j]$ for $j\ge1$,
so $G_r=1$. In $G^{2^r}$ use the subgroup generated by putting an
element of $G_{|A|}$ on the face $\omega_i=1$ for $i\in A$, and identity
off it, for all $A\subseteq[r]$. It contains the linear orbit cubes
before passage to the quotient, by a constant factor and the singleton
faces. Every product has an ordered factorization, one factor per face
in increasing order of $|A|$ with ties fixed. Indeed the commutator of
two face factors is on their union with value in the corresponding
group, by $[G_i,G_j]\subseteq G_{i+j}$ for positive $i,j$ and normality
for a constant face. The subgroup of any remaining suffix is therefore
normalized by earlier factors, which gives collection in this order.
Evaluation in that same subset order recovers the factors successively.

Each $G_j/(\Gamma\cap G_j)$ is compact. In exponential coordinates the
projection of $\log\Gamma$ spans the abelianization by compactness of
$G/\Gamma$. Iterated commutators of lattice elements then span each
$G_j/G_{j+1}$ over the reals, since the corresponding leading terms
are the iterated Lie brackets. Choose a spanning basis there, reduce in
its compact parallelepiped and proceed in $G_{j+1}$, using compact lifts
in exponential coordinates. This gives a compact set of representatives
at each level. Right multiplying by lattice face factors successively
thus reduces the ordered factors to compact sets without changing the
earlier ones. The image of the cube subgroup in $(G/\Gamma)^{2^r}$ is
compact. If two images agree except at the all-ones vertex, their
pointwise quotient in the group (first lift inverted times second lift)
has lattice values at all proper subsets. Hence all proper factors are
in the lattice by successive recovery, and the final factor is trivial.
Reflection of the coordinates gives the assertion at zero too, since a
reflected face factor expands into face factors on subsets by
inclusion-exclusion, with values in the required groups. Compactness
now gives continuity of recovery.

Consequently on those cubes $F$ at zero can be uniformly approximated
to any **fixed** accuracy by a finite sum of products of Lipschitz
functions at the other vertices. This follows from Stone–Weierstrass on
the compact projection onto those vertices. The bounds and number of
terms can be uniform by a finite uniform net of the bounded Lipschitz
family on each of the finitely many spaces.

Replace $1_I(n)$ in (5) by a smooth periodic cutoff in $n/M$ inside
$I$ losing arbitrarily little, since $g$ is bounded and the two endpoint
strips can have arbitrarily small fixed relative size. Average over
increments with smooth periodic weights of integral 1 in each $h_j/M$,
supported between $1/(20r)$ and $1/(10r)$ for intervals in the first
half, and on the reflected negative range otherwise. Their discrete
means tend to 1. Use signed lifts of these increments. All vertices
remain in $[M]$ on the support. Insert the cube approximation, then
approximate the smooth weights by finite trigonometric polynomials.
All accuracies can be fixed to preserve a positive correlation in (5).
Every resulting character of $(n,h)$ is a product of characters of
the nonzero vertices, since
$n=(n+h_1)+(n+h_2)-(n+h_1+h_2)$ and $h_i=(n+h_i)-n$.
After fixed rescaling, some test $T_{\mathbf u}$ therefore has
$|\mathbb E gT_{\mathbf u}|\gg1$, where every $u_\omega$ on $[M]$ is
a 1-bounded Lipschitz nilsequence of uniformly bounded complexity.
Characters only add circle factors. The approximation of $f$ by $g$
implies the same lower bound for $|\mathbb E fT_{\mathbf u}|$.

**Contradiction by Möbius orthogonality.** The pairing with
$\rho_D S(D\,\cdot+a)-1$ is $o(1)$ by (3) and cube Cauchy–Schwarz.
Prime powers of exponent at least two contribute $o(1)$ on replacing
$\Lambda'$ by $\Lambda$, since there are $O(\sqrt Y\log Y)$ up to
$Y=N\log^C N$ and each logarithmic weight is $O(\log Y)$.
It remains to bound the pairing with $\rho_D(\Lambda-S)(Dn+a)$.
For fixed increments, the product of the test functions is a bounded
Lipschitz nilsequence on each of $O_r(1)$ intervals, cutting at the
wrap points. Translations change starting points only.

Use $\Lambda(y)=-\sum_{d\mid y}\mu(d)\log d$. In the difference only
$d\ge R^\eta$ matter for some fixed $\eta>0$. Write $Dn+a=dl$.
For fixed $l\le Y/R^\eta$, the admissible $d$ lie in an interval up to
$Y/l$, in the residue class $dl\equiv a\bmod D$ (empty unless
$(l,D)=1$). Its indicator is an average of $D$ characters with unimodular
phases. The nilsequence at $(dl-a)/D$ extends to all integer $d$ by
using the group element $u^{l/D}$ and shifted point $u^{-a/D}x$ in
each factor, with real powers defined by the exponential map.
The character introduces a circle factor. Thus Möbius orthogonality
applies uniformly. Endpoint subtraction and partial summation with
$\log d(1-\chi(\log d/\log R))$, of size and total variation
$O(\log N)$, cost
$$
     O_J\big((Y/l)\log^{1-J} N\big)
$$
per $l$, since all relevant endpoints are at least $R^\eta$ up to
rounding. Summation gives $O_J(Y\log^{2-J}N)=o(M)$ for sufficiently
large fixed $J$. This is uniform in the shifts, increments and modulus.
It contradicts the lower bound for the pairing with $f$, proving (2).
The use of an arbitrary logarithmic saving here is precisely what
allows the translated intervals.

### 3. Six forms and the area term

For $\ell_j=(a_j',b_j')$ put $v_j=(-b_j',a_j')$ and
$q_{ij}=\ell_i v_j$. These vanish precisely on the diagonal. Take
$$
 D=\prod_{p\le w}p\ \prod_{i<j}|q_{ij}|.
$$
It is polylogarithmic by the coefficient bounds and
$\sum_{p\le w}\log p=O(w)$ (bound the primes in each dyadic interval
by the corresponding central binomial coefficient). Choose fixed $E$
large enough that
$D(1+\max_j\|v_j\|+\max_{ij}|q_{ij}|)\le\log^E N$ eventually.
Put $U=N/\log^{A+10}N$, trim $K$ to
$K_0=K\cap\{\psi_i\ge U\ \forall i\}$ and take
$H=\lfloor N/\log^{A+14+E}N\rfloor$.
The removed strips have area $O(NU)$ and $O(N(U+1))$ lattice points,
by slicing in a coordinate with nonzero integral coefficient.
Their weighted cost is $o(V)$. Average over the translations
$$
                 n\longmapsto n+D\sum_{j=1}^6 v_j h_j,
                 \qquad h_j\in[H].
$$
For each translation the symmetric difference with $K_0$ costs
$O(N(1+D H\max\|v_j\|)\log^6 N)=o(V)$ in the sum, by the convex
boundary estimate in step 1. On $K_0$ the translated arguments are
at least $U/2$ and at most $N\log^{O(1)}N$. This handles the lower-value
faces without assuming positivity on arbitrary outer boxes.

Fix $n\in K_0\cap\mathbb Z^2$ and set
$y_i=\psi_i(n)+D\sum_j q_{ij}h_j$. If any $\psi_i(n)$ is not coprime
to $D$, the prime product vanishes, since $U/2>D$. Otherwise expand
$\prod_i\rho_D\Lambda'(y_i)$ in the centered factors
$f_i=\rho_D\Lambda'(y_i)-1$. I show that every nonempty product of
centered factors has average $o(1)$, uniformly even in this fixed $n$.

Relabel so the product includes $f_6$, put absent factors equal to 1,
and divide each present factor by a fixed constant so its absolute
value is bounded by $\nu(y_i)$ from step 1. Write $F_i$ for these
rescaled factors and $\nu_i$ for their bounds, using 1 for both on
absent indices. Choose $\gamma$ sufficiently small for all the products
below, for instance $4\cdot 200\gamma<1/2$.
Apply weighted Cauchy–Schwarz successively for $j=1,\ldots,5$.
At step $j$ the variables before $j$ already have two copies.
The product $B_j$ of copies of $F_j$ is independent of $h_j$.
If $V_j$ is the corresponding product of $\nu_j$ and $P$ denotes
everything else, then
$$
       |\mathbb E B_j P|^2
       \le (\mathbb E V_j)\,\mathbb E_{\ne j}V_j|\mathbb E_{h_j}P|^2.
$$
This retains one copy of $V_j$ and duplicates all the other factors
in $h_j$. Each first factor is $1+o(1)$ by step 1. After five steps
the original absolute average to power 32 is bounded by $1+o(1)$
times
$$
 \mathbb E_{h^0,h^1\in[H]^5}
     \prod_{\omega\in\{0,1\}^5} F_6(h^\omega)\ W(h^0,h^1),\qquad
 W=\mathbb E_{h_6}\prod_{j=1}^5\ \prod_{\alpha\in\{0,1\}^{[5]\setminus\{j\}}}
                        \nu_j(h^\alpha,h_6).
$$
Here $h^\alpha$ includes just the indicated coordinates. Put
$P_6=\prod_\omega\nu_6(h^\omega)$. For $k=0,1,2$,
$\mathbb E P_6 W^k=1+o(1)$. Indeed for $k=2$ take independent copies
of $h_6$. Rows from different forms have different supports, since
they omit their own variable only. Two copies of the same form differ
on a variable they genuinely use, including the two $h_6$ copies for
the lower faces. All off-diagonal coefficients are units for $p\nmid D$.
Thus these rows are pairwise independent modulo every such $p$, as
are the rows of each $V_j$. There are at most $32+2\cdot5\cdot16=192$
rows. Step 1 applies. It follows by weighted Cauchy–Schwarz that
$\mathbb E P_6|W-1|=o(1)$. Only the unweighted cube of $F_6$ remains.

Reflect the two copies of any coordinate with $q_{6j}<0$ by
$h\mapsto H+1-h$. Set $s_j=|q_{6j}|$, $P=\prod_{j\le5}s_j$,
$P_j=P/s_j$. Split each copy modulo $P_j$ as $h=P_j u+m$
with $1\le m\le P_j$ and $u$ starting at 0. Each range has length
$H/P_j+O(1)$. Split these ranges into consecutive full blocks of
common length
$L'=\lfloor(\min_j H/P_j)/\log^{35}N\rfloor$.
Omitted ends cost $O(\log^{-35}N\log^{32}N)=o(1)$ by the pointwise
bound. On each choice of blocks and residues the cube has vertex factors,
up to the fixed rescaling,
$$
     G_\omega\left(\sum_{j=1}^5 u_j^{\omega_j}\right),
     \qquad G_\omega(t)=\rho_{DP}\Lambda'(DPt+a_\omega)-1,
     \qquad u_j^b\in[L'].
$$
Here the new $u_j^b$ are block coordinates. The offsets include **all**
translations from reflection, residues and block origins. They are
coprime to $DP$ because $P$ has no new prime factors and the offsets
agree with $\psi_6(n)$ modulo $D$. Also $\rho_{DP}=\rho_D$.
For $1\le t\le5L'$ all arguments are at least $U/2-4DP$ and at most
$N\log^{O(1)}N$, using the attained sums $5,\ldots,5L'$.
Equation (2) applies with $M=5L'\ge N/\log^{O(1)}N$.

For clarity, the ordinary box Cauchy–Schwarz bound for these vertices
is the product of the box norms of
$G_\omega(\sum_j u_j)$ on $[L']^5$. Each is at most
$5^{10/32}\|G_\omega\|_{U^5(G_{5L'})}$. To see this, on the whole
cyclic group the box norm is that Gowers norm by the change of variables
in step 2. Multiplying by each coordinate indicator contracts the full
box norm. Indeed integrate first in the two copies of a different
coordinate, which makes an absolute square while the indicators stay
outside it. Renormalizing the ten variable averages gives the stated
factor. Thus each block average is uniformly $o(1)$, which survives
averaging with its actual weight. This completes the centered-product
estimate.

It remains to count the good $n$. Each residue class modulo $D$ occurs
$V_0/D^2+O(N/D+1)$ times in $K_0$, where $V_0=\operatorname{Vol}(K_0)$,
by the same cell estimate. This is a uniform relative $1+o(1)$ times
$V_0/D^2$, because $V_0\sim V$. Multiplying by $\rho_D^{-6}$ and summing
over good classes gives $V\prod_{p\mid D}\beta_p(1+o(1))$ by the Chinese
remainder theorem. The remaining product is $1+O(1/w)$ by the determinant
test. The earlier additive $o(V)$ is harmless by the absolute lower
bound on the product. This proves (1) under the two stated hypotheses,
without assuming either a uniform estimate for translated primes or
the result being checked.

## Transfer to Li and limits

I used the retained-parameter conditions in Li Definition 5.4 and (4.2),
(5.3)–(5.6) as hypotheses on **one** plane. Existence and abundance of
such planes, the subsequent incidence and multiplier counts, the
historical interpretation and all other claims are outside this verdict.
I checked the following interfaces.

* The slopes in (3.2)–(3.7) are pairwise nonproportional by the
  determinant factors in Lemma 3.2 and Appendix A.2. In particular
  $31\alpha-462\beta-1\ge31Z^2-924Z-1$ and
  $31\alpha\gamma-\alpha-462\beta\gamma-\beta
  \ge31Z^3-925Z^2-2Z$ by minimizing first in $\alpha$, then taking
  $\beta=2Z$ and $\gamma=Z$. These are positive for $Z\ge100$.
  The invertible lattice change multiplies determinants by its nonzero
  determinant. In Lemma 4.4 the projected lattice of index
  $\Delta=q^2\delta$, $\delta\mid508$, has reduced basis lengths
  $O(\Delta)$ and least singular value $\gg1$ by the integer minimum
  length and determinant. The centered translate is $O(\Delta)$.
  Thus the pulled back region has area
  $3\varepsilon T^2/(15\cdot31\Delta)$, lies in a fixed multiple of
  $[-T,T]^2$ for $T\gg\Delta$, and the integral affine coefficients,
  including constants, are $O(Z^2\Delta)$ by (4.16)–(4.18).
* For the local test (6.1) normalization agrees exactly. At $p\mid W$
  in Li's notation the witness (4.12)–(4.13) works because
  $3917\cdot239$ is coprime to $W$, and the numerator of $x_6$ is
  $508\cdot239\bmod W$ with $W=508P_0$. At $p\nmid Wq$ the determinant
  of the projected lattice map is a unit. Constants $-1$ protect
  $x_1,x_3,x_5$, and (A.4)–(A.7) exclude precisely the three zero-form
  cases by the sieve hypotheses. At $p\mid q$ the precondition kernel
  basis change $v_1+zv_2,qv_2$ has determinant $q$ and lands in the
  congruence kernel because $\widetilde\varphi(v_2)=-6930B^2$ is a unit.
  The lifted directions give diagonal entries $-31/B,-6930B^2$ in
  $(\lambda,w)$, both units. Passing to index $\delta\mid508$ preserves
  this image. The coefficients on p. 14 are nonzero by (5.3).
  Thus every coordinate away from $W$ has at most $p$ zeros among
  $p^2$ points and $p\ge13$. This supplies the uniform positive product
  in (6.9), even when exceptional primes vary with the plane.
* For fixed $\tau>0$, $q,Z\le\log^\tau T$, take $N=\lceil C_1T\rceil$.
  Then $T/\Delta\to\infty$, area $\gg T^2/q^2$, the coefficient sum
  is $O(\log^{4\tau}N)$ and Lemma 3.1 gives all values between constant
  multiples of $ZT$ and $Z^2T$ as lower and upper bounds respectively.
  The minimum exceeds $N^{9/10}$ eventually. Li's tuple
  $(2,6,2\tau+3,4\tau+2,L_0(\tau))$ in (7.7) works with a single
  threshold. The relative error $1/2$ yields (7.8). Dividing by
  $O_\tau(\log^6 T)$ and removing fifteen lines of at most $O(T)$
  integer points each preserves $\gg_\tau T^2/(q^2\log^6 T)$ since
  $q^2\log^6 T/T\to0$ uniformly. In (8.2), $\log T\sim\tfrac12\log Y$
  uniformly for $Z\le\log^\kappa Y$, so $\tau=\kappa+1$ covers all
  $q\le2\log^\kappa Y$ and those $Z$. No rate for the qualitative
  $o(1)$ and no exchange of an uncontrolled sum and limit is needed.
