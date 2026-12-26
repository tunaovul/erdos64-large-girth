# Allowing two costly crossing pairings and larger cuts

Proposed strengthening of [STARCOST](STARCOST.md). Work with disjoint circles in the small support, using k≥32 for every exterior lift and no units or highs. The previous applications of STARCOST can be combined with the present rule.

## 1. The crossing test

Use the two consecutive groups and a nonnegative integral joining cost J. Denote the actual signed incidence at exit i by Y_i, a half-odd-integer for S. The same rule applies with integer incidences for S_int. For a pair of distinct exits write

    a_ij = minimum lower end,   b_ij = maximum upper end,
    w_ij = 2a_ij−b_ij

over the two passages. Require Y_i+Y_j≥w_ij in a group and Y_i+Y_j+J≥w_ij across groups. For two distinct exits in each group denote their four-incidence total by D. The three pairings give sums W of the two w values. The within-group pairing has W_0≤D. The other two are crossing pairings, in the sense of going from one group to the other. Test each of these two pairings with W>D+3 as follows.

1. Require either that the other crossing pairing has W'≤D, or that W_0≤D−20.
2. Put c=W−D−3 and impose the strong-cut test of §2 below.

Larger upper bounds for any W, W' and W_0 can be used throughout. In particular a cut may be retained even when its true c is smaller. The word crossing describes the groups. The two crossing pairings have different interlacing on the original circle.

Here is the proof of sufficiency of the first rule. Project a simple circuit by forgetting joining edges, with costs as in [SPLITNINE](SPLITNINE.md), using w for every single visit and D for every double. Split at a double visit, producing two crossing singles there. A cost increase of at most three suffices by induction since every other separated visit produces the within-group pair, of total cost at most the previous D. We may thus suppose every split has W>D+3. If two double visits alternate, splitting at either one also separates the other. The increase at the first is at most 23 by the test below, including for previous cuts. Consequently if either visit has W_0≤D−20 we can split at the other and apply induction. Otherwise the exchange of the two arrivals and the two departures in SPLITNINE gives two new trails and replaces both pairings by the other crossing pairings. Neither sum increases. This again suffices. The earlier cuts in STARCOST already have the latter exchange property at a bad visit. In particular at the old pentagon an exchange from two distance-two passages must use an adjacent pair.

This leaves only nonalternating visits. Split all of them to obtain the tree of separated circuits, with one edge per cut, as in SPLITNINE. At each edge the new single passages are the two pairs in the corresponding crossing pairing.

## 2. Drop tests

At a tree edge reconnect the two separated circuits through two disjoint paths in the original circle. At least the within-group connection works, using the arcs inside each group. If the two separated pairs interlace, both noninterlacing pairings of their endpoints reconnect the circuits. Minimize the total lower cost among the available reconnections, and maximize the total upper cost, independently. Write l for the drop from the sum of the two separated a values to the former and g for the drop from the sum of the two separated b values to the latter. We can use a smaller l and larger g. These comparisons hold on any star in the tree, exactly as in STARCOST. In particular both ways of joining adjacent circuits work independently at each edge. Each reconnection uses disjoint arcs, and changing between the two choices changes upper sums by at most the whole circle cost below 64. The exterior edges in the lifts guarantee k≥32, so no window jump is possible.

Use the following test with integers c,l,g.

    1 ≤ c ≤ 20,        2l ≥ c+2,       g ≤ 64,
    c+g ≤ 65 or l ≥ 20+ceil(c/2).                               (1)

The previous cuts of STARCOST are included. They have c=1 or 9, l≥2 or 10 respectively and g≤40. Larger c, smaller l and larger g may always be used if the test still passes.

## 3. Removing unequal scales

At a separated node v write A=2k+d and B=4k−s as before, with d,s positive integers. Its payment is p=2A−B=2d+s. In addition to the window comparisons we have

    3A/2 ≤ B,       3k+3d/2 ≤ B < 4k,       A < 8k/3.          (2)

Indeed the upper sum on the lift minimizing a dominates three halves of its lower sum, and the upper sum B maximizes independently. This applies to rows 3,7,8,15 at every allowed turn. It also gives B≥3A/2 on each recombination, where the separate extremizers exist. The desired bound is

    Σ_nodes (p−3) ≥ Σ_edges c.                                   (3)

For a neighbour at smaller scale h<k, the actual upper increment under reconnection is at least B_h−g≥3h+2−64≥34. These increments together cannot reach s. If a first addition reached s, then before it the upper sum was below 4k, hence the lower sum below 8k/3 by the three-halves comparison. The last lower increment is below 8h/3≤4k/3 since the lower drop is positive. This contradicts the lift window when the upper sum reaches 4k. Thus s−1 pays all smaller edges with at least 14 to spare per edge, since c≤20.

## 4. Equal scales

Charge each unequal-scale edge to its larger endpoint. Every node retains payment e≥2d−2, plus at least 14 per smaller neighbour. It suffices to prove (3) separately in each remaining equal-scale tree using these payments. Suppose a minimal counterexample subtree remains. For any adjacent v,u, the recombined upper sum is at least 2(3k+2)−64≥4k. Thus its lower sum exceeds 4k, so

    d_v+d_u ≥ l+1,       e_v+e_u ≥ 2l−2 ≥ c.

This excludes the two-node tree. Take a leaf v, its neighbour u and any further neighbour w of u. By minimality e_v<c for c on vu. In particular d_v≤ceil(c/2) and v has at most one smaller neighbour outside the subtree. Hence s_v≤c+20, using s_v−1≤p_v−3 and restoring at most 20 for that neighbour.

Recombine u,w first. The preceding pair argument gives lower sum at least 4k+1, thus upper sum at least 6k+3/2. Reconnect v as well. The triple lower sum is below 8k by (2) and positivity of both lower drops. Therefore its upper sum is below 8k too. By additivity of the increments on a star,

    6k+3/2 + 4k−s_v−g < 8k,        s_v+g > 2k+3/2,

where g is the bound on vu. At k≥64 this is impossible since s_v+g≤20+20+64. At k=32 the leaf has no smaller neighbour, so s_v≤c. The first alternative of (1) is impossible. But d_u≤20 by (2), hence l≤d_v+d_u−1≤19+ceil(c/2), ruling out the other alternative.

This proves (3) on all remaining trees. The induction of §1 and the simultaneous signed split rule follow.
