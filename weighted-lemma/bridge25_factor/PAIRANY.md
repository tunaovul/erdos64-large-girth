# Two upper classes with a common exterior edge

Proposed proof with finite checks, 26 December 2026. Assume no unit or high in H, with the notation of [THIRDPRICE](THIRDPRICE.md) and [PAIRRINGS](PAIRRINGS.md). Use the same inputs, including [MIXEDONE](MIXEDONE.md), [MIXEDCIRCLE](MIXEDCIRCLE.md), [THIRDROUTE](THIRDROUTE.md) and [MASS16](../bridge25_light/MASS16.md).

**Claim.** Let a component L of F have two upper classes X,Y sharing an edge outside U. It can be paid for every D and all ranks and attachments, simultaneously with the preceding cases. In combination with [DISJOINT](DISJOINT.md) this leaves just two upper classes using a single common region. Their terminal sets there are disjoint. A choice of region tree realizes their meeting, which need not occur for every opening.

When both are circles apply PAIRRINGS. Otherwise we use a common edge oriented from a leaf of the shared tree, a modified estimate for the incidences, and payment for one further cut in each noncircular class.

## 1. The common tree and the frames

Use the ordinary mass expansion and choose region trees. The two classes meet in a tree of diameter at most four by W16. Keep their common exterior edges, projecting back the fifteens and collapsing any shared region to a point. They form a nonempty tree. Indeed a common region must be a pentagon entered by a single common exterior edge, by THIRDPRICE §3 and MASS16 §2. It has no common exterior continuation. A shared ordinary vertex is on a common edge by subcubicity, and the visits at a fifteen both include its central position when three positions are present. Thus the projection just contracts connected sets and discards terminal portions of this tree. In particular a shared ordinary vertex with all three links in X has at least two common exterior links. Choose an edge e from a leaf A of the projected tree towards its neighbour B. Only B can have a continuation. A shared pentagon at A or B uses its common terminal as the endpoint of e.

Measure each class separately on its minimizing template of MASS16. Restore all its branching circles as in MIXEDONE §3. Call the resulting graph a frame. Its marked circles are the restored regions. In this frame the remaining private or shared two-link regions are still paths on consecutive unit positions. An edge between such pieces is exterior. In particular e appears at the correct terminals in every frame. The noncircular frames are exactly the 393 cases of MIXEDONE, by the same enumeration. For each exterior e write M for the largest mass of a short cycle containing e in the frame. For a circle M is just its minimum mass. The signature N of the other class will be used as an upper bound, so N may also be increased up to 21.

For a common path starting with e, trim its end regions as in MASS16 §2. The path survives changes of region trees. It lies on a short cycle in each class, by the two-edge property. Any short cycle containing its two end edges also uses the whole path. Indeed for a fixed choice of trees the short path and the shorter arc on the cycle have total length at most 4+10.5<17. For a terminal shared pentagon use its edge of entry for this test. Thus for metric length d of the trimmed path,

    2d ≤ 8,        33+2d ≤ m+N,                                (1)

where m may be the smallest frame mass of a short cycle containing that path. This follows by using the two minimized passage masses from MASS16. The bound N can be replaced by min(N,20) if a shared double is used on the path.

## 2. Incidences

For any two exits which belong to one class, including all its incident regions, we have a family of passages with

    2 min lower − max upper ≤ −22.                             (2)

Indeed use THIRDROUTE §§1–2 and 4. When the two points lie on a short cycle meeting another class, the three bounds there for 4L−3H+1 are at most −24.5, −32 and −22. For the last bound, with both endpoints on the common path, use 4·4−3·(17−4)+1=−22. When their cycle misses the other class the bound is at most 42−3(33−10.5)+1=−24.5. For points in distinct regions take suitable tree choices. Inside a single pentagon use the direct estimate of §4, and in another single region the bound is 44−66=−22. Only one of the two pairings of the two disjoint connecting paths is needed. Thus every shared exit may use y=z=−11 in the notation of PAIRRINGS.

For an exit i in a private piece select any short frame cycle C through that piece and e. This includes the single sites of any private marked circle. The two directions from i end at A and B. Compute upper estimates l,r on **twice** the minimum lower cost of these passages as in PAIRRINGS. Count the endpoints at e and the exterior turn at i. Compute a lower estimate S on the sum of upper costs of two passages, one to each end, allowing the alternative of §3. Write

    2T_i = min(2l,2r,l+r−4) − S.

