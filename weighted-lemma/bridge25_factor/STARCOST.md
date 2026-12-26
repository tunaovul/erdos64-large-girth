# Larger simultaneous splits at disjoint small regions

Proposed extension of SPLITNINE and PUREPENT, 25 December 2026. Use the assumptions without unit rows or highs. Suppose the local reductions under consideration give the same lifting tests as in those documents. In particular simple circuits on single visits and all the specified reconnections have lifts in one common assigned gap with k≥32. The gap may depend on the projected circuit.

## Allowed deficits

At a double visit split the projected circuit into the two new single passages. Write D for the payment at that double visit and w,w' for the two single requirements 2a_min−b_max. A split with w+w'≤D+3 is handled by immediate induction. If two bad double visits alternate, the arrival-departure exchange of SPLITNINE should make the sum of their new single requirements no larger than the original payment, allowing immediate induction again.

Here is a sufficient local rule for a joining edge of signed cost J between two consecutive groups. Use half-odd-integer exterior contributions y_i for assignment S. Within groups y_i+y_j must cover w_ij. Across groups allow a distinguished matching on which y_i+y_j+J≥w_ij is enough. On other crossing pairs require y_i+y_j≥w_ij+max(0,J−3). Then any bad double split creates two distinguished pairs, and at two alternating bad visits the exchanged pairs meet the preceding requirement since none of those pairs are distinguished. The older pure pentagon of PUREPENT satisfies the same alternating test directly without needing a matching.

The loss at a surviving nonalternating cut is at most 3+c, with c=1 for the earlier cuts, and c=9 allowed at new ones (in particular J≤6). Write a_i,b_i for minimum lower and maximum upper costs at each new distinguished single. The following conditions suffice at these cuts.

| type | c | each b_i at least | lower drop l at least | upper drop g at most |
|---|---:|---:|---:|---:|
| earlier | 1 | 12 | 2 | 40 |
| new | 9 | 34 | 10 | 40 |

Drops are the sum of the two separated single costs minus the cost of reconnecting through disjoint original passages. Different reconnections for the two extrema are valid if both pairings join the two separate circuits into one, and varying these reconnections preserves the gap for every circuit. This is automatic for two alternating endpoint pairs on an original circle among disjoint small circles. Indeed either pairing using nonintersecting arcs connects the two circuits, and these choices are independent over the edges of a star of circuits since those edges form a tree. Upper sums vary by at most the upper sum of the whole circle, below 64. All lifts have k≥32 since they use exterior edges of the disjoint small regions, so no jump across the next gap of at least 67 is possible.

For the earlier nines in SPLITNINE this improves the previous upper drop 54 to 40. The incoming two distinguished pairs j,j+4 alternate. The two possible total upper costs of the reconnections sum to b(circle) plus the row weights of the four ends, at least 59+28=87. The larger is therefore at least 44. Both separated costs are at most 42. The lower comparison is unchanged. The cuts of PUREPENT and TWOTHREE already satisfy the table.

## Proof of the star estimate

As in SPLITNINE form the tree of separated circuits. At a node v the costs are A_v=2k_v+d_v and B_v=4k_v−s_v with d_v,s_v positive integers, and p_v=2A_v−B_v=2d_v+s_v. We require

    Σ_v(p_v−3) ≥ Σ_edges c.

Indeed subtracting three per edge in addition to c then leaves a total payment of at least three.

Take a counterexample subtree minimal in the number of nodes. At v let C_v be the total incident c in this subtree. Then p_v−3<C_v. Otherwise deleting v and applying minimality on the remaining subtrees proves the estimate. Let r_v and t_v count the incident new and earlier edges respectively. Thus

    C_v=9r_v+t_v,       B_v≥34r_v+12t_v≥(34/9)C_v,
    s_v≤C_v,            d_v≤1+(C_v−s_v)/2.

In particular, for k=k_v,

    s_v≤36k/43,    B_v≥136k/43,    d_v≤1+9k/17−s_v/2.          (1)

Recombine v with any subset of its immediate neighbours by the two original connections at their respective cuts. The resulting circuit is simple with independently variable single visits, since the circuits after separation can only meet at their cuts. At each cut the joining operation joins two circuits using two disjoint connections. Thus the extrema A,B after summing the corresponding increments must still avoid the targets.

### Smaller neighbours

A smaller neighbour w with h=k_w<k adds at most 43h/17−1 to A and at least 136h/43−40 to B. For h≥32 the latter is above 61 and the former is at most 4/3 times the latter. If h=k/2, the single addition gives A<4k and B≥4k by (1), since k≥64 and 68k/43−40>36k/43. Thus all smaller neighbours have h≤k/4.

If the upper increments from them could total at least s_v, stop at the first addition reaching that sum. Prior lower increments total less than 4s_v/3 and the last is at most 43k/68−1. Hence

    A < 2k+1+9k/17−s_v/2 + 4s_v/3 + 43k/68−1 < 4k,

using s_v≤36k/43. This contradicts B≥4k. Thus p_v−3≥s_v−1≥61m where m counts all smaller neighbours.

### Maximum scale

For k≥64 a vertex at the maximum scale has at most one neighbour at its own scale. Two give a recombination with A≤3(43k/17+1)<8k and B≥3·136k/43−80>8k. Two adjacent vertices v,w at this scale satisfy d_v+d_w≥l+1, since B≥2·136k/43−40>4k. Thus

    (p_v−3)+(p_w−3) ≥ 2l−2 ≥ 2c.

Remove every maximum-scale vertex. The edges between them form a matching, so pairs without smaller neighbours cover their mutual edge. A vertex with smaller neighbours covers all those edges and any equal-scale edge by the bound 61m. All other subtrees satisfy the estimate by minimality. This excludes any maximum scale at least 64.

### All scales 32

At any vertex r_v≤3. Combining B_v≥34r_v+12t_v with s_v≤9r_v+t_v gives s_v≤26. Indeed for r_v=3 use B_v≥102 and for r_v≤2 use 13s_v≤128+74r_v. Also C_v≤29 by B_v≤127. A two-node tree is excluded by the same lower-drop comparison as above, since 2·136·32/43−40>128.

Now take a leaf v, its neighbour u and another neighbour w of u. Recombining these three gives A≤3(43·32/17+1)<256, so B<256. It follows that s_v+s_u+s_w>48. If vu is new, d_v+d_u≥11 by the two-vertex comparison. Hence

    s_v+s_u ≤ (9+2)+(29+2)−22 = 20,

contradicting s_w≤26. If vu is earlier then s_v≤1 and t_u≥1. When r_u=3 this gives B_u≥114 and s_u≤14. When r_u≤2 use 13s_u≤128+74r_u to obtain s_u≤21. Thus in this case as well the sum cannot exceed 48. This proves the estimate.
