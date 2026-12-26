# A positive charge for every row, 25 December 2026

Theorem. This strengthens [PORTTAIL](../../bridge25_factor/PORTTAIL.md) using a second priority among the openings and both signed assignments. The inputs are the abstract metric inequality in [HALF](HALF.md), the signed integer lemma and first assignment in [SIGNED](../../bridge25_reviews/SIGNED_2026-12-25.md), and only the second assignment at the beginning of [HIGHDEBIT](../../bridge25_unbounded/HIGHDEBIT.md). There is no search.

## Statement

In Lemma 7.3 put E=b−15(D−2) and let X be the total degree excess of the highs over three. Use the vertex and edge metric below. Delete X edges to make H subcubic, for example any deg(v)−3 edges at each high v. This costs at most X in rank. Delete any further R edges after which all cycles are in the open windows (k,4k/3) for k=32,64,128,... in that metric. Then

    1472 R + 748 X ≥ 116 + 70 E + Σ_v d(v),                      (1)

where every charge d(v) is at least six, as in the table below. One may take R to be the minimum size of a set of edges hitting the cycles outside these windows in the subcubic graph. One may also take the rank of their binary span by deleting pivot coordinates.

In particular, **without highs or weight-one rows**, for every D, every set of edges meeting all cycles with b(C)<64 has size at least

    (6n + 70 E + 116)/1472.

Each such cycle has at most 21 vertices. A maximal collection of vertex-disjoint such cycles therefore has size at least (6n+70E+116)/(1472·21), since in a subcubic graph two intersecting cycles share an edge. These conclusions allow every mixture of 3,7,8,15 and every active turn. For mixtures with units the exceptional cycles can be much longer.

## Metric

Count original cubic nonports of row r by C_r and ports by P_r. In C_1 also count all highs, even if later deletions reduce their degrees. Superscripts + and − on heavy port counts denote larger and smaller active lower ends. Use the incidence lengths and mass allowances of PORTTAIL, so each nonunit turn costs half its actual lower end. At each unit, including each high, choose any mass w in (2/5,5/12), independently, split into halves at its incidences. For the total allowance M count each such mass as 1/2. The edge length is the sum of the two incidence lengths. For a cycle of upper end b(C)≥64 let 2k<a(C)≤b(C)<4k by H1, with k dyadic and k≥32.

If the cycle has at most five units it lies in (k,4k/3). Indeed its length m is at least a(C)/2 less the losses 1/2−w at its units. These total less than 1/2. At the upper end,

    3m ≤ b(C) + Σ_units (3w−1),

with an additional saving of at least one if any row is heavy. The extra sum is less than 5/4, and less than one with at most four units. Failure therefore requires five units, otherwise threes only, and b(C)=4k−1. That gives 3 dividing 4k−6, which is impossible. Thus outside-window cycles can always be hit by hitting the cycles with b(C)<64 and the exceptional ones with six or more units.

## Opening in three stages of priority

In the remaining subcubic graph proceed in successive bands k_i=32·2^i. Fix the support U_i of all its current cycles in band i. Repeatedly take a cycle of the remaining support, deleting one edge of that cycle, until a forest remains. Such cycles need not themselves all be in band i. There are r_i=q(U_i) deletions. Each lowers the rank of the whole current graph by one. Choose in this order.

1. If possible use a cycle through an original P_7^+ and delete at that port. Count these by g_i.
2. Otherwise if possible take a cycle through an original C_7. At that vertex delete an edge of the cycle belonging to the exceptional pair. There is always one since two pairs of three elements meet. Count these by j_i.
3. Otherwise delete on any remaining cycle. Count these by h_i.

At a first charge of the second kind the future mass allowance at that vertex falls from 2 to at most 3/2. Indeed the vertex is now of degree at most two and its only possible surviving turn has lower end three. A second charge leaves degree at most one, thus pays at least another half from the original allowance. A first-kind charge loses the whole mass two. These losses apply from the next band onward.

By the degree calculation of PORTTAIL the total edge length of U_i is at most

    M − Σ_{l<i}(2g_l+j_l/2) + 3r_i/2.

Indeed the number of trivalent vertices is at most 2r_i and each adds at most 3/4, including surviving former highs. The reduced allowances are used only at vertices of degree at most two. By HALF the left side of this upper bound is at least k_i r_i/2. Sum after multiplication by 2/k_i, retaining the empty bands after termination. Since Σ_{i>l} 1/k_i=1/k_l, the remaining rank q' just before the band openings satisfies

    q' ≤ M/8 + Σ_i (−g_i+2j_i+3h_i)/k_i
       ≤ M/8 + (2Σ_i(j_i+h_i)+Σ_i h_i)/32.                     (2)

All cycles chosen for the second and third kinds are independent since every one uses its own deleted edge avoided by the later choices. They avoid every original P_7^+. Those of the third kind avoid all original C_7 as well. The rank bound (4) of PORTTAIL applies to each corresponding subgraph of the subcubic graph before band openings. At a surviving former high use the unit rule, and at any original vertex now of degree two in the cyclic core use its actual turn score. More explicitly, on a cyclic component of rank r with 2r−2 trivalent vertices the signed sum less r−1 is at least three and at most

    2(C'_1+C'_3)+C'_7+P'_1+P'_3−(2r−2),

where primes count original types present in the component. This follows at once by the incidence table, also when a cubic seven now has only a single turn. Thus writing A=2(C_1+C_3)+P_1+P_3,

    2Σ_i(j_i+h_i) ≤ A+C_7,       2Σ_i h_i ≤ A.

It follows from (2) that

    1472 q' ≤ 184 M + 69 A + 46 C_7 = Σ_v F_v.                  (3)

## Comparing both signed assignments

On the original H use both signed assignment sums S and S_int, each at least four. They subtract half the degree excess over two, so write s_v and t_v for their respective per-vertex contributions after this subtraction. The degree sum, H2 and the definition of E give

    1472 q(H) = Σ_v B_v + 1472 + 70(E−30) + 162 S + 24 S_int
              ≥ Σ_v B_v + 116 + 70 E,

where B_v is 736(deg_H(v)−2)−70r+1050[port]−162s_v−24t_v. Here r denotes the row weight. At a high with excess x=deg_H(v)−3, s_v=1 and t_v=1+(1+x)/2, giving the unit cubic entry plus 724x. In the table exclude that additional term from B and d=B−F.

| Original vertex | B | F | d |
|---|---:|---:|---:|
| C_1 including highs | 468 | 230 | 238 |
| C_3 | 328 | 322 | 6 |
| C_7 | 420 | 414 | 6 |
| C_8 | 374 | 368 | 6 |
| C_15 | 1348 | 552 | 796 |
| P_1 | 794 | 161 | 633 |
| P_3 | 654 | 253 | 401 |
| P_7^+ | 374 | 368 | 6 |
| P_7^− | 746 | 276 | 470 |
| P_8^+ | 490 | 368 | 122 |
| P_8^− | 862 | 276 | 586 |
| P_15^+ | 558 | 552 | 6 |
| P_15^− | 1302 | 368 | 934 |

Now q(H)≤q'+R+X. Subtract (3) and use 1472−724=748 to obtain (1). The proof has used only H1, H2 and the graph hypotheses. The result is necessary, with no contradiction asserted when the initial deletion cost is large.

Review status, 25 December 2026. This argument is refereed by a fresh Astra run only. See the [scope and corrections](../../bridge25_reviews/METRIC_2026-12-25.md).
