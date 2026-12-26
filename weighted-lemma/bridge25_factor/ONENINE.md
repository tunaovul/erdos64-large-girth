# Nine-cycles and at most one three per small cycle

Proposed proof with two short finite checks, 25 December 2026. Assume no highs and no unit rows in Lemma 7.3. Call a cycle small if its upper endpoint is less than 64. Then **some small cycle contains at least two threes**.

Use bridge25_series/highmetric/{DENSITY,ONEPENT}. The other local proofs are HEAVYCIRCLES.md and SPLITNINE.md here. Suppose every small cycle has at most one three. By ONEPENT the small cycles are vertex-disjoint, each a pentagon with one three, a nine-cycle of sevens or a nine-cycle with one three and eight rows in {7,8}. Every such cycle needs at least two exits by bridgelessness and by the order bound. On each nine-cycle with one three at position 0, label its other vertices 1 through 8 cyclically. At most four are eights since b≤63. At most one heavy position is soft, meaning its lower endpoint on this circle is three, since a≥33. Other heavy positions are hard.

## Nine exits

Use S of DENSITY. At a cubic vertex the original signed contribution to an exterior incidence is written x_i. At each hard eight choose the rounding with x_i=−1/2. At a soft eight the exterior incidence has x_i=3/2. These choices do not change the total S. Contract the circle to a single vertex, using x_i+z_i with

    z = (−15,−11,−3,4,12,12,4,−3,−11).

For each pair of exits let d≤4 be the shorter distance in edges, and B the upper length of that arc in the additive edge metric with half vertex weights at the incidences. Using the lower cost along this arc and the upper cost along the opposite arc bounds the required cost w_ij defined in SPLITNINE. In the first passage use the exact turn costs 2a−b. After subtracting the exterior incidence x_i, each endpoint contributes at most 1/2. This holds directly at a three or seven. At a hard eight the turn costs at most zero and x_i=−1/2 by the choice above. At a soft eight it costs at most zero and x_i=3/2. The interior turns cost at most one each, and at most zero at eights. Thus the passage costs at most x_i+x_j+d minus the number of eights strictly inside the selected arc. Using the opposite passage for the upper end increases the subtracted b by b(circle)−2B. Since b(circle) is 59 plus the number of eights, we obtain

    w_ij − x_i − x_j ≤ 15d − 59 − 4[0 an endpoint] − 8[0 interior].

Here the eight corrections from 2B count endpoints once and internal positions twice. They are absorbed by the two subtractions just described. The smallest slack in z_i+z_j for d=1,2,3,4 is respectively 22,15,7,0, by substitution in this nine-entry list.

The sum of original signed turns around the circle is at least 9−4−2=3. Rounding up a turn can only improve this lower bound. Indeed each eight can decrease this sum by one from the reference value one, and a soft turn costs at most two more. The signed saving Δ is this sum minus one minus Σz_i, hence at least 13. The coefficient 162 of S alone then pays more than 1472.

## At least one port

There are g exits, 2≤g≤8. Use either a single contracted vertex or the split joining edge of signed weight two from SPLITNINE. In the split put 1 through 4 on the first side and 5 through 8 on the other side, with 0 on the first side. The only discounted pairs are j,j+4, j=1,2,3,4 when both positions are exits. The passage and reconnection checks of SPLITNINE apply unchanged. They use only the original arcs at those heavy exits. In particular a passage of distance four has upper end at most 42 if distinguished. Two distinguished pairs reconnect along arcs contained in the two heavy four-position intervals, with total lower cost at most 32 and upper cost between 28 and 64. The exceptional permission for a joining edge is used only with both groups represented. If no distinguished pair is present the single vertex is always preferable.

For any pair of exits at distance at most three the requirement w_ij is at most 32−45=−13. The longer arc has at least seven positions, at most one of them light. For distance four use this upper bound w on w_ij. Count twice the lower costs on the four-edge arc, and subtract the upper costs on the complementary arc. At each endpoint the exterior turn has lower end at most

* two for a three,
* three for a cubic seven which is hard on this circle, since its exceptional pair is the two circle edges,
* four for every other heavy row.

