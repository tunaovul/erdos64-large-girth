# Passage bound for a clean family with at least three classes

Proposed, 25 December 2026. Use the heavy-ordinary case after the early deletions and the families of [COMMON](COMMON.md). Each short class has scale 32. A clean family has no edge on any original cycle of scale at most 32 outside the family. In particular a simple cycle using both a family edge and an edge outside the family has scale at least 64. Write M for length in the original metric with vertex masses one, four, four and six at highs, sevens, eights and fifteens respectively, counting half at each end of a path. A short cycle has length 33 through 39.

**Claim.** In a clean family of at least three classes, between any two different vertices there are simple paths with
$$
                        2\min a-\max b\le-17
$$
counting both terminals, with their exterior turns when specified. The paths are connected in upper length by steps of at most 63. In particular the score applies on a simple lift with fixed exterior meeting the family only at the two terminals. This is an input to an ordered star replacement. It is not in itself a payment for the family.

## Metric convention

For two paths of lengths d and L, the first used for the lower and the second for the upper end,
$$
                      2a-b\le 2d-1.6L+1.                             \tag{1}
$$
In fact the ordinary interior upper weights exceed 1.6 times mass by at least 0.6 and the highs lose 0.6 each. If k terminals are high, the interior has at most $1-k$ more highs than ordinary vertices, by counting the ordinary separators between highs. At an endpoint of mass m and upper weight w the correction is at most $1.8m-w$, hence at most 0.8 for a high or 0.2 for an ordinary vertex. The sum of all corrections is at most $0.6(1-k)+0.8k+0.2(2-k)=1$. The lower ends are bounded by mass at every turn. This proves (1). It suffices in what follows to have $d\le36.5$ and $L\ge d+20$, giving at most $-16.4$ and thus at most $-17$ by integrality.

We will use small connected subgraphs with specified short generators. The step test is [FREEBLOCKS](../bridge25_factor/FREEBLOCKS.md) §2. For clarity, require that every nonempty independent set of binary edge coordinates on the cycle space has a generator containing exactly one of the selected edges. Start a spanning tree with a path of maximum upper sum between the two terminals. The missing edges are independent coordinates by their fundamental cycles. Repeatedly restore a missing edge having a detour on a short generator already present. The minimum upper weight of a simple path changes by at most 63 per restoration, by substituting the detour and deleting closed subwalks. All vertex upper weights are positive and independent of turn. The resulting chain connects the two indicated path weights, since the final minimum is at most both. On a lift each cycle has scale at least 64 and the gap in upper sums between distinct windows is greater than 76 by ISOLATED. Thus the two extrema lie in one gap.

## Two terminals in one class X

Let e be the edge common to all classes, and take a different class Y. Distances inside X are at most 19.5 by the pair-cycle property. The intersection of any short cycle of Y with a short cycle of X, when they share an edge, is a path of length at most 6.5, hence at most two edges. The same length bound holds for the diameter of the intersection tree of X and Y, by the two-point property of DEGREE_CLASS.

If both terminals belong to Y, use the pair cycle in X through them. Its shorter arc coincides with the intersection-tree path by girth, so has length at most 6.5. The other arc has length at least 26.5. If just one belongs to Y, take an intersection edge at that vertex and a pair cycle of X through this edge and the other terminal. Add a short cycle of Y through the same edge. Their intersection is a path P of length at most 6.5. Use a shortest route inside the first cycle, of length d. From the terminal on P one can go to one end of P, around the second cycle to the far end, then along the exclusive part of the first cycle to the other terminal. Its length is at least $33-6.5+d-6.5$ since the last segment has length at least $d-6.5$. Two cycles sharing a path give the required step test. The possible nonzero columns are 10,01,11.

Now neither terminal belongs to Y. Take a pair cycle C in X through them. If it contains e use just C as base. Otherwise add a pair cycle containing e whose labels meet C's pair in precisely one. On a link e prescribes a label outside that pair. In a side tree the cut of e keeps both labels together and has another label opposite. This produces a theta since the two cycles share their common link and the common initial paths in the two side trees. Their difference is the third pair cycle. Every theta arm has mass at least $(33+33-39)/2=13.5$.

Add a short cycle D in Y through e. Its intersection with the base is a path P through e of length at most 6.5. Every base point lies with e on a short cycle of the base, hence connects to e in the intersection if also on D. The intersection-tree diameter gives the bound since the connected intersection lies on D. Take a simple base path through e between the terminals by a two-fan from a subdivision point of e. Its intersection with P is one subpath Q containing e. Indeed if P has two edges and their common endpoint has degree two in the base, both edges must be used. Otherwise the far endpoint of the additional edge has degree two by separation of the theta poles. A path skipping that edge cannot visit this endpoint separately since neither terminal is in Y. Replace Q by the complementary arc of D. This is simple and adds at least $33-2(6.5)=20$. Taking d to be the shortest base distance gives $d\le19.5$ and the new length is at least $d+20$.

