---
name: discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence
desc: |
  Numerical certificate and written review of the quarter question in Problem
  1070.
created: 2026-12-22T03:58:19Z
updated: 2026-12-22T04:15:29Z
---

# discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence

[[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/_index|..]]

[[discrete_geometry/ducz_2026_unit_distance_graph_plane_independence_ratio/evidence/verify/_index|verify/]]: Independent mathematical review and grade for Lemma 1, Theorem 1 and their
application.

***

The 29-point configuration has geometric fractional chromatic number
greater than $4.0007$. Two exact computations check the certificate.
The [written review](verify/quarter/report.md) also gives the finite
constructions needed to pass from this bound to an independence ratio
below $1/4$.

## Numerical sources

The [certificate](assets/quarter/data/CertificateData.lean.txt) and
[vertices](assets/quarter/data/G29Vertices.lean.txt) are the unmodified
files under
[UnitDistanceGraphs in Dániel Varga's distribution](https://github.com/danielvarga/udg-independence-ratio/tree/9a8ae2a9d5faad3e7474353a88585554f7ca1f9d/formalization/UnitDistanceGraphs),
with the suffix `.txt` added. Beatrix Benkő wrote the formalization
forked by Varga. The certificate is due to Ákos Dúcz and Dániel Varga.
Máté Matolcsi, Imre Z. Ruzsa, Dániel Varga and Pál Zsámboki supplied
the original 27 points. The
[upstream attribution](https://github.com/danielvarga/udg-independence-ratio/blob/9a8ae2a9d5faad3e7474353a88585554f7ca1f9d/formalization/README.md#attribution)
and the
[Apache License 2.0](https://github.com/danielvarga/udg-independence-ratio/blob/9a8ae2a9d5faad3e7474353a88585554f7ca1f9d/formalization/LICENSE)
were read on 22 December 2026. The [license](assets/quarter/data/LICENSE)
accompanies both files. The paper has separate terms.

## Offline calculations

Use a checkout with Git LFS data present. Run these commands from this
evidence directory with Python 3.11 or later. Both programs use only
the standard library and read the two files as text. Neither executes
third-party code or invokes Lean.

~~~sh
nice -n 19 python3 -I -B assets/quarter/quarter.py
nice -n 19 python3 -I -B verify/quarter/util/independent.py
~~~

The [supplied calculation](assets/quarter/quarter.py) evaluates squared
distances over a real radical basis and accumulates each coefficient
over the independent sets containing its support. The
[independent calculation](verify/quarter/util/independent.py) uses the
[ordered matrix](assets/quarter/subject.md), a complex field basis,
a split enumeration and subset sums. It also checks completeness of
the comparison rows. Both check all 498,168 inequalities with exact
integers after clearing the common denominator. Allow tens of seconds
for the first and a few seconds for the second. The report lists the
controls and the expected failures. Neither calculation determines
the optimum or produces the final graph.
