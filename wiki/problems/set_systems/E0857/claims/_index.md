---
name: problems/set_systems/E0857/claims
desc: The 3 claim pages of Problem 857, one per claimant's result; the problem's standing derives from them.
tags: []
sources: []
created: 2026-10-07T19:24:40Z
updated: 2026-12-05T23:10:03Z
---

# problems/set_systems/E0857/claims

[[problems/set_systems/E0857/_index|..]]

[[problems/set_systems/E0857/claims/2016_06_30_naslund_sawin|2016_06_30_naslund_sawin]]: Naslund and Sawin (2017) use the polynomial method to show that a family of
subsets of $[n]$ with no three sets of pairwise equal intersections has at
most $3(n+1)\sum_{i\le n/3}\binom{n}{i}$ members. Hence
$m(n,3)\le(3/2^{2/3})^{(1+o(1))n}$.

[[problems/set_systems/E0857/claims/2026_06_29_ahmadi_norouzi|2026_06_29_ahmadi_norouzi]]: Ahmadi and Norouzi's preprint of 29 June 2026 claims that a family of
subsets of $[n]$ with no three sets of pairwise equal intersections has
$O(n^{1/6}(3/2^{2/3})^n)$ members, where Naslund and Sawin's bound is of
order $n^{1/2}(3/2^{2/3})^n$. Hence $m(n,3)=O(n^{1/6}(3/2^{2/3})^n)$; the
claim is pending.

[[problems/set_systems/E0857/claims/2026_10_19_bucic_he_lee|2026_10_19_bucic_he_lee]]: Bucić, He and Lee's preprint of 19 October 2026 claims that a family of
subsets of $[n]$ with no $k$ sets of pairwise equal intersections has at
most $3(2-1/(16k^3))^n$ members, for every $k\ge3$. Hence
$m(n,k)\le c_k^n$ with $c_k<2$ for all large $n$. Its Lean formalization is
registered with Palomar; the claim is pending.

***