Thus the bound depends only on the eight locations, the possible soft location and the endpoint positions. With w so defined and e equal to two on a discounted pair, zero otherwise, construct exterior half-odd-integers

    y_i = v_i−13/2,       v_i a nonnegative integer,
    v_i+v_j ≥ 13+w−e       for each available pair at distance four.

This proves all the sufficient inequalities in SPLITNINE. The graph of distance-four pairs is a nine-cycle, and at least one position is missing. After cutting there, its restriction to the exits is a disjoint union of paths. Starting at zero on each first vertex, set each next value to max(0,13+w−e−v_previous). This satisfies the bounds. For the reverse check, on a path with consecutive demands c_j the recurrence

    F_0=F_1=0,       F_{j+1}=max(F_j,F_{j−1}+c_j)

gives the very same sum. Its successive differences are exactly the constructed nonnegative values. An absent edge is handled as demand zero.

For each option compute b_0 or b_1 as the sum of the v values plus the weight of its joining edge, zero for the first option. The contribution to S after subtracting half the degree excess is 1+min(b_0,b_1)−7g. The original contribution S_0 uses one at the three, minus one at heavy exits and 2l−r at heavy ports with active lower end l and row r. Therefore

    Δ = S_0−1+7g−min(b_0,b_1).

For the opening delete one edge at a port in a consecutive run of ports with largest total original mass L, using l/2 at each port. All this mass is absent from the later support. The local payment is

    162Δ + 184L + Σ d(v),

using only the original DENSITY charges d(v) on this nine-cycle. No improvements in the other signed assignment or effects on adjacent exits are needed.

### Enumeration

There are Σ_{i=0}^4 binom(8,i)=163 choices of eights, nine choices of the sole soft position or its absence, and 501 subsets of two through eight exits. The table includes all combinations, regardless of whether they extend to graphs. In the third column the split strictly improves this construction. The fourth counts configurations where this particular single-vertex construction falls short of 1472 and the split reaches it.

| g | tests | improved | needed | minimum payment |
|---|---:|---:|---:|---:|
| 2 | 52812 | 0 | 0 | 2247 |
| 3 | 123228 | 0 | 0 | 2802 |
| 4 | 184842 | 8802 | 56 | 1603 |
| 5 | 184842 | 42600 | 0 | 2158 |
| 6 | 123228 | 69650 | 588 | 1556 |
| 7 | 52812 | 46313 | 0 | 2320 |
| 8 | 13203 | 13167 | 543 | 1605 |

Both orders give these values over 734967 tests. The minimum at six exits is attained with ports at 2,6,8, eights at 3,4 and a soft seven at 7. Then Δ=7, 184L=368 and Σd(v)=54. This gives 1556. Reproduce with assertions enabled from this directory using

    python3 -IB one_nine.py
    python3 -IB audit_nine.py

The first order uses the incidence construction and the second its reverse-order recurrence. Saved output is in one_nine.log and audit_nine.log.

## Conclusion over all circles

Remove one cycle edge per small circle by the rules here and in ONEPENT and HEAVYCIRCLES. At a circle of all sevens every other small cycle misses it by the disjointness conclusion, so use the clean-circle calculation there. In the S comparison contract the small circles as indicated, allowing the indicated splits. SPLITNINE gives weight at least three on every projected cycle, with any number of split visits. In the independent S_int comparison contract only those pentagons indicated in ONEPENT. Each contraction lowers rank by one. The remaining rank is at least one, because each disjoint original circle contains at least two cubic vertices. If positive joining edges are bridges, discarding them leaves the rank unchanged and can only lower total cost. The whole first comparison can thus lose at most 162 from the baseline S≥4, by applying the signed rank lemma separately in the cyclic components as in SPLITNINE and HEAVYCIRCLES. Any contracted vertex in the second comparison has degree four so its quotient has rank at least two. It is bridgeless.

All mass removals and changes of future allowances occur on disjoint sets, with the pentagon adjustments as in ONEPENT. Thus each small circle pays at least its 1472 deletion cost in the comparison of DENSITY. The remaining constant 116+70E is greater than 162 even at E=1. This contradicts that comparison and proves the claim.
