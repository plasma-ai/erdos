# Placing the marks and keeping nearly every pair

Fix a probability vector $`w=(w_0,\ldots,w_{L-1})`$, extended by zero off its support. Write
```math
 \lambda=\max_{k\in\mathbb Z}\sum_i w_i w_{k-i}.
```
We will realize the coefficient $`\sqrt{2/(L\lambda)}`$ for quasi-Sidon sets in intervals.

The [lifting lemma](lifting.md) requires a dense graph on marks in $`[0,M)`$, bounded multiplicity for each exact edge sum, and control of incidence in buckets of $`B`$ consecutive sums. We construct such a graph with $`M=LQ`$ using the [sparse difference lemma](sparse.md).

## Random placement

Take $`t\ge4`$ labels and fixed bucket width $`B\ge2`$. Let $`Q`$ go to infinity through the moduli of the sparse difference lemma. For label $`i`$ take all vertices $`v=(i,x)`$, $`x\in A_i`$. Each label contributes $`n\sim\sqrt Q`$ vertices. Choose independently

* one common uniform unit $`U`$ modulo $`Q`$,
* a uniform translation $`b_i`$ modulo $`Q`$ for each label,
* an interval index $`d_i`$ with law $`w`$ for each label.

Write $`[z]_Q`$ for the representative in $`[0,Q)`$. Give vertex $`v=(i,x)`$ the mark
```math
 h_v=d_iQ+[Ux+b_i]_Q.
```
Join vertices of different labels $`i,j`$ when their original sum has a unique representation in $`A_i\times A_j`$ modulo $`Q`$. This keeps $`\binom t2(n^2-o(Q))`$ edges, since multiplication by a unit and translation preserve uniqueness for each label pair.

## Bounding the multiplicities

For an integer $`s`$ let $`Z_s`$ be the number of these edges with mark sum $`s`$. Each unordered pair of labels contributes at most one, by modular uniqueness. Conditional on $`U`$, the contributions from disjoint pairs of labels are independent. There are $`O(t^3)`$ ordered pairs of label pairs sharing a label, counting each pair with itself. Consequently
```math
 \mathop{\mathrm{Var}}(Z_s\mid U)=O(t^3)
```
with an absolute constant.

Write $`s=kQ+r`$ with $`0\le r\lt Q`$. For a fixed input pair of different labels, conditional on $`U`$, its two translated residues are independent and uniform. Their representatives sum to $`r`$ in $`r+1`$ cases and to $`Q+r`$ in $`Q-1-r`$ cases. Hence
```math
 \Pr(h_v+h_z=s\mid U)
 =\frac{(r+1)(w*w)_k+(Q-1-r)(w*w)_{k-1}}{Q^2}
 \le \frac{\lambda}{Q}.
```
We have $`n^2\le Q`$ in the sparse construction. Thus $`\mathbb E(Z_s\mid U)\le g`$ for $`g=\lceil\binom t2\lambda\rceil`$. The expected cost of deleting any excess over $`g`$, summed over the fewer than $`2LQ`$ possible exact sums, is $`O(LQt^{3/2})`$ by Cauchy–Schwarz. The complementary weights $`r+1`$ and $`Q-1-r`$ are why there is no extra factor of two.

## Preventing extra common buckets

Write $`D_{ij}=A_i-A_j`$. Each has size $`o(\varphi(Q))`$, even when $`i=j`$. For a fixed edge from $`v=(i,x)`$ to $`z=(j,y)`$, consider any two edges $`v z'`$ and $`z v'`$ whose sums differ by less than $`B`$. Let $`v'=(i',x')`$ and $`z'=(j',y')`$. Then for some integer $`|\delta|\lt B`$ we have
```math
 U(x-y)+b_i-b_j-\delta
 \in U D_{i'j'}+b_{i'}-b_{j'}\pmod Q .
```

* If $`(i',j')\ne(i,j)`$, at least one coefficient of the translations after rearrangement is $`\pm1`$ or $`\pm2`$. Indeed $`i\ne j`$, and equality of the two formal differences of label vectors forces the same ordered pair. Conditioning on $`U`$ and the other translations, the probability of membership is at most $`2|D_{i'j'}|/Q=o(1)`$.
* If $`(i',j')=(i,j)`$ and $`\delta\ne0`$, the condition reads $`x-y-U^{-1}\delta\in D_{ij}`$. Each value of $`U^{-1}\delta`$ has at most $`\gcd(\delta,Q)\le|\delta|`$ unit preimages, by the linear congruence in $`U^{-1}`$. Thus this probability is at most $`B|D_{ij}|/\varphi(Q)=o(1)`$.
* For the same ordered labels and $`\delta=0`$ we have $`x+y'=x'+y\bmod Q`$. The edges were chosen for uniqueness within that label pair. This forces $`x=x'`$ and $`y=y'`$, so both edges are the given edge itself.

These bounds already allow all choices of the two other vertices via the difference sets. Summing over the finitely many label pairs and shifts, the expected number of edges having such witnesses other than the edge itself is $`o_{t,B}(Q)`$. Delete all these edges. The estimate applies before any deletions and only improves after them.

In particular no two surviving edges through one vertex have sums within less than $`B`$ of one another. Otherwise for either edge one can take that edge itself at one end and the other edge at the shared end. Therefore every bucket is a matching. The same deletion guarantees that the only common incident bucket of the ends of any surviving edge is its own.

## Combining the estimates

Choose the bucket origin uniformly modulo $`B`$ and delete edges with sum the last integer in a bucket. This costs at most $`\binom t2 n^2/B`$ in expectation. Also perform the multiplicity deletion. For some choice of all random data the graph satisfies all three lifting hypotheses and
```math
 |E|\ge (1-1/B)\binom t2 n^2-O(LQt^{3/2})-o_{t,B}(Q).
```
In this estimate one can first fix $`L,w`$, then make $`t,B`$ large, then take $`Q`$ sufficiently large. In particular $`2|E|/(tn)^2`$ can be made arbitrarily close to one.

## Lifting and counting

With these parameters fixed, use the lifting lemma and translate by one to obtain a set $`A\subseteq[1,LQP]`$. Write $`m=tnF`$ for the number of formal points. The distinct edge sums give
```math
 |E|F^2\le |A+A|\le \binom{|A|+1}{2}\le\binom{m+1}2 .
```
Consequently both $`|A|/m`$ and $`2|A+A|/m^2`$ tend to one as the errors tend to zero. No assumption that different formal points have different images is needed. Furthermore
```math
 \frac{m}{\sqrt{LQP}}
 =\frac{n}{\sqrt Q}\,\frac{t}{\sqrt{Lg}}\,\frac{F}{\sqrt{P/g}}
 \longrightarrow \sqrt{\frac{2}{L\lambda}} .
```
Here $`g=\lceil\binom t2\lambda\rceil`$ and $`\lambda\gt0`$ is fixed.

For clarity about the limits, given an error tolerance choose $`t,B`$, then $`Q`$ and the finite graph, then let $`P`$ grow. For every sufficiently large integer $`N`$, take the largest available $`P`$ with $`LQP\le N`$. Since the successive ratios tend to one, $`LQP/N\to1`$ for the fixed graph. Choosing successively smaller tolerances beyond increasing thresholds gives the claimed family at all interval lengths.
