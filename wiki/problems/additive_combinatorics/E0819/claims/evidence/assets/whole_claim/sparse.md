# Many sums and sparse differences for every label pair

The points used here will later be placed at random in an interval. We need a little more than a large sumset. For two different labels almost every input pair must be recoverable from its sum, while for **every** two labels the entire difference set must be sparse.

**Lemma.** Fix $`t\ge4`$. There are arbitrarily large moduli $`Q`$ and sets $`A_i\subset\mathbb Z/Q\mathbb Z`$, $`1\le i\le t`$, each of size $`n\sim\sqrt Q`$, with the following properties.

1. For $`i\ne j`$ all but $`o(Q)`$ pairs in $`A_i\times A_j`$ give sums admitting just one representation in that product.
2. Uniformly in $`i,j`$, including $`i=j`$,
   $`|A_i-A_j|=o(\varphi(Q))`$, where $`\varphi`$ is Euler's totient.

We give the details to keep the dependence on $`Q`$ explicit. This is a repeated version of the [digit construction](https://github.com/1337isnot1337/solved-conjectures/blob/a86ffb2afdd3490c3ea73829e9b96f75854173a8/research/erdos-819-quasi-sidon/few-differences.md) in the earlier work on difference multiplicities.

## Parameters and maps

Let $`u`$ tend to infinity with $`t`$ fixed. Give every unordered pair of different labels $`u`$ private blocks, each of $`k=2(t-2)`$ consecutive positions. We have $`D=ku\binom t2`$ positions in all. Put $`H=u^8`$. Choose distinct primes $`p_1,\ldots,p_D`$ in $`[H,2H)`$ lying in one interval of length $`u^5`$. By the prime number theorem there are $`\gg H/\log H`$ primes in the full interval. Partitioning it into $`u^3`$ intervals suffices by averaging.

Write
```math
 r_j=p_j-1,\quad R=\prod_j r_j,\quad Q=R\prod_j p_j .
```
The moduli $`R,p_1,\ldots,p_D`$ are pairwise coprime. Indeed $`r_j`$ is even and smaller than twice any of the chosen odd primes. We have $`R\sim\sqrt Q`$ since $`\sum 1/p_j=O_t(u^{-7})`$, and $`\log Q=O_t(u\log u)`$.

For digits $`0\le x_j\lt r_j`$ set
```math
 X(x)=\sum_{j=1}^D x_j\prod_{a\lt j} r_a.
```
A point of $`A_i`$ is the simultaneous residue $`X(x)\bmod R`$ and $`F_{i,j}(x)\bmod p_j`$ for each $`j`$. Thus $`n=R`$. Within one block write $`j^-`$ for the cyclic predecessor. Only this subscript wraps. Carries in the mixed radix run in the ordinary order across all blocks.

Take distinct positive constants $`a_i`$ with $`a_i-a_l\mid a_l`$ whenever $`i\ne l`$. Starting from $`\{1\}`$, one can adjoin zero and then translate by a positive common multiple of all nonzero differences, repeating until there are enough entries. We can also use coefficient zero together with these values.

In a block for $`i\lt l`$ use a primitive root $`g_j`$ at each prime. The special labels have
```math
 F_{i,j}(x)=g_j^{x_j},\qquad
 F_{l,j}(x)=-g_j^{r_j-1-x_j}.
```
Assign disjoint pairs of consecutive positions to the $`t-2`$ remaining labels, in order from the beginning of the block. An ordinary label $`v`$ uses $`F_{v,j}(x)=b_{v,j}x_{j^-}`$ with $`b_{v,j}=0`$ at its two assigned positions and $`a_v`$ elsewhere. Two ordinary labels have different coefficients at every position.

## Sum decoder

Fix different labels. We observe all prime-coordinate sums and the mixed-radix digits $`z_j`$ of the sum modulo $`R`$. Write
```math
 x_j+y_j+e_j=z_j+r_j e_{j+1},\qquad e_1=0,\qquad e_j\in\{0,1\}.
```
Process each block with its incoming carry known.

**Both special.** Use $`x`$ for the positive graph. At position $`j`$ the carry gives $`s=x_j+y_j\bmod r_j`$. The prime sum is $`g_j^{x_j}(1-g_j^{r_j-1-s})`$. Unless $`s=r_j-1`$ it determines $`x_j`$, hence $`y_j`$ and the next carry. The excluded fraction is $`1/r_j`$.

**One special.** Call the special input $`x`$. The ordinary label's two zero positions $`a,a+1`$ reveal $`x_a,x_{a+1}`$ directly. Exclude $`y_a=r_a-1`$. Then $`y_a+e_a\le r_a-1`$, so even before knowing $`e_a`$ we have $`e_{a+1}=\mathbf1_{z_a\lt x_a}`$. Recover $`y_{a+1}`$ and the outgoing carry of that position. At each later position the preceding ordinary digit is known, so the prime sum determines the special digit and the mixed-radix sum gives the other digit and new carry. If $`a`$ is not first, continue at the first position using the original incoming carry and the now known last ordinary digit. Decode through the position preceding $`a`$. In either case $`e_a`$ is now known and gives $`y_a`$. This works also when $`a+1`$ is last.

**Both ordinary.** Read the prime sum at the cyclic successor of position $`j`$. With $`r=r_j`$ and $`p`$ the prime at that successor, the observations are
```math
 x_j+y_j\bmod r,\qquad A x_j+B y_j\bmod p,\qquad
 A\ne B,\quad B/(A-B)\in\mathbb Z .
```
Let $`K`$ exceed all absolute quotients from the fixed coefficients. Omit digits within $`L=(K+2)(1+|p-r|)`$ of either endpoint $`0,r`$. The omitted fraction is $`O_t(u^{-3})`$. For two retained solutions let the changes be $`v,w`$. Then
```math
 v+w=h r,\quad h\in\{-1,0,1\},\qquad
 v\equiv-\frac B{A-B}h(r-p)\pmod p
```
for large $`u`$. The displayed representative has magnitude less than $`L`$. Every other one has magnitude at least $`p-K|r-p|\gt r-2L`$ and is impossible. Thus $`|v|\lt L`$. If $`h\ne0`$, then $`|w|\gt r-L`$, also impossible. Hence $`h=0`$ and $`v=w=0`$. This recovers the carry as well.

Summing the excluded fractions over $`O_t(u)`$ positions gives $`o(1)`$. The retained pairs map injectively to sums. To ensure uniqueness even against excluded pairs, discard each retained pair hit by an excluded one. This costs at most the number already excluded.

## Differences

For distinct labels $`i\lt l`$, at each of their $`ku`$ private positions the unordered pair $`\{x_j,r_j-1-y_j\}`$ determines both the integer difference $`x_j-y_j`$ and the prime-coordinate difference $`g_j^{x_j}+g_j^{r_j-1-y_j}`$. No other block uses these digits. Keep the ordered digit pairs elsewhere. This gives
```math
 |A_i-A_l|\le R^2 \prod_{j\ \mathrm{private}}\frac{r_j+1}{2r_j}
 \le Q(3/4)^{ku}.
```
A single label is ordinary in some block, so one of its prime coordinates is identically zero and $`|A_i-A_i|\le Q/H`$. Finally, if $`Q`$ has $`m`$ distinct prime factors then the $`j`$-th smallest is at least $`j+1`$. Thus
```math
 Q/\varphi(Q)\le\prod_{j=1}^m(1+1/j)=m+1\le1+\log_2 Q.
```
This proves both difference estimates on the required scale.
