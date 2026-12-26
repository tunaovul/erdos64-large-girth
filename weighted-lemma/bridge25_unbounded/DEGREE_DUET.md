# Two 16-classes sharing a high-seven edge

**Proposed proof, pending review.** Use the heavy assumptions of DEGREE_PRICE, the prices of ISLANDS and the simultaneous rule of DEGREE_STAR. In this note we pay the original openings of any two earlier classes sharing a high-seven edge, and **one further opening in each**. By DEGREE_ONEHIT this covers all their 32-contacts for arbitrary high counts.

## The region

By FREEEARLY the two classes form a disjoint pair with respect to shared incidences. Their only common edge is $X*$ with $X$ high and $*$ a cubic seven. There is no other common vertex. For each class let $k_i\ge1$ be the number of its two-ordinary arms on high poles. Both classes have an extra arm containing an internal high. Every three-high circle on the extra arm has its only defect at $*$. The two circle turns at $*$ have lower end three. The third turn there has lower end four. Every ordinary position in the pair is a seven.

Take the union as one star region. First retain just one two-ordinary arm per class. Each resulting circle is of the following form, listing its path from $X$ to $*$ complementary to the shared edge. In the second class replace $abc,YZ$ by $def,PQ$ respectively.
$$
        XabYcZ*,\qquad XaYbcZ*,\qquad XaYbZc* .
$$
For either of the first two shapes there can be further copies of the two-ordinary arm with disjoint interiors between the same highs. For the third shape there is no such copy since a two-high cycle would then contain the shared edge. This exhausts the possibilities. Indeed the intervening gaps from high to high on a three-high circle contain $2,1,1$ ordinary vertices in some order. All the indicated ordinary positions on further copies also take lower-four circle turns.

Every ordinary location except $*$ has at most one outside incidence, and $*$ has none. At a genuine ordinary exit the lower end on either exterior turn is three. A simple cycle using an edge of the region and an edge outside it must have scale at least 32. A triangle cannot touch the region, by DEGREE_PRICE. A 16-cycle meeting it along an edge would belong to one of these complete classes, or be a further earlier class sharing an incidence, impossible by FREEEARLY.

## Star costs

If the first path is of the first shape, distinguish $Z$. Otherwise if the second path is of the first shape, distinguish $Q$. In all other cases distinguish $X$. In the first two cases that high has only two incidences in the region. In the last case $X$ has just three there. Give the distinguished high spoke cost $-10$, all other spokes cost zero. Thus the one negatively priced spoke is nonzero by DEGREE_STAR. Give every ordinary exit discount two when $k_1=k_2=1$, and three otherwise.

For every pair of terminals the following two checks suffice.

1. Using all simple local paths, $\Phi=1-2\min A+\max B$ dominates the sum of the discounts, counting ten at the distinguished high. In particular all high-to-high passages have score at most one.
2. In increasing order of the possible upper sums there is no gap greater than 38.

For the latter check, the lower bound on upper sums $B\ge8P/5$ for a cycle of scale $P$ gives a separation greater than $6P/5$ between upper sums from different gaps. Thus when all lifts have scale at least 32, varying local paths with the fixed exterior keeps all choices in one gap. This suffices to use the two extrema.

In these checks one and two copies per arm suffice. Retain the copies containing specified terminals and fill up to two arbitrarily at each multiplicity of at least two. These restricted routes still give actual choices at those terminals. [The path check](degree_duet_check.py) lists every simple path in the resulting layouts. It treats all unshared ordinary terminals as exits, including hypothetical ones. On a path it uses the actual lower-three defect at $*$ exactly when the shared edge occurs. Reproduce with

    python3 -I degree_duet_check.py 1
    python3 -I degree_duet_check.py -1

The [forward](degree_duet_1.log) and [reverse](degree_duet_-1.log) traversals give 25 layouts and 1,851 terminal pairs each. The largest upper gap is 23. Increasing every required sum by two gives 16 failures.

## Meeting other regions

Every two highs here have a path of $U$-length at most four. For two on a common wing this is at most two around its original circle. Otherwise use the outer circle of length seven. A further copy of an arm adds no high.

A different early region cannot share two highs with this region. Indeed if two shared highs lie on one wing of either region, use a path of length at most two between them on its circle. Take consecutive common highs along that path so there are no other common vertices internally. Close within the other region by a path of length at most four. This contradicts the scale bound at the region, since the resulting length is at most six. This also covers every other early piece whose high pairs have distance at most two, including a cut-pair circle, an ordinary-ended theta or a whole unshared bundle. If both regions are pairs from this note and no wing has two shared highs, there can only be two shared highs. Any path on one region joins simply with any path on the other between these ends. The preceding independent comparisons give score at most $1+1-2=0$ after removal of the duplicated high units. This is impossible. Thus the simultaneous high-contact condition holds.

## Resources

Let $n=k_1+k_2-2$ count additional copies. The rank loss of the star is $2+n$. It uses $11+2n$ high incidences and $7+2n$ ordinary positions. Of the original seven ordinary positions at least five are cubic. Indeed $*$ is cubic, and each wing has at least two other cubic positions. A sole ordinary position between highs is cubic by H3, and a two-ordinary gap has at least one cubic position by the same deletion. In the third shape the two sole positions already suffice. Thus we have at least four ordinary exits besides $*$. Every added copy has at least one more exit. These counts more than pay the rank using one quarter per high incidence and one half per cubic as in DEGREE_JOINT.

For the initial two wings the signed gain is at least
$$
               5-1-7+10+2\cdot4=15.
$$
The original high and cubic payments and this gain give
$$
       11\cdot5.642325+5\cdot1.4923+15\cdot3.9384>128 ,
$$
paying for the two original and the two further openings. This does not use any mass loss or subtract from the combined nonnegative baseline of any other row.

Each additional copy has $m=1$ or 2 exits. Its old ordinary term is $2-2m$ and each exit gets three, so its additional gain is at least $2+m$. Open its middle edge, losing $8-3m$ at its two positions. Together with the two added high incidences this gives at least
$$
 2\cdot5.642325+1.4923m+3.9384(2+m)+2(8-3m)-0.1236(2-m)>32.
$$
The losses of additional copies are disjoint. Thus all prices are available simultaneously. This argument covers pairs with only one class having a further copy too. No other signed operation inside the union is performed.
