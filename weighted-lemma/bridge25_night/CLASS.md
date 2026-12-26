# One entire 32-class without outside edge contacts

Proposed proof, 25 December 2026. In the case of at least two highs and all other rows heavy, use the openings through 16 and prices in [DEGREE_PRICE](../bridge25_unbounded/DEGREE_PRICE.md). On the remaining graph take the scale-32 classes of [DEGREE_CLASS](../bridge25_unbounded/DEGREE_CLASS.md). Say a class is isolated when every original cycle of scale at most 32 containing any of its edges lies inside the class. This condition still allows arbitrary high contacts without common edges.

**Claim.** Some remaining scale-32 class is not isolated. Equivalently, one must consider an outside edge contact. All intersections *within* a single isolated class are allowed, for every D and with no bound on the class size.

Here are the inputs to this proof in order.

* [ISOLATED](ISOLATED.md) and [BALANCED](BALANCED.md) pay for single circles.
* [THETA](THETA.md) and [BUNDLE](BUNDLE.md) pay for all parallel-arm bundles.
* [CENTRES](CENTRES.md) pays for two-tree classes with two high centres and branches of two labels at ordinary neighbours.

We prove the remaining cases and show that these categories suffice. No higher-band contact extension or change of prices is assumed.

## 1. Four chosen labels

Use the normalized two-tree representation, with $k$ links carrying the labels. A branch point of a side tree here counts link directions as well. Absorb all private twigs into the links. Distances in the original graph are measured in U, using on each edge the mean of the endpoint weights $0,1,2$ at highs, sevens or eights, and fifteens respectively. Thus each edge costs at least $1/2$.

Every pair cycle has U length seven or eight when $k\ge3$. For clarity, a nine would have no high, no eight and no fifteen by its upper bound 63. In the theta obtained with any third label, the two poles would be sevens. The sum of the three cycle lengths in U is then even by counting twice each internal vertex and three times each pole. If two cycles are nines, the entire theta has no high and no fifteen, hence all three are nines, a contradiction. With just one nine a seven must occur by parity. It needs five highs, all on the remaining arm, whose interior U length is at most $(7+8-9-2)/2=2$. Independence permits at most three highs there. This proves the assertion. In particular the incidence types of the other vertices on a link play no role in this step.

Suppose $k\ge4$. In a selection of four labels, truncate each side tree to its four labelled directions, retaining their actual paths. Each side has either a single branch point with four directions, or two branch points joined by a path separating two directions from two. This follows by the degree sum on a tree with four leaves, using a formal leaf at each selected link end. In the latter case say the tree has a split, and let its length be that of the path between the two branch points. The pendant paths to the four labels may have zero length.

For the three pairings into pairs of labels, sum the lengths of the two pair cycles. Each sum lies in $[14,16]$. All three sums contain the same contributions from the four links and all pendant paths. A split of length $\alpha$ contributes zero in its own pairing and $2\alpha$ in each other pairing. Hence every split has length at most one. Indeed one pairing crosses all splits and one misses the specified split. The bound also applies to the distance between **any** two distinct branch points on a side. Choose two directions away from the connecting path at each of them and take one label per direction.

When the two sides have distinct splits of lengths $\alpha,\beta$, the four links close to a single cycle by their disjoint half-tree connections, pairing the labels differently on the two sides. Its U length is the common contribution of the links and pendant paths. This is the largest pairing sum minus $2\alpha+2\beta$.

## 2. No pair of high branch points on one side

Two distinct high branch points on a side would be at distance one, joined through a single seven or eight by high independence and the distance bound. We show more generally that a split of length one cannot have even one endpoint of U weight zero or two.

For a split of length one with pairing $12,34$, the two pair cycles in that pairing have U lengths seven and both cycles in any pairing crossing all available splits have lengths eight. If the other side is unsplit this accounts for all four cross pairs. With different splits it accounts for two of the four cross pairs. Indeed the difference between a sum crossing both splits and the $12,34$ sum is at least two. There is no room for a second split of the same pairing.

* If the other side is unsplit, its branch point is a high by the four directions. Write $l_i$ for the length from the branch point at label i on the first side, through its pendant path and link, to that high. Then $l_1+l_2=l_3+l_4=7$ while $l_i+l_j+1=8$ for every cross pair. All $l_i=7/2$. A path between endpoints both of even U weight has integral length. Thus both endpoints of the first split must have U weight one.
* If the other side has a different split, the four-link cycle has U length $14-2\beta$, either twelve or thirteen. Twelve is impossible. At thirteen the cycle must alternate between thirteen highs and thirteen ordinary vertices of U weight one. Indeed at U above nine the upper sum is at least 70 and the lower sum is at most $4U+t$ with $t\le U$ highs. H1 requires lower sum at least 65. Equality of the high count with U now forces alternation, excluding fifteens. In particular no split endpoint is a fifteen. The second split has length one half, a high-ordinary edge. If the first split had a high endpoint, its other endpoint would also be high, joined through a single ordinary vertex of U weight one. All edges of both splits would then alternate as well. The four-link cycle and the two splits contain every pair cycle on the four labels. Hence a pair of U length eight would have eight highs and upper sum at least 64, impossible.

Thus any two high branch points on the same side are excluded. A fifteen cannot participate in a split either, since its only possible positive distance at most one to a different branch point is a single edge to a high. A single unsplit branch point cannot be a fifteen by degree.

## 3. Exhausting the shapes

If a side has a high branch point, all other branch points on it are adjacent ordinary neighbours of U weight one. The only possible distance is one half, since one is ruled out above. Each such ordinary branch point has degree three in the class and carries exactly two links. This is a side of the form in CENTRES. An unsplit side is included. With two such sides the cited result applies.

If a side has no high branch point then its branch points all have U weight one. Any two are at distance exactly one. There are at least two because $k\ge4$. If there were three, the median of their three tree paths would be a further branch point at distance one half from each, necessarily a high. Thus there are just two branch points on this side and exactly four labels. The two branch points are joined by either an ordinary-ordinary edge or a two-edge path through a high of degree two in the class. They give a split of length one.

In the case of a different split on the other side, the alternating four-link cycle of §2 uses at least 26 high incidences. With the other side unsplit, the two U-seven cycles of that split meet only in the other side's high. They have disjoint edges and at least five highs each. Thus in either case twenty high incidences are available from the class. They pay at least $20\cdot81/16=101.25>96.75$. Deleting edges of three different links leaves just two trees and one link and so suffices.

## 4. Conclusion and scope

For two labels the class is just one circle. An isolated class of two labels is isolated in the sense of ISOLATED. For three it is a theta, and for four or more the preceding analysis applies. Isolated classes are disjoint in ordinary vertices by the degree condition, and in high incidences by isolation. Distinct classes cannot share an entire pair cycle. The only excess-degree allocations are those explicitly budgeted at centres or poles in the inputs above. The additional four-label cases of §3 use none.

If every class were isolated, these openings would hit every surviving scale-32 cycle, at price strictly above $32R_{32}+3/4$ if nonempty. Equation (3) of DEGREE_PRICE gives a contradiction since its constant is at least $-3/4$. The zero case is already excluded there. Thus there is a cycle of the class sharing an edge with a different original cycle of scale at most 32 which also has an edge outside the class. In particular, if there were no earlier cycles at all, distinct 32-classes would have to share an edge.

Classes meeting earlier bands and different classes with positive contact are not disposed of by this argument. Nor does it address instances with an ordinary row of weight one or three.
