# Two upper circles sharing an exterior edge

Proposed proof with finite certificates, 25 December 2026. Assume no units or highs, using [THIRDPRICE](THIRDPRICE.md) and its inputs. In a component L of F let there be precisely two upper classes X,Y, each a circle after choosing region trees, and suppose they have a common edge e outside U. This covers arbitrary lower regions, row counts and D.

**Claim.** Such a component can be paid simultaneously with the earlier ones. The key new feature is an incidence estimate at a marked edge of contact, with an allowance for the two lower routes reaching the same end of e.

## 1. The centred estimate

Use one circular word per class as in [MIXEDCIRCLE](MIXEDCIRCLE.md), starting just after e and ending just before e. When a region is shared, [THIRDPRICE](THIRDPRICE.md) §3 applies also to these two classes. In particular the region must be a pentagon with a common terminal. It occurs at the end of the trimmed shared path. A shared ordinary vertex or region is assigned offsets y=z=−7 for the two signed comparisons, with actual incidences y+1/2 and z respectively. An offset is needed only at an exit of L.

For an exit i in an unshared tile of X, consider the two paths from i to the two ends of e along the circle, including both end sites but omitting e itself. In either path through a region, internal choices are free. At the tile containing i use the appropriate path from i to the terminal. Define L_+,L_− to be upper estimates on twice the minimum lower contributions along each direction. Define B_+,B_− to be lower estimates on the maximum upper contributions along each direction. The signs refer to the ends of e and are consistent across the two classes. Include the exterior turn at i and the turn towards e at the last site. Set

    T_i = min over signs σ of
        max( L_σ−(B_++B_−)/2−2,
             min(L_σ,(L_++L_−)/2−2)−B_{−σ} ).

Take y=max(−7,ceil(T_i−1/2)) and z=max(−7,ceil(T_i)). Use the same rule in Y.

These incidences suffice for two exits in unshared tiles of different classes. First, when taking their lower paths towards opposite ends, one may join them through e. When taking them towards the same end one saves at least four on the sum of the L estimates. To see this use four times path mass including both ends as the lower estimate, except for the actual departure towards the interior at an ordinary exit. At the shared end erase the repetition, removing at least one unit of mass. For a fifteen the expansion into a unit path gives the same saving. Each of its two visits would count at least two units, whereas the retained turn uses at most three. Equivalently erase the overlap in the expanded graph, including when additional closed subwalks are suppressed. Departure turns at the unshared exits are retained.

For upper estimates both opposite-end joins are simple, including the choices of paths attaining the upper bounds. Indeed the common portion is a path through e, and an end region of the shared portion can occur on only one of its two sides. In a join via opposite ends, that pentagon is used at most once. The two upper bounds can thus be attained or exceeded independently, one on each of two possible joins.

Let σ be a minimizing sign at each exit. If both signs are the same, use the four-unit saving and at least the average of the two upper bounds on the opposite joins. This gives 2 min lower minus max upper at most the sum of the two T values. If they are opposite, first use both preferred lower paths. Changing either choice gives the four-unit saving, with an increase L_{−σ}−L_σ at that exit. Thus the best lower sum is at most the sum over the two exits of

    min(L_σ,(L_++L_−)/2−2).

Indeed the maximum of two proposed nonnegative savings dominates half their sum. Use the opposite-end upper paths with both signs reversed. This proves the same T bound.

For exits in one class, including a shared exit with any other exit, use [THIRDROUTE](THIRDROUTE.md) §2 with C,D the two circles. Distinct regions allow independent tree choices to put an exit on the intended circle. For two exits in one pentagon use the direct argument of THIRDROUTE §4. For two exits in one other region use any short cycle C through it and the other circle D. Their common path is disjoint from that region. Replacing it by the exclusive D arc gives a long cycle. Minimize the region passage along C by choice of the region tree. It has mass at most 11, so the complementary path on the long cycle has internal mass at least 22. The last comparison of THIRDROUTE §4 applies. Thus the cap at −7 is valid for all these cases.

All choices in this argument connect across both extrema in steps of at most 63. For fixed trees the only upper support is a theta with its two short generators. It satisfies the restoration criterion of [FREEBLOCKS](FREEBLOCKS.md) §2. Remaining branches are trees. Every simple passage in L can be extended to such a choice of region trees, by extending its forest inside each region. Tree changes connect the minima in steps of at most 63 by [MIXEDONE](MIXEDONE.md) §2. This justifies the independent estimates in every exterior lift, including simultaneous contractions.

## 2. Payment

Use both signed assignments and the tail of THIRDPRICE, with its complement multiplier now zero. A single common exterior edge deletion after the region openings hits both upper generators. Thus h=1 and the target is 1472(q−1), where q=q(L). Adding K=314 per trivalent vertex of L gives baseline prices

    three 656,   seven 192,   eight 122,   fifteen −552.

These apply also at trivalent vertices. At a port fifteen of smaller active mass the true price is higher. At an exit the increment is at least

    −302−162y−24z.