Take y=max(−11,ceil(T_i−1/2)) and z=max(−11,ceil(T_i)), with actual incidences y+1/2 and z.

For two private exits in different classes choose their preferred lower directions independently, minimizing l or r. If they agree, erase the overlap for a saving of at least four by PAIRRINGS §1. If they are opposite one may switch either and then erase. The better saving is at least half the sum of the two nonnegative possible savings. Thus twice the attainable lower cost is at most the sum of the two terms min(l,r,(l+r)/2−2). The larger upper cost on the two opposite-end joins is at least half the total of their S values. The simple joins and the step bound are justified below. This proves the incidence test for both assignments.

For an ordinary exit at a seven one of the two exterior lower ends is at most three. When both exterior lower ends were estimated as four we can therefore replace l+r−4 by l+r−6. At an exceptional fifteen both exterior lower ends are four, and at an ordinary fifteen use at most six. At an eight both may be four. In all cases use the actual upper weight of that exit in both directions.

## 3. A longer upper route

The original joins using C and the chosen cycle in the other class are simple for opposite ends by the shared path argument of PAIRRINGS. For both the extrema and the step bound one may initially use just these two cycles, with expansions of the two-link pieces. At a shared pentagon use passages from the common terminal to the respective other terminals lying together in one tree. Such paths exist, for example the shortest paths in that pentagon. An opposite-end join uses that region at most once, so its upper passage can be varied freely. For the lower estimates if both paths reach the same side, erase back to first contact. This saves at least one unit of mass including when the common terminal is inside a pentagon. The two cycles with fixed compatible passages make a theta as in PAIRRINGS. Upper changes within a region are covered by MIXEDONE §2. For an endpoint in a region one can use a reference terminal path through it and then vary the single path to either terminal.

On the A side we may change the path from A to i by replacing a segment with the other arc of a short or marked frame cycle D avoiding e. Require its intersection with the current path to be exactly the replaced segment including the ends, with at least one edge. At a two-link endpoint or an ordinary merged endpoint use the first position of the piece as the endpoint of the current path. The new path can reach that position from the other direction. Omit the entire endpoint piece when estimating its exterior upper contribution. The new path is simple.

Require the new path to avoid a set covering the opposite part of the common tree, on the B side of e. Define a width for each of A,B. This is two at a seven or eight, one otherwise. We may also provisionally use a lower bound one on either width. Denote these numbers by a,b. In the frame with e removed forbid every vertex at unweighted distance at most

    max(0, min(3, floor((M+N−34−a)/2)))

from B. Include the entire marked circle if it meets the forbidden set. This radius follows from (1): a path reaching distance t after B has 2d at least a+1+2t, even with split doubles when measured to the nearest position of the last piece. More explicitly, count a at A, each whole interior mass twice, and one for the last position. A split double at B counts both its units when interior, and the initial unit is the starting position of the radius count. At distance equal to a positive radius we may omit an unmarked trivalent position from the forbidden set. If it were shared, another common edge would continue in this frame, exceeding the bound. This is also true at the expanded central vertex of a fifteen since the three incident links are all in the class there. For this observation in the expanded graph use (1) before projecting the ordinary expansion. The unweighted distance along a trimmed common path is realized by that path, as any shortcut within distance three would contradict the girth in the opened graph. Equivalently use only the upper bound by the path length for distance, since at equality of the radius a common continuation would already exceed the bound along the path.

For a change on the B side forbid just A and its marked circle if any. This suffices because A is the chosen leaf. A two-link region met in the interior of either new path is crossed completely, so if shared on the opposite side the forbidden set hits at least its nearest terminal position. For a fifteen all visits pass through the centre of the active star or through the active degree-two path. Similarly for an ordinary split double the path crosses both positions. At a shared marked circle no passage on the opposite side is allowed. Consequently the two upper paths joined from opposite sides remain disjoint up to e, even when both have made the change.

