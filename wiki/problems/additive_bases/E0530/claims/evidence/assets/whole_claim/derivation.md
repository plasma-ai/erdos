# A fixed loss in the guaranteed Sidon subset size

The construction and argument are due to gus, [Conjectures.io result
b03bcd66-f923-4d67-a866-76f87400bb8c](https://conjectures.io/results/b03bcd66-f923-4d67-a866-76f87400bb8c/solution),
from the unversioned Lean source (final theorem `target`). The earliest
recorded event is 27 November 2026. The first public date is unknown.
This is a mathematical reconstruction by Codex (GPT-6). It uses a
sequence argument for the overlap estimate and proves the probability
bounds directly. No formal or computational result is assumed.

We construct arbitrarily large finite sets $A$ of integers, hence of
reals, for which every Sidon subset has size less than
$(1-\delta)\sqrt{|A|}$ for one fixed $\delta>0$.
All intervals below contain integers and are half open. Write
$L=n^2$ and $I=[0,L)$. A set $S$ is Sidon exactly when its nonzero
ordered differences are distinct. Indeed $a-b=c-d$ means $a+d=c+b$,
with one trivial matching giving zero differences and the other giving
identical ordered pairs. This also detects sums with repeated terms.
Write $D(S)$ for those nonzero differences and put

$$
b(S,U)=\#\{(u,s)\in U\times S:u-s\in D(S)\}.
$$

## Windows

For integer $H\ge1$ write $X_z=|X\cap[z,z+H)|$ for $X\subset I$,
summing over $-H\le z<L$. Then
$\sum_z X_z=H|X|$ and

$$
\sum_z X_zY_z=\sum_{x\in X,y\in Y}w(x-y),\qquad
w(d)=\max(H-|d|,0).
$$

These count starts containing one point or both points. The weights
sum over all integers to $H^2$, by counting differences in $[0,H)$.
Consequently for Sidon $S$,

$$
\frac{H^2|S|^2}{L+H}\le\sum_z S_z^2\le H^2+H|S|.
\tag{1}
$$

The lower bound is Cauchy–Schwarz. The upper bound allows every
nonzero difference once and adds the diagonal separately.

Suppose along a sequence $n\to\infty$ that $|S|/n\to1$.
Uniformly over intervals $J\subset I$,

$$
|S\cap J|=|J|/n+o(n).
\tag{2}
$$

Indeed take $H=\lfloor n^{3/2}\rfloor$. By (1),
$\sum_z(S_z-H/n)^2\le H^2+H|S|-2H^2|S|/n+(L+H)H^2/n^2=o(H^2)$.
Thus on any set of starts the total absolute error is $o(nH)$
by Cauchy–Schwarz. For $J=[a,b)$ use starts in $[a-H,b)$ for
an upper bound on $H|S\cap J|$ and those in $[a,b-H)$ for a
lower bound (empty if necessary). Both counts of starts differ from
$|J|$ by at most $H$, and $H/n=o(n)$. This proves (2).

## An overlap estimate

There are $e>0$ and $n_0$ such that for $n\ge n_0$, Sidon $S\subset I$
and arbitrary $U\subset I$ with both sizes at most $n$,

$$
|S|\ge(1-e)n,\quad b(S,U)\le eL
\quad\Longrightarrow\quad |U|<\eta n,\qquad \eta=1/20.
\tag{3}
$$

Otherwise take counterexamples with $e=1/j$ and $n\ge j$ as
$j\to\infty$. Thus (2) holds and $b(S,U)=o(L)$. Let
$r(d)=\#\{(u,s)\in U\times S:u-s=d\}$. Then
$\sum_d r(d)^2\le2L$. Indeed for $u=u'$ a collision forces $s=s'$,
giving at most $L$ choices, and for each $u\ne u'$ there is at most
one ordered pair with $s-s'=u-u'$.

Fix $0<t\le1/8$, set $H=\lfloor tL\rfloor$, and take
$F=\{d:H\le|d|<2H\}$, of size $2H$ for large $n$.
For every $x\in I$ at least one of $[x+H,x+2H)$ and
$[x-2H+1,x-H+1)$ lies inside $I$. Thus (2) gives
$\sum_{d\in F}r(d)\ge\eta H/2$ eventually.
For $x\in S\cap[2H,L-2H)$ both intervals are available. Counting
ordered pairs from $S$ and using uniqueness gives

$$
|D(S)\cap F|\ge ((L-4H)/n+o(n))(2H/n+o(n))
=2H-8H^2/L+o(L).
$$

Here each error can be taken as a uniform lower error in (2).
Hence for large $n$ at most $12H^2/L$ slots in $F$ are missing
from $D(S)$, while those slots carry at least
$\eta H/2-b(S,U)\ge\eta H/4$ pairs. Cauchy–Schwarz gives

$$
\sum_{d\in F\setminus D(S)}r(d)^2\ge\eta^2 L/192.
$$

Take a fixed integer $J>384/\eta^2$ and use $t=2^{-3-i}$ for
$0\le i<J$. The bands are disjoint since twice the smaller floor
is at most the next larger floor. All estimates hold simultaneously
eventually because the list is finite. Summing contradicts $2L$,
proving (3).

## Small subsets that determine overlap

Now take $n=m^8$ for large integers $m$. For every Sidon $S\subset I$
of size at most $n$ we can choose $W\subset S$ of size at most $2m^7$
with the following property. If $x\in I\setminus S$ has at least
$m^7$ indices $a\in S$ with $x-a\in D(S)$, then
$x-a=b-c$ for some $a,b,c\in W$ with $b\ne c$.

Indeed fix such an $x$ and for each index take the unique pair
$(b,c)$ witnessing it. Any point of $S$ occurs in at most four
indexed triples. It occurs as $a$ at most once. Fixing $b$ fixes
the nonzero difference $a-c=x-b$, and fixing $c$ fixes the sum
$a+b=x+c$, allowing at most two orders. Thus one can greedily
select at least $m^7/12$ disjoint supports, since picking one
removes at most twelve indices including itself. This allows $a=b$.

Sample $W$ by including each point independently with probability
$1/m$. Each selected support is contained with probability at least
$m^{-3}$ independently of the other disjoint supports. The chance of
missing all for any given $x$ is at most $\exp(-m^4/12)$, so the
union bound over $L=m^{16}$ points tends to zero. The expected size
is at most $m^7$, so the probability of exceeding $2m^7$ is at most
one half. This proves existence. Call such a $W$ a label of $S$.

If $T\subset I$ is Sidon and contains this label, then

$$
b(S,T\setminus S)\le m^7|T\setminus S|.
\tag{4}
$$

Otherwise some $x\in T\setminus S$ would have a witness in $W$,
violating uniqueness in $T$ since $x\ne b$. When $W$ labels both
sets, (4) holds also with them exchanged.

## Deletion

Fix $0<\varepsilon\le\min(e,1/200)$ and let
$k=\lceil(1-\varepsilon)n\rceil\le n$. For every label occurring
among Sidon $k$-sets in $I$, choose one such set $S$ bearing it.
There are at most $(L+1)^{2m^7}$ representatives by encoding a label
as an increasing list padded with a spare symbol. For all these
representatives and all intervals $J\subset I$ simultaneously we can
delete sites of $I$ to leave $A$ with

$$
|A|\ge(1-7\varepsilon/4)L,\qquad
|(S\cap J)\setminus A|\ge p|S\cap J|-\rho n,\quad
p=3\varepsilon/2,\quad \rho=\varepsilon^2/20000.
\tag{5}
$$

Delete independently with probability $p$. By Markov's inequality
the chance of deleting more than $7\varepsilon L/4$ is at most $6/7$.
For $h=|S\cap J|\le n$ and $Y$ deletions there, for $\lambda>0$,

$$
\mathbb E e^{\lambda(ph-Y)}
=e^{\lambda ph}(1-p+pe^{-\lambda})^h
\le e^{ph\lambda^2/2},
$$

using $1+u\le e^u$ and $e^{-\lambda}\le1-\lambda+\lambda^2/2$
(by integrating $e^{-x}\ge1-x$). Markov with $\lambda=\rho$
bounds the chance of a deficit exceeding $\rho n$ by
$e^{-\rho^2 n/2}$. The number of tests is at most
$(L+1)^{2m^7+2}=\exp(o(n))$ by counting endpoints. The total
failure probability is therefore less than one for large $m$.

## No large Sidon subset survives

Otherwise take a Sidon $k$-set $T\subset A$, trimming if needed.
Choose a label of $T$ and let $S$ be its representative.
By (4) in both directions the two exceptional pair counts are
at most $nm^7=L/m$. Applying (3) with $U=T\setminus S$
gives $|U|<n/20$ for large $m$. Put $B=S\cap T$ and $R=S\setminus T$.
Then $|B|\ge0.94n$.

Take $H=\lceil\varepsilon L/100\rceil$. The ordered cross pairs
between $R$ and $B$ have distinct nonzero differences by Sidonicity
of $S$. At most $2b(T,R)$ of them have differences in $D(T)$,
by symmetry. Thus counting the remaining cross pairs together with
the off-diagonal pairs of $T$ uses each weight at most once, giving

$$
\sum_z(T_z^2+2R_z B_z)
\le H^2+H(|T|+2L/m)=(1+o(1))H^2.
\tag{6}
$$

On the other hand all deleted points of $S$ lie in $R$.
Apply (5) to each window clipped to $I$, so that
$R_z\ge pS_z-\rho n\ge pB_z-\rho n$. Using Cauchy–Schwarz for
$T_z$ and $B_z$ and the first moments gives the following lower
bound for the left side of (6) divided by $H^2$,

$$
\frac{|T|^2+2p|B|^2}{L+H}-\frac{2\rho n|B|}{H}
\ge \frac{(1-\varepsilon)^2+3\varepsilon(0.94)^2}
{1+\varepsilon/50}-\varepsilon/100.
$$

Here $\varepsilon L/100\le H\le\varepsilon L/50$ eventually.
The numerator is at least $1+0.65\varepsilon$ and
$(1+0.02\varepsilon)(1+0.61\varepsilon)<1+0.65\varepsilon$
for our range. This exceeds the upper bound in (6) for large $m$,
since $\varepsilon$ is fixed.

Finally $N=|A|\to\infty$ by (5). Every Sidon subset has size at
most $k-1<(1-\varepsilon)n\le(1-\delta)\sqrt N$ with

$$
\delta=1-\frac{1-\varepsilon}{\sqrt{1-7\varepsilon/4}}>0,
$$

since $\varepsilon^2<\varepsilon/4$. Embedding integers into the
reals preserves and reflects equal sums. These sizes $N$ give
$\liminf\ell(N)/\sqrt N\le1-\delta<1$.