Indeed the cubic entry before adding K is 314 less than the corresponding baseline and there is a further 12 from the integer signed half-degree term. An exit receives no K. The code uses −326 in place of −302, retaining a conservative allowance. In particular at a shared vertex its payment is at least the baseline. Use the lesser of the port and exit prices when the status is unknown. The costs of openings in regions use the same longest-run discount as in MIXEDCIRCLE. At a shared pentagon no discount is used.

With Q=1472+2K=2100, subtract Q per region rank and assign half the resulting payment to each claimant at a shared pentagon. This is 590 per claimant. A shared ordinary three, seven or eight gives half its baseline to each class. For a shared fifteen charge its full negative cost to each. Finally charge each upper class

    Q − (1472−186+2K)/2 = 1143.

Indeed the original signed subtraction is 186 and the trivalent count is 2q−2, so the required total before any rank subtractions is Qq−1472+186−2K. This proves that nonnegative combined margin suffices. If L is all of H use the formal boundary calculation of THIRDPRICE §7 with the complement multiplier zero, which only improves its contradiction.

## 3. The finite test

Each class has one total minimum mass M and sum S of the tile upper lower bounds of MIXEDCIRCLE. Let N denote the corresponding minimum mass of the partner circle. Use all ordered words with 17≤M≤21 and S≤63. For a potential exit in one tile, each direction has a prefix to the corresponding end of e consisting of whole tiles. For each whole tile add four times its minimum mass to L and its upper lower bound to B. In a region containing the exit add the analogous entries between the exit and the relevant terminal, from the 1066 region entries of mixed_tiles.py. This uses four times minimum mass even for a double. At an ordinary exit use twice the relevant exterior lower end in L, and the row weight in B.

A private region of rank r pays the baseline of all its vertices less Qr and the worst exit increments with the run discount calculated by the cap recurrence of MIXEDCIRCLE. For a region circle of mass m with j doubles at least max(0,3m+2j−31) of those doubles are sevens. Otherwise one may price every region double as an eight. In the partial words all other upper estimates on the region use seven on each double.

The possible shared tiles form an interval crossing e. Its only nonordinary tiles are possible pentagons at the two ends. The trimmed shared length d obeys

    2d ≤ 8,     2d ≤ M+N−33,

by [MASS16](../bridge25_light/MASS16.md) §2. At each internal position count twice its mass towards 2d. At an ordinary end count its mass for a three or double. For an exceptional fifteen count three. Indeed e, or the exterior edge reaching that end, enters a leaf of the three-vertex expansion and continues at least to the central vertex before the common paths can separate. At an ordinary-turn fifteen count only one. At a terminal of a pentagon count one. Every shared double consumes one of the partner's 63−3N upper units, and a shared fifteen at least six. These are necessary filters only.

Use the ordinary symbols of MIXEDCIRCLE. The first pass allows both exterior lower ends of a double to be four and its upper weight to be seven, with the price of an eight. The similarly conservative exterior bounds on a fifteen are four on an exceptional fifteen and six on an ordinary one. For a shared-interval trial giving margin less than 1200 in this pass, refine the ordinary doubles. For a seven use exterior lower ends (3,3) on a hard internal turn and (3,4) in either order on a soft one. For an eight use (3,4) in either order when hard and (4,4) when soft. Use the actual upper at that exit, still seven elsewhere. Minimize the sum over the four states at each double, by retaining remaining budgets on total ordinary eights and soft ordinary doubles. The limits are 63−S and 2M−33 by independent choices of the terminal passages. At a shared position only the half price is charged.

## 4. Results

Rows give M and columns give N. Entries are the least margins at the single class before combining with the partner.

| M | 17 | 18 | 19 | 20 | 21 |
|---:|---:|---:|---:|---:|---:|
| 17 | impossible | −27 | −471 | −705 | −167 |
| 18 | 607 | 281 | −305 | −305 | 279 |
| 19 | 729 | 589 | 589 | 589 | 869 |
| 20 | 3071 | 3071 | 2743 | 2743 | 2415 |
| 21 | 6113 | 5785 | 5785 | 5457 | 5457 |

The least combined margin is 258 at (17,19). This also covers the possible combined signed rank-one deficit of 186 when such a component is used.

Reproduce here after generating the two inputs of MIXEDCIRCLE.

    clang++ -std=c++17 -O3 pair_ring.cpp -o pair_ring_check
    for i in 1 -1
    do
        ./pair_ring_check 0 < "mixed_tiles$i.txt" > "pair_ring$i.log"
    done
    python3 -IB pair_ring_control.py > pair_ring_control.log

The control is a pair of pure circles of masses 17 and 18 with one common edge and a pentagon on the first. Its simple cycle masses are 5,17,18,18,33,34. The program compares all 465 unordered exit pairs to the direct path extrema and rechecks the minimum paired margins in both orders. This proves the claim.