For a changed path paired with an unchanged one we also need the old half-route to avoid the opposite shared pieces. Use the [detour check](../astra64_ref_pair25/REVIEW.md) §2. At a shared ordinary vertex the short common path from e must be followed by girth. At a shared marked pentagon away from e, take a region tree routing the old visit through the common terminal, even if the proposed visit uses two other terminals. The exterior vector persists. The short common path now forces its entry edge onto the cycle, excluding such a visit by two other terminals. At a pentagon incident to e the entry is already specified. Since the visit is single, changing an internal passage at fixed terminals preserves its side. Thus a change on just one side respects separation from the other as well.

A single change on a side is enough. Its upper sums are linked to the original passage in steps at most 63. Indeed for fixed two-link paths the change is one swap around D, of upper sum at most 63. At a switched endpoint in a two-link region use a reference terminal path through that exit, so the swap is literal before varying that internal passage. Independent variations in two-link regions also change costs by at most 63 at a time. A split double or fifteen is restored on the original graph. The changed vertices are on the projected D and any unchanged endpoint has turn-independent upper cost. For the lower bound on upper sums the switched route uses only the frame costs 4m−n on its exterior, where n counts positions and m counts mass. At a two-link endpoint take the smaller of the two maximum upper bounds to its terminals for each of the switched estimates. Thus even using a switch on just one side is valid in the two-sided sum. These step bounds suffice to keep one window in every exterior lift, by FREEBLOCKS §2.

## 4. The payment and a further opening

Use the exact accounting of PAIRRINGS §2, with baseline 656,192,122,−552 on a three, seven, eight and fifteen respectively. The increment at an exit is −302−162y−24z. Use the lesser of active and inactive values when either is allowed. Subtract 2100 times every region rank, and charge 2100r−957 to the upper class of rank r. Share half of each positive ordinary baseline and half the net 1180 of a pentagon used by both classes. Charge an entire negative −552 on each use of a fifteen. These are sufficient even at shared exits by (2).

After region openings delete e in the actual graph. In each class there remain at most r−1 independent short cycles, all avoiding e. We may choose one deletion on a longest consecutive string of inactive **private** two-link or ordinary pieces on one of these cycles. A string must be interior to a chain of degree-two positions between branch vertices of this class. Each piece is inactive if it has no exit. The absence of contacts with the other class guarantees no additional branch along this string. The opening can be taken through its connecting path in the chosen trees, using an exterior link of the string. The remaining short cycles of the class now require at most r−2 further deletions. The whole string is lost for the later cycles and is worth 184 times the sum of the minimum masses. This is simultaneous with the discount inside each two-link region by the disjoint-surviving-path argument of MIXEDONE §6. If no string is used just delete the usual pivot edges. Payments for the two classes therefore add, and the required combined margin is exactly the comparison in PAIRRINGS. A strictly positive margin suffices for its boundary cases.

## 5. Finite check on noncircular classes

The generator pair_frames.py uses MIXEDONE §3 with both orders. It gives the frame weights, all marked cycles and all short cycles. For each oriented exterior edge the program pair_any.cpp uses exact covers of the frame positions by the disjoint pieces of MIXEDONE, including the following details.

