# Lifting a graph of sums

In a finite set of marks we specify some pairs whose sums we want to keep. Many pairs can have the same sum. We replace each mark by many points in a longer interval, using one residue to distinguish competing representations, another to recover a carry, and linear algebra for the remaining inputs.

## Finite hypotheses

Let $`V`$ be a finite set of vertices with integer marks $`h_v\in[0,M)`$. Let $`E`$ be the edge set of a simple graph on $`V`$. Write $`s_{vw}=h_v+h_w`$. Fix positive integers $`B,g`$ and an integer $`a`$. Partition the integers into buckets $`I_j=[a+jB,a+(j+1)B)`$. A bucket is incident to a vertex if it contains the sum of some edge through that vertex. Assume the following.

1. Each exact sum occurs on at most $`g`$ edges.
2. No edge sum is the last integer of its bucket. In each bucket the edges form a matching.
3. For each $`vw\in E`$, the only bucket incident to both $`v`$ and $`w`$ is the one containing $`s_{vw}`$.

**Lifting lemma.** For arbitrarily large integers $`P`$, with ratio of successive available values tending to one, each vertex can be replaced by
```math
 F=(1+o(1))\sqrt{P/g}
```
formal points in $`[P h_v,P(h_v+1))\cap\mathbb Z`$. All $`|E|F^2`$ sums obtained by picking one point at each end of an edge are distinct, including across different edges. The finite data stay fixed in the limit. We impose no condition on sums from nonedges.

## Simultaneous linear maps

Orient each edge arbitrarily from left to right. For each **exact** sum, inject its edges into the slots $`0,\ldots,g-1`$. A slot may be reused at a different sum in the same bucket.

List all nonempty buckets and pad the list with empty ones until its size $`b`$ is at least $`2|V|+2`$. Use $`d=2b+1`$ rows, a slot row and a position row for each bucket, and one global row. At vertex $`v`$ take variables
```math
 X_v=(T_v,Z_{v,1},\ldots,Z_{v,b-1})^{\mathsf T}.
```
Define a $`d\times b`$ integer matrix $`U_v`$ as follows.

* For an incident bucket its slot row is zero. Its position row reads $`T_v`$ at a left endpoint and zero at a right endpoint. The matching condition makes this unambiguous.
* For a nonincident bucket both rows can be arbitrary integer linear forms.
* Choose the global row to make the **sum of all rows** the form $`T_v`$.

For each edge $`vw`$, delete its bucket's slot row from $`[U_v\ U_w]`$. We can make all resulting square matrices $`W_{vw}`$ nonsingular simultaneously.

Indeed, for one edge, take $`v`$ on the left. Adding all other retained rows to the global row gives $`T_v+T_w`$. The position row gives $`T_v`$. It remains to fill the $`2b-2`$ rows of the other buckets on the $`Z`$ columns. No such bucket is incident to both vertices. Assign each row forced to use just one side on these columns to a distinct column of that side. At most $`2(|V|-1)\le b-1`$ rows are forced to either side. Assign the other rows bijectively to the remaining columns. The corresponding permutation matrix is an allowed specialization. Each determinant is therefore a nonzero polynomial in the free coefficients. Their product is nonzero and has a nonzero evaluation on integers, by the one-variable root bound and induction. Fix these matrices.

## Moduli and exact decoding of linear inputs

Index the rows by $`j=0,\ldots,d-1`$. Choose $`D`$ a positive multiple of $`d!`$ and all the nonzero absolute determinants just obtained. For integers $`p\equiv1\pmod D`$ tending to infinity put
```math
 m_j=p+jD,\qquad P=\prod_{j=0}^{d-1}m_j.
```
The moduli are pairwise coprime, since a prime dividing a difference and either modulus would have to divide both $`D`$ and $`p`$. Also $`P\sim p^d`$, so consecutive choices have ratio tending to one.

For $`W=W_{vw}`$ let $`\Lambda`$ be diagonal with the moduli for the retained rows in their given order. Then
```math
 W^{-1}\Lambda W=pI+J,\qquad
 J=W^{-1}\mathop{\mathrm{diag}}(jD)W
```
where $`J`$ is an integer matrix independent of $`p`$. The kernel in $`\mathbb Z^{2b}`$ of $`u\mapsto Wu\bmod\Lambda`$ is exactly $`(pI+J)\mathbb Z^{2b}`$. The displayed matrix has columns in the kernel and absolute determinant $`\det\Lambda`$. The map is onto because $`W`$ is invertible modulo each retained modulus and one can combine solutions by the Chinese remainder theorem. This proves the kernel assertion.

Let $`H`$ be the maximum absolute row sum of all the $`J`$ matrices, taking zero if there are no edges. Every nonzero kernel vector has sup norm at least $`p-H`$, since
$`\|(pI+J)z\|_\infty\ge(p-H)\|z\|_\infty`$.
Thus inputs in any box of side less than $`p-H`$ are recovered uniquely.

## Assigning points

In addition to $`X_v`$ give each vertex a scalar input $`r_v\in\{0,\ldots,q-1\}`$, where $`q=\lfloor\sqrt{p/g}\rfloor`$. Form an offset vector $`O_v(r_v)`$. In the slot row of an incident edge with slot $`l`$, use the entry
```math
 r_v\quad\text{at a left endpoint},\qquad
 lq^2+q r_v\quad\text{at a right endpoint}.
```
The global entry is **minus the sum of all its slot entries**. The other entries are zero. Set
```math
 Y_v=U_vX_v+O_v(r_v),\qquad
 L_v=P h_v+\sum_{j=0}^{d-1}(P/m_j)Y_{v,j}.
```
Take the indicated integer sum, without first reducing the $`Y_{v,j}`$ to residues.

Uniformly for the components of $`X_v`$ in $`[0,p)`$ we have $`|Y_{v,j}|=O(p)`$, with constant depending only on the fixed data. Since $`1/m_j=1/p+O(1/p^2)`$ and the rows of $`Y_v`$ sum to $`T_v`$, there is a fixed $`K`$ with
```math
 \left|L_v/P-h_v-T_v/p\right|\le K/p .
```
Take a fixed integer $`C\gt 2K+H+2`$ and use all inputs with every component of $`X_v`$ in $`[C,p-C)`$. The points lie in the prescribed intervals and their number per vertex is $`F=q(p-2C)^b\sim\sqrt{P/g}`$.

## Recovering an edge and its inputs

Suppose $`S=L_v+L_w`$ comes from an edge. We do not yet know its endpoints. The integer $`\lfloor S/P\rfloor`$ is either $`s_{vw}`$ or $`s_{vw}+1`$. By the boundary condition both are in the same bucket, so the bucket is known. Reducing $`S`$ modulo $`m_j`$ and dividing by the unit $`P/m_j`$ gives $`Y_{v,j}+Y_{w,j}\bmod m_j`$ in every row.

Use $`v`$ for the left and $`w`$ for the right endpoint. In the bucket's slot row we see
```math
 lq^2+r_v+q r_w\in[0,gq^2)\subseteq[0,m_j).
```
This recovers $`l,r_v,r_w`$ in order. The position row gives $`T_v`$ exactly. Now
```math
 s_{vw}=\left\lfloor S/P-T_v/p\right\rfloor
```
because $`T_w/p`$ is away from both endpoints by at least $`C/p`$ and the combined error is at most $`2K/p`$. The exact sum and slot determine the edge. Both offset vectors, including the global entries, are now known. Subtract them and use linear decoding on the retained rows to recover both $`X`$ vectors. This proves the lemma.