For the step test on the theta with D attached, rank is three since the intersection is a path. Take the three pair cycles and D as generators. Restricted to the theta, coordinates within each arm coincide and the three arm columns sum to zero. If no theta cycle isolates a selected coordinate, either all three arms are represented, only one is represented at least twice, or none. With two represented arms each would need multiplicity at least two, exceeding rank. With three there is one on each and independence forces odd multiplicity on D. Since P has at most two edges, exactly one is on D. With one arm represented its columns have rank at most two even with D and any D-exclusive coordinate included. Hence just two are selected and exactly one is on D. With none the assertion is immediate.

## Terminals in different classes with no common class

Choose pair cycles $C_1,C_2$ through e and the respective terminals, and $C_3$ through e in a third class. Write $x,y$ for the ends of e, $w$ for its mass and $A_i=C_i-e$ for the three returns.

The three pairwise intersections consist of e and possibly one extra adjacent edge each. All extra edges are at the **same** end of e. Otherwise, renumbering, $C_1$ shares an additional edge g at x with $C_2$ and an additional edge h at y with $C_3$. The latter two cannot share an additional edge since each has just one return direction at each end. The sum of the three cycles is simple. It follows the exclusive part of $A_1$ from the far end of g to the far end of h, then the exclusive part of $A_3$ to x, then e, then the exclusive part of $A_2$ back. Its length is
$$
 |C_1+C_2|+|C_1+C_3|-|C_1|+2w\ge130-39+2w.
$$
This is above 79 and below 128 by the three individual lengths, impossible. Consequently, naming the possible extra end x, at most one common extra edge occurs, shared by two or three returns. Write s for its length, zero if absent. Thus $w+s\le6.5$.

Rank is three. The generators are independent by private edges. Their nonzero edge columns are among the three unit vectors, 111 and possibly a single pair column, say 110. Each independent selection contains a column isolated by some generator. Indeed this is immediate for one or two columns. For three with both 111 and 110 selected, a third column 001 would be dependent and either other unit leaves the third row single. With just one nonsingleton column, some row is also single. Thus the step test applies.

Take d to be shortest distance in this union. Using the returns toward x or toward y, and trimming any common portion, gives
$$
                       d\le(|A_1|+|A_2|)/2\le36.5 .
$$
Neither terminal lies on the other terminal's return. Suppose first that neither belongs to $A_3$. Use opposite ends for the two terminal paths and join by $A_3$. These are simple after cancelling any repeated initial edge at x. There are two choices, only one of which can require trimming unless all three returns use the same initial edge. If all three use it both choices require trimming. In every case the mean length is at least
$$
                  d+33-w-2s\ge d+22.5.
$$
Here $w\ge2.5$. Formula (1) now gives at most $-20.4$, hence at most $-21$.

If the first terminal belongs to $A_3$, it is at the far end of the shared initial edge of $A_1,A_3$. Write t for the distance along $A_2$ from y to the second terminal. Then $d\le s+w+t$. From the first terminal follow $A_3$ toward y and then this segment of $A_2$. Its length is at least $33-w-s+t\ge d+20$. The second terminal case is symmetric. This proves the claim.

## Intersections of distinct clean families

Two distinct clean families with at least three classes each have at most one high in common. Their ordinary vertices are disjoint by the degree bound. If two distinct shared highs occur in one class, choose consecutive shared highs on a short pair cycle of that class at distance at most 19.5 along it. Close that segment by a shortest path in the other family. This path has length at most 36.5 by the preceding proof. The closure is simple, uses edges of both families and has length below 64, impossible by cleanliness.

Otherwise, take two shared highs. In the second family choose the two short cycles through its common edge and the respective highs as above. Their union contains no other shared high. Use the two same-end joins there. The shorter has length $d'\le36.5$ and its own score is at most $0.4d'+1<16$ by (1). In the first family use just the general score at most $-17$. This also covers a high belonging to more than one class. All lifts with the second family's shorter path are simple since the two-cycle union in that family contains only the chosen two shared highs. Subtracting two for the repeated high terminals, we obtain score below three in one common gap, a contradiction.

The same single-intersection conclusion holds against any disjoint earlier or isolated piece in which two highs always lie on a common cycle of mass below 40. Use just the first argument above with the short segment in that piece. A potential use of this lemma is with [DEGREE_STAR](../bridge25_unbounded/DEGREE_STAR.md) at spoke cost $-9$ on highs with an exterior incidence, zero on the other highs, and discount nine at ordinary exits. The rank and total payments still require separate checks.