* Ordinary unmarked degree-two units may coalesce to a seven or eight consuming one or two extra upper units beyond 3m. Two or three can form a fifteen consuming nine or six. A branching fifteen through only two of its positions consumes nine there. A trivalent double already consumes one in the frame and spends one more for an eight. The marked circles permit merges of two adjacent degree-two units only. Each cycle has capacity given by its band upper bound less one and less the sum of frame costs 4m−n.
* Use all directed two-link possibilities of mixed_tiles.py for a path of two through eleven unmarked degree-two units. At signature (m,s) the capacity used is s on every affected cycle. The price includes the full baseline less 2100 per rank and the longest-run discount inside the region. Its process is MIXEDCIRCLE §4 with the option to require an exit, tracking also whether the prefix could have been entirely inactive. For a region circle the forced seven count is as in PAIRRINGS. Marked pentagons lose a further 590 for possible sharing, whether shared or not. At an actual shared pentagon all shared exit increments are positive.
* A two-link or ordinary exit uses any short cycle through e and its piece. The original upper sum S of §2 uses the frame contribution outside the piece plus any lower bound on the extra upper consumption there, and the two endpoint contributions. It may be increased to the sum of the two route estimates of §3. Both upper estimates use the same two extremal lower prefixes for the calculation of T. At a two-link region take a minimum price over the directed data and a maximum of these lower estimates on the price over the cycles. This order only weakens the bound.
* Possible sharing on an ordinary position or two-link pentagon is tested using (1). Only the B side can continue. For a nonendpoint piece of minimum preceding mass h from B to the piece, excluding the piece itself, use a+2h plus the width of the piece as a lower bound on 2d. For a root piece use a+b. In either case require at most eight and at most m+N−33. If a shared double occurs use N at most 20 for the test. For a trivalent original ordinary B require also that one further step could pass the test with a+2b+1 and the largest short mass through e. An ordinary trivalent A cannot be a leaf. The marked endpoint cases are handled separately, allowing only a pentagon. A possible shared piece pays the lesser of its private and shared tariffs and is ineligible for the outer run discount.
* For a prescribed cap on a private inactive string, scan pieces from the first uncovered position in a depth-first order. Permit run credits only on pieces lying on a short cycle avoiding e, whose positions are consecutive in this order. Continue the run only to an adjacent next position of the order. Successive such pieces lie on the same chain and the same avoiding cycle by degree two. Require the cap and add 184 times the cap. This leaves a lower bound when minimizing over all caps. An unrestricted check without any string credit supplies a lower bound for every cap, so the loop stops when that lower bound plus the credit already suffices.
* To account for extra upper consumption, the program uses boxes of integral intervals for total consumption on each cycle. Each piece uses the lower limit less its own consumption, truncated at zero, as the known extra outside the piece. The cover recursion stores the remaining upper capacities and checks the lower limits at the end. A failed price test may subdivide any interval into two complementary ranges. Only acceptance of every resulting box is used. The 16 packed coordinates use four bits each. All capacities are at most twelve. The test fits first compares high bits and then low bits with the guard restored on every coordinate before subtracting.

Here are the enforced lower bounds on margin for classes of rank at least two. M,N are the frame maxima through e defined in §1. The program first tries 496 for M≤19 or 1000 otherwise, allowing any partner. When that fails it runs the separate columns, with a further split by the two endpoint widths if needed.

| M | N=17 | N=18 | N=19 | N≤21 unrestricted |
|---|---:|---:|---:|---:|
| 17 to 19 | 496 | 230 | 84 | −999 for M≤18, 1 for M=19 |
| 20 or 21 | 1000 | 1000 | 84 | 1 |

For N=18 and both A,B doubles the 230 improves to 370.

## 6. Combination

Two noncircular classes pay immediately if both maxima are at least 19 or both are at most 19. If one is at most 18 and one at least 20 the bounds are −999 and 1000.

For a circle against a noncircular class use ring_base_pair.cpp. This is the PAIRRINGS calculation with (2), the new formula of §2, no alternate upper change, and only the first piece on the A side allowed to be shared. The remaining portion of the common exterior tree in the circle is a path and lies on one short cycle of the other class by W16. Thus the partner mass in the PAIRRINGS calculation can be any of 17 through 21. With all partner masses allowed the lower bounds for a circle of mass N are as follows.

| N | 17 | 18 | 19 | 20 or 21 |
|---:|---:|---:|---:|---:|
| margin | −495 | −369 | −83 | 1047 |

When A and B are not both doubles the entry −369 improves to −229. Combining the two tables gives a strictly positive margin in every case. This proves the claim.

## 7. Reproduction

Run in this directory with the two mixed_tiles inputs already generated.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    clang++ -std=c++17 -O3 pair_any.cpp -o pair_any_check
    clang++ -std=c++17 -O3 ring_base_pair.cpp -o ring_base_check
    for i in 1 -1
    do
        python3 -IB pair_frames.py "$i" > "pair_frames$i.txt"
        ./pair_any_check "pair_frames$i.txt" < "mixed_tiles$i.txt" > "pair_any$i.log"
        for j in 3 4
        do
            ./ring_base_check "$j" < "mixed_tiles$i.txt" > "ring_base_pair${j}_$i.log"
        done
    done
    python3 -IB pair_any_control.py > pair_any_control.log

The counts of frames by rank 2 through 5 are 141,143,102,7. The oriented anchor counts are 6904,10112,9348,760. Eighty rank-two cases require partner refinement and six tests require endpoint refinement. The controls calculate the passage inequalities directly for a pair of thetas and for a theta with a private pentagon sharing a two-edge path with a circle. They check 946 and 741 unordered pairs, plus the arithmetic of the packed comparison.
