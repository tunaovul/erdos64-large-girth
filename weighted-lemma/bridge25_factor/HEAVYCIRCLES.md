# A rank requirement on small cycles using a three

Proposed proof, 25 December 2026. Assume Lemma 7.3 without highs or unit rows. Use bridge25_series/highmetric/DENSITY.md and retain its notation E,S,S_int,M,d(v). A cycle is small when b(C)<64. Let r be the dimension over the binary field of the span of the edge sets of the small cycles using at least one three. Then

    1472r ≥ 116 + 70E + Σ_v d(v).                              (1)

In particular, at least one such cycle is required, and the assertion holds at every order for all choices of the heavier rows. We use the rank of a span, which need not equal the rank of its support.

## The other small cycles

Every small cycle avoiding threes is a nine-cycle all of whose vertices are sevens. Indeed for upper sum at most 31 the lower sum obeys 2a≤8b/7 by the row ratios. In the gap 16<a≤b≤31 there are at most four vertices and no fifteen is possible on a four-cycle. Thus a≤16. A triangle with a fifteen has a≤14 at this upper sum. Lower gaps cannot contain three heavy vertices. For 32<a≤b≤63, let n_c be the number of vertices and x the number of fifteens on the cycle. Then 7n_c+8x≤63 and 4n_c+2x≥33 force x=0 and n_c=9. All nine rows must be sevens. At most three active turns have lower end three. Call these nine-cycles heavy circles and let m be their count.

Two heavy circles meeting anywhere share an edge by subcubicity. Distinct ones would therefore have a nonzero binary sum of even order at most sixteen, decomposing into cycles made entirely of sevens. A cycle of sevens of order at most sixteen has a≤64, hence b<64 by H1, and must have order nine. Thus neither one nor two or more cycles can realize this sum. The heavy circles are vertex-disjoint.

Call a heavy circle clean when no other small cycle meets it. Let m_0 be the number of clean circles. Each of the other heavy circles meets the support of a basis selected from the small cycles using a three, since every edge of any generating cycle is covered by some basis cycle. In fact each basis cycle can meet at most one heavy circle. Consequently

    m−m_0 ≤ r.                                                  (2)

To prove the contact bound, use the integer expansion of bridge25_series/double/TWELVE.md §1. A three has mass one, sevens and eights have mass two, and a fifteen is expanded to a path with two or three vertices used on each turn. For a cycle of mass c with j sevens and eights we have k<c and 3c+j<4k. In particular the small cycles have mass in {5,9,10,17,18,19,20,21}. The mass-five cycles use no doubles.

Take a small cycle C using a three and meeting a heavy circle D. For each excursion off D write z for the mass of its interior outside D, and e for the shorter distance between its ends in edges of D. The ends are distinct and z≤17 since both ends have mass two. Closing on the two arcs of D gives masses

    z+2(e+1),         z+2(10−e).

The two cycles have at least e+1 and 10−e doubles respectively. The following are all possibilities from the tests above and the lower end 33 of the next band.

* At e=1 the masses differ by fourteen. The smaller cannot be five, and nine or ten would make the larger twenty-three or twenty-four. Thus the smaller is at least nineteen and at most twenty by its two doubles. This gives z=15 or 16.
* At e=2 the difference is ten. The only candidate below seventeen is nine, but its companion nineteen cannot use eight doubles. Above sixteen the larger would lie from twenty-seven to thirty-one.
* At e=3 the difference is six. Nine has companion fifteen, ten is excluded by the doubles, and the larger companion of a mass from seventeen to twenty-one lies in the next forbidden gap.
* At e=4 the difference is two. The smaller is at least seventeen by its five doubles, the larger at most nineteen by its six. Thus z=7, all seven units of mass from threes. Indeed the larger circle already contributes 3·19+6=63 to its actual upper end, so no extra double or fifteen can occur outside D.

Two excursions would already cost 2(7+4)=22, counting both ends of each. Thus C has one excursion, and meets D in one arc. In the last case all of C outside D consists of threes and C meets no other heavy circle. In the first case it uses the one-edge arc, since the other closure is too large. If there were two heavy circles meeting C, both contacts would therefore be single edges. Replacing both by their complementary arcs gives a simple cycle of mass c+28 equal to 47 or 48, impossible. This proves (2).

## Signed contraction at clean circles

