# Clean contacts of circles and thetas in the 32 band

Proposed proof, 25 December 2026. Use [COMMON](COMMON.md) and the payments (3) of [DEGREE_PRICE](../bridge25_unbounded/DEGREE_PRICE.md), with the original graph used for cleanliness. Assume at least two highs and all other rows heavy.

**Claim.** Every clean family consisting of at least two classes, each a circle or a theta, pays strictly more than $32R+3/4$ for R deletions meeting all its 32-cycles. This holds simultaneously with [CLASS](CLASS.md) and requires no bound on the number of classes, on the high degrees or on D.

## 1. Deleting edges

Choose a common edge e. Delete it and one edge on the unique pair cycle avoiding e in each theta. This costs $R=1+$ the number of thetas. In a theta call the arm containing e the marked arm and the other two arms the free arms. Write o for seven or eight, f for fifteen, h for high. An incidence below means one at a high.

The available prices include $p=81/16$ per distinct incidence and twice the mass lost. Deleting e incident with a high provides one extra unit of price from the mass loss. Indeed high mass starts at half the degree and finishes at most half the surviving degree. This is simultaneous with all other payments using at most one half per deleted high incidence for mass loss. The extra price is separate from p.

We may claim **one** further p at a high used by precisely three incidences of the last two classes considered below. At degree four the fourth incidence cannot be in any other family or earlier class. A cycle through it must use a second incidence. It can be in an additional class of this family, for which we reserve it below. At degree $d\ge5$ the proportional excess $159\cdot3(d-4)/(16d)$ covers p. This allocation is compatible with the degree charges of CLASS. In particular a degree-five or degree-six pole of a four-arm bundle drawing all the excess cannot have three other incidences available. For a three-incidence pole only the proportional excess is needed at degree at least five.

## 2. Reduction to two classes

Each contact path on any two intersecting pair cycles has original mass length at most $13/2$, by upper lengths at most 39 in that metric and sum length at least 65. Hence it has at most two edges, each costing at least $5/2$. If the two classes meet in more than just e, every further common edge must be adjacent to e. Indeed take a pair cycle through that edge and e in each class by DEGREE_CLASS. They have a common path containing both.

If there are at least three classes, choose an ordinary endpoint of e. At most two other edges are available there. Two classes admit pair cycles sharing e and a second edge at that endpoint. The sum of those cycles is simple by DEGREE_CLASS. Neither cycle has U length nine, since then the contact would have U length at least two, leaving at most thirteen on the sum and far too few highs. Thus both lengths are at most eight. The contact has U length at least one. At U length fourteen the sum needs nine highs, and at thirteen it needs thirteen. Below thirteen is impossible. In the first case the common path of U length one must be h-o-h or o-h-o. Thus at least two highs counted with multiplicity are lost in taking the sum. In either case one of the two cycles has at least six highs.

Set aside its class. Its indicated cycle supplies at least twelve incidences. At most three of its edges are shared with any remaining class, namely e and its two adjacent edges on that cycle. Thus it gives at least nine new incidences when added back, enough to reserve one as in §1 and pay $8p>32$ for its possible additional deletion. Repeat down to two classes, paying in reverse order. Only the last two classes use any ordinary payments. Further deletions cannot decrease mass loss there.

## 3. The minimum high count through e

In a theta the pair cycles have U lengths seven or eight by CLASS §1. Let $T$ be the smaller number of highs on the two cycles containing e, $b$ the number of high poles, and $r_1,r_2$ the internal high counts of the free arms. The theta supplies exactly
$$
                     2T+g,\qquad g=b+2\max(r_1,r_2)
$$
incidences. On a circle use its high count for T and zero for g.

In every theta $g\ge2$. For two ordinary poles, otherwise the free cycle would have no high. For one high pole and two free arms without internal highs, the free cycle has just one high, hence U length eight, no fifteen, and ordinary pole o. The two free internal U lengths differ by at most one by pairing with the marked arm. They are three and four. Thus the marked internal length is three, the pair with the shorter arm has U length seven and requires five highs. The marked arm can contain at most three internal highs by independence and its high pole. This is impossible.

For $g=2,3$ the free cycle has $t=b+r_1+r_2$ between one and three, hence U length eight. It has $2f\le t-1$ with f now denoting its fifteen count. The upper bound gives $\#8+f\le7-t$, so there are at least $1+t-f\ge2$ sevens. **At least 3.5** in price is available on this cycle when its ordinary vertices are unshared. If it has no ports use the cubic seven terms. A port can be touched by the free deletion and supplies at least eight from the loss and, if soft, its extra price. A cubic fifteen also suffices.

## 4. Larger overlaps and nines

