# Circle payments in the presence of destroyed 32-cycles

Proposed, 26 December 2026. Use the assumptions of [PROJECT](PROJECT.md) and [SINGLE](SINGLE.md). Among final 32-classes in the graph after [DEGREE_ALL16](../bridge25_unbounded/DEGREE_ALL16.md), pay every family consisting of a single circle, whether or not its edges lie on other original 32-cycles. We give the local proof under the simultaneous star hypotheses, including at most one common high with each other selected star. Use the triangle pricing in [DEGREE_TRI32](../bridge25_unbounded/DEGREE_TRI32.md) in case of triangle edges.

At three or more highs use the direct price in ISLANDS. Otherwise the circle avoids all early edges by the two reductions above. Retain the two-high direct payments of ISLANDS, which use no signed comparison. This leaves circles with at most one high and one special two-high case. At an ordinary exit we write c for the discount and for a high use zero unless otherwise specified. The passage bound is $2\min a-\max b\le1-c_i-c_j$ including the terminals, with any XOR discounts also subtracted on the right. Use the orders, projections and block credits of SINGLE.

By PROJECT, if no arc is bad we can make all the ordinary choices of [ISOLATED](ISOLATED.md) used in ISLANDS. Indeed changing arcs with any fixed simple exterior preserves the gap, including when both alternatives are scale 32. If a bad edge exists use both arcs for all terminal pairs **except** its endpoints. For that pair we always use the edge directly, independently of the exterior. The one-high argument will also use a fixed path P off the circle which realizes the bad arc in H.

## Zero highs

The nine sevens have $m\ge3$ exits with at most $F=3$ lower-three circle turns. Indeed four consecutive ports could be removed at weight loss 28, reducing deficiency by two and violating H3, so there are at least three exits. In the presence of a bad edge its endpoints i,j are both exits. Start from the ISOLATED discounts, three at hard turns and one at soft turns. Decrease the linear discounts at i,j each by two and add a discount two on their XOR. For other pairs the rule is unchanged. At i,j the direct score is at most $2-2r$ with r hard endpoints, and their joint new discount is $-2+2r$, sufficient. If their XOR is zero use the block credit two as there is another nonbridge exit. Thus the signed gain is at least
$$
                       8+m-2F-2\ \ge\ m .
$$
A cubic seven pays 1.70, so $m\ge6$ suffices directly. For five use also one port opening, and at three or four open at two adjacent ports which exist by the count. Hard ports yield at least $4(1.96)$ each in loss, and the soft bonus covers any shortfall. At the worst count this gives $3g+3(1.70)+8(1.96)>32$ for $g=3.9384$.

## Two highs

The only signed case in ISLANDS has high positions before 1 and 4, with sevens at the ports 2,5,7 and the other five positions cubic eights. The discount two may be given to exit 1 or, by reflection reversing each of the two arcs and exchanging the highs, to exit 3. Pick one not incident with the bad edge. That edge joins a high to a cubic eight. Its direct score is at most one as required. The other comparisons and total price are unchanged.

## One high and a bad edge

Number positions from 0 through 8 as in ISOLATED with the high at 0 and the bad edge from 0 to 1. Let P be a fixed exterior path realizing the gap change. At position 1 there is an exit. The edge has score at most one. If 5 is a port give exit 1 zero discount. If both opposite exits 1 and 5 exist, give linear discounts $-2,+2$ and discount two on their XOR. This XOR is nonzero since the short closure of P uses exit 1 without exit 5. Its projection survives by the usual star and pocket rules. Thus 1 alone has discount zero, 5 alone four, and their joint discount is zero. The gain from this pair is at least zero if both exist and at least $-1$ otherwise, with any port contribution counted separately.

On the other three opposite pairs keep the ISOLATED test. Call a pair active if it has exactly one exit or has two with nonzero XOR. It gives gain at least three in addition to any port contribution. A pair of two ports gives just their contributions. A pair with two exits and zero XOR gives at least zero by block repayment. The nonzero spoke at the high provides the extra incidence required there. No individual discount has increased in these tests. The arc to be used directly is only needed for position 1 and the high. Every port contributes at least 2.44 in payment including its old signed term, since all turns are hard. Each seven among the eight positions pays at least 1.49 above this port bound or above zero at a cubic position.

### Two or more zero pairs

Here zero pairs mean pairs with two exits and zero XOR. By projection and nonzero preservation the XOR vanishes also in H. After deleting the circle edges these two terminals therefore form an isolated group, with no path from either to any other terminal. Indeed a path to another terminal could be stopped at first entry and closed around the circle to distinguish their exits. They are connected to one another by bridgelessness. Thus different zero pairs have disjoint exterior components, also disjoint from P and the high.

At most one of these pairs can have any exterior path giving scale 32 on an arc closure. The two arcs each have U length four. A scale-32 closure forces both closures to have scale 32 since the U lengths agree. A nine is impossible as one route uses the high. Thus the exterior length is three or four. For two such pairs the terminals interlace. If the spacing is two modulo four, the intervening disjoint arcs of length two each close the two exterior paths to length ten through twelve, impossible. If the spacing is one or three modulo four, the two choices of intervening arcs give lengths $s+2,s+6$ where s is the sum of the exterior lengths. At $s=6$ or eight one is forbidden. At seven the nine would have no high and the thirteen would have to alternate, impossible since both use both exterior paths.

Choose one zero pair whose closures all have scale at least 64. In a lifted cycle through it allow one more upper path, replacing the bad edge on the arc containing it by P. This detour is simple by the separation above. Its added upper cost is at least $52-9=43$ as the short closure of P has upper sum at least $8\cdot32/5$ and its two ends cost at most nine. The increase is at most 63. The higher scale hence stays in the same gap. Even allowing the original other arc to be better at the top by eight (both arcs have five ordinary vertices and differ by at most one high), this allows an additional linear discount of six on one of the paired exits. Every cycle using that exit uses the pair. It gives another six units of gain.

The insertion is simultaneous by the separation argument at the end of [DEGREE_SINGLETON](../bridge25_unbounded/DEGREE_SINGLETON.md). All other operations are connected off this circle. The resolved exterior at the pair lies wholly in its component. For two sites needing insertions, each entire second region lies on the exterior side of the first. Consequently their reserved components are disjoint. Make the ordinary local choices and switches before adding any of the fixed paths to the maximum-upper lift. These paths require no charges or choices from the other regions.

### Payment

Two high incidences give 11.28. At least two ordinary positions are sevens. With two active pairs or the extra insertion, gain at least five gives $11.28+5g+2(1.49)>32$. Otherwise there is at most one zero pair and at most one active pair among the three other pairs. Write b for the indicator of 5 being a port. With one active pair there are at least $2+b$ ports. Opening at a port gives at least
$$
        11.28+(3-b)g+(2+b)2.44+4(1.96)>32 .
$$
Without an active pair there are at least $4+b$ ports. If any two are adjacent, take their edge, obtaining at least $11.28-bg+(4+b)2.44+8(1.96)>32$. Otherwise exactly four are ports and $b=0$. Since 1 is an exit, nonadjacency forces ports 2,4,6,8. Delete the edge from 8 to the high, also getting one unit of price for the high incidence. Thus
$$
            11.28+4(2.44)+2(1.49)+4(1.96)+1>32.
$$
These estimates use the same rank and block hypotheses as SINGLE. No payment from any destroyed 32-cycle has been taken.
