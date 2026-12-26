# Allowing pentagons of threes in the one-three argument

Proposed strengthening of ONENINE, 25 December 2026. Retain the assumptions of Lemma 7.3 without highs or unit rows. Then some small cycle, meaning b(C)<64, contains at least two threes and has order greater than five.

Suppose instead that every small cycle either uses at most one three or has order at most five. At order n≤5 a cycle using a fifteen has a≤30, hence b≤31. Then b≥3n+12x for x fifteens leaves just x=1. For n=3 the lower sum is at most fourteen, and for n=4 or 5 at most one additional heavy row is possible, giving a≤16. This is impossible since b≥21. Without fifteens a≤20. In the gap below 16 a cycle needs 2n+2h≥9 and 3n+4h≤15 with h sevens or eights. These force n=5 and h=0. In the gap above 16 two threes leave a≤16. Thus the only new possibility is the pentagon of threes. All small cycles still have odd order at most nine and rows in {3,7,8}. The ear argument of bridge25_series/highmetric/ONEPENT.md still makes them vertex-disjoint and chordless.

## Pure pentagon payments

A passage at shorter distance one has w=−7, and one at distance two has w=0, since the minimum number of positions is d+1 and the maximum is 6−d. An opening removes the mass of at least one port if there is any. Use the charges in DENSITY.

With four exits contract to a single vertex in S. Give two adjacent available exits −1/2 and the others +1/2. The score after subtracting half the degree excess is −1, giving Δ=6. Thus the payment is at least

    162·6 + 4·6 + 401 + 184 = 1581.

With two or three exits give one −1/2 and all others +1/2. This gives Δ=5, enough since 162·5+2·401>1472.

With five exits split into the groups 0,1 and 2,3,4 in cyclic order, using a joining edge of weight two. In S take incidences −5/2 on the first group and +1/2 on the second. In S_int take −2 and 0 instead. Single turns cover both w values directly. The new scores are −3 in S and −7/2 in S_int, including the edge and subtracting 3/2 in both. From original scores 5 and 15/2 the savings are 8 and 11. Hence

    162·8 + 24·11 + 5·6 = 1590.

The two signed constructions remain independent. In S_int the earlier pentagon contraction of ONEPENT is kept where used there, while all nine-cycles retain their original vertices and edge incidences. In S use all earlier contractions and splits from ONENINE.

## Multiple visits with both kinds of split

Use the argument of SPLITNINE with the following changes. In either assignment the new pentagon has total payment −4 at any double visit. Cutting at a double visit creates two new crossing single turns. If either is adjacent, the combined new cost is at most −7. Thus induction handles that case, including any other double visits separated into two singles, by the within-group bounds. Otherwise both new turns have distance two and contribute zero. At two alternating double visits the exchange of the arriving and departing ends from SPLITNINE still applies. Indeed at a new pentagon a different crossing pairing cannot also have both distances two. The sets of distance-two partners across the split for 0 and 1 are {2,3} and {3,4}, with just one element in common. Thus the new pairings there cost at most −7, or are within-group and cost at most −4. At nine-cycles use the matching rule as before.

In the absence of alternation there is again a tree of single-visit circuits and the loss per cut is at most four. When recombining a node with neighbours at pentagons the two within-group arcs use four or five positions in total. The two distinguished passages each had a=6 and b=12. So the lower cost drops by at least two and the upper cost drops by at most twelve. Every tree incidence now contributes at least twelve to B, and every incidence at a split nine contributes at least 38. The gap and lifting tests are unchanged. In S_int at a retained ordinary vertex use its actual turn 2l−r in these comparisons, as in S. A base circuit in S_int avoiding all contracted regions can itself be small, in which case the original signed lower bound three suffices. Every node of a tree with at least one cut meets a split region, as does every recombination, so the lower scale 32 used below holds by disjointness.

One numerical improvement on the upper drop g at a split nine is useful. It is at most 54. The two distinguished upper costs are at most 42 each. If either is realized on its four-edge arc its value is at most 39, and subtracting at least 28 suffices. Otherwise both longer arcs are used. Their reference upper costs with all heavies sevens are 38 each. If the two distinguished pairs have starting positions at distance at least two within the first group, the recombined upper cost is at least 42. If those starts are consecutive, the two longer arcs have five common vertices as a pair of translated six-vertex intervals. These include 0 and two of the four ends of the distinguished pairs. After subtracting the two within-group one-edge arcs, each end has coefficient at most one. There are at most two heavy positions of coefficient two. With at most four eights the total increment over the all-seven reference is at most six. Thus g≤76−28+6=54.

## Tree payment with the smaller incidence bound

Use all notation of SPLITNINE, in particular p_v=2d_v+s_v with d_v,s_v positive integers, and n_v the total degree in the tree. Vertices with p_v≥3+n_v can pay all their incident edges. At every other vertex, called low, we have

    d_v ≤ 1+n_v/2,     s_v ≤ n_v,     12n_v ≤ B_v < 4k_v.

For a low neighbour w at scale h<k=k_v, its increments of A,B when recombining with v satisfy

    A_w−l_w ≤ 13h/6−1,       B_w−g_w ≥ 11h/3−54 ≥ 63.

The first increment is at most 9/8 of the second since h≥32. If adding smaller low neighbours first reaches s_v in the upper increments, the lower increments before the last step total less than (9/8)s_v≤3k/8. Including the last step gives

    A ≤ 2k+1+k/6 + 3k/8 + 13k/12−1 < 4k,

an impossibility with B≥4k. Thus p_v−3≥s_v−1 covers at least 63 times the number of smaller low neighbours.

At two low neighbours of equal scale k with the low centre v, recombining both gives A≤3(2k+1+k/6)<8k. The upper sum is at least 11k−108, exceeding 8k at k≥64. When k=32 this still suffices if either cut is at a pentagon, since the total drop is then at most 66. Otherwise both cuts are at split nines. For a low vertex with j such incidences,

    128−s_v = B_v ≥ 12n_v+26j ≥ 12s_v+26j.

Hence s_v≤5 at the centre with j≥2 and s≤7 at either neighbour with j≥1. The recombined upper sum is at least 384−5−14−108=257, again impossible. Finally two adjacent low vertices at equal scale cannot both have p=3, since the lower sum drops by at least two and the upper by at most 54. Thus equal-scale edges between low vertices form a matching and can be paid as in SPLITNINE. This proves the signed comparisons with all the stated splits.

For the global conclusion use the same final calculation as ONENINE. The second quotient has rank at least two whenever a contracted four-exit vertex or a split with five exits occurs there. This follows from the total degree excess over two, since all groups have degree at least two and a five-exit split has combined excess three. A bridge of positive joining cost may be dropped exactly as in SPLITNINE. Thus the only possible rank-one loss remains the one already allowed. All new payments exceed 1472, proving the claim.