Two circles cost one deletion, already paid by COMMON. Otherwise the cost for the last two classes is at most three deletions. When their intersection extends past e, take cycles through e and another common edge. Section 2 gives at least eighteen distinct incidences on the sum plus two on the common path when its U length is one. For a longer contact the sum alone gives at least 26. Either way $20p>96.75$ suffices.

Thus the intersection is precisely e. If one cycle is a nine, its class is a circle, e joins two sevens, and the other class is a theta with $T\ge5$ by COMMON. Both shared vertices are cubic and internal to the marked arm of that theta. Otherwise the second incidence of the circle at a pole would also belong to the theta. For $g\ge3$ the thirteen incidences suffice. For $g=2$ add 3.5 for the shared sevens and 3.5 for the free cycle to $12p$, exceeding 64.75.

If neither cycle is a nine and e has U length at least one, the sum of the two minimizing cycles needs at least nine highs. For one theta this is enough. For two, $2(T_1+T_2)+g_1+g_2-1\ge21$ incidences suffice even subtracting one for e. The only remaining case is a single shared h-o edge.

## 5. The h-o edge

Put $T=T_1+T_2$ and $G=g_1+g_2$. The sum of the minimizing cycles has U length at most fifteen and $T-1$ highs, so $T\ge6$. There are $2T+G-1$ incidences. With just one theta the minimum is thirteen, paying more than 64.75. Suppose both are thetas. Their free cycles have no ordinary vertices in common. Including the high mass loss gives
$$
                  (2T+G-1)p+1.                                      \tag{1}
$$
This is sufficient for $2T+G\ge20$.

For use below, if G is even and both g values are even, we can obtain the additional p of §1. Indeed if the shared high is a pole in either class with even g it has a second high pole, which is unshared and uses three incidences. Otherwise the shared high itself uses exactly three distinct incidences in the two classes.

For $T\ge7$ only $T=7,G=4,5$ remain. At four, add p and twice 3.5 to (1), giving $18p+8>96.75$. At five add twice 3.5, again giving $18p+8$.

Suppose $T=6$. Here are sharper estimates.

* No theta has $g=3$. Such a theta has one high pole. Its free cycle has at most three highs and U length eight. Pair either through-e cycle with a minimizing cycle of the partner. Together they have at most seven highs before taking the sum. Thus both through-e cycles have U length eight, since otherwise the sum of U length at most fourteen needs nine highs. A fifteen at the ordinary pole would force $t=3$ on the free cycle by $2f\le t-1$. Both free arms then contain one internal high, and both through-e cycles minimize. The sum with the partner has exactly five highs and U length fifteen. Its lower bound 65 requires equality in $a\le4U+t$, so cannot contain a fifteen, a contradiction. For pole type o the three U lengths eight are impossible since their total has odd parity by counting the poles three times and internal vertices twice.
* Every theta with $g=2$ supplies **at least 7.5** on the free cycle. As above, both through-e cycles have U length eight. Each minimizing one, when added to its partner, requires all turns on the sum to attain their full $4U+t$ bound. The free cycle has no fifteen because $t\le2$ there. If it has a port, use the price eight as in §3. Otherwise each internal ordinary vertex with lower turn four on its free arm admits at least one incident arm-edge deletion causing a unit of loss. A seven with this turn admits both. Count one mark per such loss.
    * With two high poles the free arms have no internal high and each has four o. Both through-e cycles minimize. The eight internal turns are at four, and at least three vertices are sevens. Hence there are at least eleven marks on ten edges. Some edge gives two units of loss, so the price is at least $3\cdot1.75+4$.
    * With two ordinary poles the free arms have internal U lengths three each. Neither pole is shared since the common ordinary endpoint of e cannot be a pole in a single-edge intersection. If both free arms contain a high then both through-e cycles minimize. Both poles must give two turns of value four, forcing eights with defective turns on the free cycle. Two such defects are impossible with only two highs. Thus just one arm has a high. The free cycle has a single high and every turn on it is at four. Both poles are eights with a defective turn between the marked arm and the free arm containing a high. On the other free arm each of the three interior vertices supplies a mark. Each pole supplies another since deleting the incident edge on this arm leaves its defective turn. This gives five marks on four edges. The two sevens guaranteed by §3 and the loss give $2\cdot1.75+4=7.5$.

At $G=4$ add p and 15 to (1), reaching exactly 97. Five is excluded. At six both g values are even and one is two, so add p and 7.5 to obtain $18p+8.5>96.75$. At seven again one is two and the extra 7.5 suffices. Larger values were covered by (1).

This proves the claim. It leaves clean contacts involving ranks at least three and contacts with original cycles outside the family. No high bound for unit or three rows follows from this argument.
