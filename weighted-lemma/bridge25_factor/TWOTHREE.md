# Nines with a fifteen and two threes, 25 December 2026

Proposed extension of [PUREPENT](PUREPENT.md). No separate referee has checked this extension. Use the hypotheses of Lemma 7.3 without highs or unit rows. Then at least one of the following is necessary.

* A cycle of upper sum below 64 has order at least six and contains at least three threes.
* A ten-cycle has two threes and eight rows in {7,8} with at most one eight.

This conclusion uses [DENSITY](../bridge25_series/highmetric/DENSITY.md), [ONEPENT](../bridge25_series/highmetric/ONEPENT.md), [HEAVYCIRCLES](HEAVYCIRCLES.md), [SPLITNINE](SPLITNINE.md), [ONENINE](ONENINE.md) and PUREPENT, in particular their conventions on taking extrema over the two passages and charging disjoint openings. Write small for upper sum below 64.

## The new circle

Suppose neither possibility holds. The only small cycles of order at most five are already listed in PUREPENT. The only new cycles to consider have exactly two threes. With h rows in {7,8} and x fifteens they have

    a ≤ 4+4h+6x,     b ≥ 6+7h+15x.

At order at least six this requires b≥34, so a≥33 and b≤63. Solving these inequalities gives (h,x)=(8,0) or (6,1). The first would be the second alternative of the claim. The second is a nine-cycle of upper sum 63, all six intermediate rows being sevens. The fifteen uses lower end six and at most one seven uses lower end three.

All the small cycles are still odd and have order at most nine. The ear proof of ONEPENT still works. In detail, an ear from one small cycle off another between two common vertices has length at most eight edges, by subcubicity. Both closures have order at most sixteen. They contain at most two fifteens, so at order at most fifteen the lower sum is at most 64. At order sixteen both original circles have length nine, the ear and the closing arc use eight edges each, and the closure contains all vertices of both circles. If a fifteen occurs then at least two threes occur, again giving lower sum at most 64. Thus both closures are small by H1, although one is even. This proves disjointness. A chord is excluded in the same way. In an exterior cycle at the new nine, changing passage changes the upper sum by at most 57 from the seven possible internal vertices. This is smaller than the gap jump of at least 67 for nonsmall lifts. The independent passage comparison of SPLITNINE therefore still applies.

## Incidences

Put the fifteen at 0 in cyclic order. Write r_i and l_i for the upper and lower turn costs around the circle. Let f be the number of soft sevens, so the circle score is 5−2f. For the assignment S let x_i be the original exterior incidence at each exit and use x_i+z_i in the quotient. Put c=4−2f. With joining edge cost J, zero at a single vertex, the saving in S is

    Δ = c − Σ z_i − J.

Indeed the original score contribution including exterior edges is 5−2f+Σ(x_i−1/2). In the quotient subtracting half the degree excess gives 1+J+Σ(x_i+z_i−1/2), also for a split.

Use incidence lengths on the two internal edges of a turn at most m_i=1,2,3 for a three, seven, fifteen respectively. At a fifteen the three lengths are 1,3,3, so twice an incidence length less half the upper weight gives precisely its S incidence. The same identity holds on sevens and threes. For exits i,j and the two open arcs I between them put

    W_ij = 2(m_i+m_j) + 2 min_I Σ_{v in I} l_v
             − (r_i+r_j)/2 − max_I Σ_{v in I} r_v.

This is an upper bound on w_ij−x_i−x_j in the terminology of SPLITNINE. Subtracting the exterior contributions leaves just the two internal endpoint incidences for the lower length, and half the two upper weights for the upper length. The bound allows either orientation at a soft exit.

Let g be the number of exits, at least two. Open at a longest run of consecutive ports measured in l. The loss of future mass is half the sum on that run, zero if all positions are exits. Write P for 184 times this lost mass plus the sum of the nine original vertex charges from DENSITY. We need P+162Δ≥1472, allowing the extra contribution of the second signed assignment where explicitly used.

## Finite construction

Run `python3 -IB two_three.py` in this directory. The [checker](two_three.py) tests 28 light placements, seven choices of a soft position or none, and 502 exit masks per choice. The second test takes two-element combinations on the reversed vertex list and reverses the soft-position, exit-mask and greedy tie orders. Start with each z_i equal to the ceiling of half the largest W_ij at that exit. In decreasing order of these initial values replace each by the maximum W_ij−z_j over the other exits. This preserves every pair inequality. Use a single vertex initially.

Of 98392 placements in either test there are 32 initial shortfalls, six at 1114, eight at 1325 and eighteen at 1438. These serve as positive controls for the further comparisons. In all 32 the exits are equally divided between {1,2,3} and {6,7,8}, with g=4 or 6. For all pairs W_ij≤−2 except possibly j=i+5 in increasing order, where W_ij≤0.

* In S_int contract to a single vertex with incidences x_i−1/2 on the first group and x_i+1/2 on the second. The pair inequalities hold. Its original contribution exceeds the original S contribution by g/2, and the adjustments sum to zero. Thus S_int saves c+g/2. In the cases at 1438 keep the original greedy S solution as well.
* In the cases below 1438 split into the indicated consecutive groups. For g=4 at 1114 use J=2 and all z_i=−1. In all other cases use J=1 with z_i=−1 in the first group and 0 in the second. The distinguished pairs are those with j=i+5. All pairs satisfy the ordinary bound except that these matching pairs may use the joining edge. This gives Δ=c+J(g/2−1).

For g from two to nine the minima, including the additional 24 times the saving in S_int where used, are respectively

    2061, 2525, 1482, 1902, 1486, 1902, 1747, 1816.

## Double visits

At a double visit to a split of cost one, cutting into two circuits increases the payment by at most two in total. Two inductive lower bounds of three suffice, as in SPLITNINE. Cut these first. Singling any other visits by this cut never increases their cost, since their two original within-group turns use the ordinary bound.

The cost-two split occurs just twice, related by reflection. The exits are 1,3,6,8, the threes at 1 and 6 and the soft seven at 3 in one orientation. The only distinguished pairs are 1,6 and 3,8. Their maximum upper costs are 35 and 39, and their minimum lower costs are each at least 18. Reconnecting within groups gives arcs on 1,2,3 and 6,7,8 of combined upper cost 34 and lower cost at most 20. Thus the upper drop is 40 and the lower drop is at least two. The matching test for alternating visits still holds.

In the tree comparison of PUREPENT each incidence still contributes at least twelve to the upper cost. At a centre with two low neighbours at the same scale k=32, if either joining cut is new, the two upper drops total at most 40+54. The recombined upper cost is at least 11·32−94=258>256. Otherwise PUREPENT applies unchanged, counting only the old split nines in the extra allowance of 26 per incidence. All other comparisons use just the uniform lower bound twelve and the upper drop bound 54.

This proves the required signed lower bounds simultaneously. Each new contraction in S_int has degree at least four, preserving its rank requirement. No additional openings are needed beyond the one per circle. The global comparison of ONENINE and PUREPENT now gives the same contradiction with remaining constant at least 116+70E−162>0.