Contract each clean circle to one vertex. Each such circle has at least two exits by bridgelessness and q(H)≥1+9/2. There is no extra edge between its own vertices, since closing along the shorter arc would give a cycle of at most five sevens. The quotient is connected and bridgeless, allowing parallel edges. Its rank is q(H)−m_0≥1, since each clean circle uses at least two cubic vertices and q(H) equals one plus half the cubic count.

For any simple quotient cycle through contracted vertices, choose joining arcs on its visited circles independently. Every lift is a simple cycle using an exterior edge at a clean circle, and so has b≥64. Its gap 2k<a≤b<4k has k≥32. Changing one chosen arc varies b by at most 49. A change of gap is impossible since the current upper bound 4k−1 and the next lower bound b≥3a/2≥3(4k+1)/2 differ by more than 49 for k≥32. Thus the sum of the smallest passage lower ends and the sum of the largest passage upper ends still fit in the same gap. In particular the cycle cost using the local values

    w_ij = 2 min a_ij − max b_ij

at contracted turns and 2l−r at untouched turns is at least three. Here the passages include the two endpoint turns with their exterior incidences. Cycles visiting no contracted vertex keep their original test.

Use the original half-odd-integer signed assignment for S of DENSITY at untouched vertices. On a cleaned circle let x_i be the original signed contribution of the exterior incidence at exit i, either −3/2 or 1/2. For distinct exits i,j write d for their shorter distance in edges around the circle, so 1≤d≤4. Give each incident edge at a seven an incidence length for the actual lower end, equal to one opposite the exceptional pair and two at the other slots. The actual signed incidence is twice this length minus 7/2. Thus the shorter passage has twice its lower end at most x_i+x_j+7+8d, counting at most four length per interior edge of the passage. The longer passage has upper end 7(10−d). It follows that

    w_ij ≤ x_i+x_j+15d−63 ≤ x_i+x_j−3.                         (3)

At a contracted circle with g exits pick a largest set of exits containing no pair at distance four. Its size α is at least floor(g/2), and at least ceil(g/2) if g<9. Indeed the graph of distance-four pairs on all positions is a nine-cycle, and deleting any position leaves a bipartite graph. Use adjusted exterior incidences x_i−2 on the chosen set and x_i−1 at all other exits. By (3) they suffice for each turn, and edge weights are integers.

Let f≤3 be the number of turns with lower end three along this circle. Its original contribution to S, including its exterior incidences and subtracting half the degree excess, was

    9−2f + Σ_i (x_i−1/2).

In the quotient the contribution is

    1 + Σ_i (x_i−1/2) − g − α.

Thus the signed saving is Δ=8−2f+g+α. By the signed integer lemma of general_astra/RANK.md the quotient has score at least four when its rank is at least two, and at least three in rank one. Consequently

    S ≥ 4 + Σ_clean Δ − [q(H)−m_0=1].                          (4)

When m_0=0 the possible loss is absent. The other signed assignment S_int is used only on H itself.

## Opening and mass loss

For each heavy circle which is not clean, choose one edge shared with some small cycle using a three. The corresponding coordinate functionals on the mixed span in (1) are independent. Indeed each witnessing small cycle has a one in its chosen coordinate and zero in all other chosen coordinates by the contact bound proving (2). Extend the chosen coordinates to r independent edge coordinates on that span. Deleting those r edges hits all small cycles using a three and every heavy circle which is not clean.

Also delete one edge on every clean circle. On a clean circle with g<9 exits take that edge at a port in a longest consecutive run of ports. Such a run has length at least ceil((9−g)/g). No port in that run can then occur on any remaining cycle. Write L for the total original mass of these chosen runs, counting at least 3/2 per port by the metric of DENSITY. All remaining cycles have k≥32.

In the proof of DENSITY the deletions cost at most m_0+r ranks. In the subsequent geometric sum replace M by M−L since the indicated original ports are absent from every surviving support. This is disjoint from all future losses at the priority openings. Retain the improvement (4) at coefficient 162 in its final comparison. We obtain

    1472(m_0+r) ≥ 116 + 70E + Σ_v d(v) + 184L
                    + 162Σ_clean Δ − 162[q(H)−m_0=1].           (5)

Each clean circle covers its own 1472 with at least 162 to spare. The table gives lower bounds from Δ and L alone.

| g | Δ | run mass | combined gain |
|---|---:|---:|---:|
| 2 | 5 | 6 | 1914 |
| 3 | 7 | 3 | 1686 |
| 4 | 8 | 3 | 1848 |
| 5 or 6 | 10 | 3/2 | 1896 |
| 7 through 9 | 13 | 0 | 2106 |

Subtracting the clean-circle costs in (5) yields (1).
