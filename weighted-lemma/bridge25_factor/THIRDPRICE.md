# Paying connected families of at least three upper classes

Proposed proof with finite certificates, 25 December 2026. Assume no units and no highs. In a component L of the support F of cycles of upper sum below 64, call two upper classes neighbours when they share an edge outside the lower support U. The hypotheses here are that there are c≥3 upper classes in L and their neighbour graph is connected.

**Proposition.** All such components can be paid simultaneously for arbitrary D. Consequently the no-unit, no-high slice requires some component with exactly two upper classes, or at least three with disconnected neighbour graph.

Use [THIRDROUTE](THIRDROUTE.md), [MIXEDCIRCLE](MIXEDCIRCLE.md), [MIXEDONE](MIXEDONE.md), [W16](../bridge25_light/W16.md), [MASS16](../bridge25_light/MASS16.md), [DENSITY](../bridge25_series/highmetric/DENSITY.md), [PACKING](../astra64_close_V/round3/PACKING.md) and the inputs cited there. Only this new pricing and the incidence proof of THIRDROUTE are needed beyond the previous contraction arguments.

## 1. Actual deletions

Choose the trees in the regions of U in L. By the hypothesis the resulting W is connected for every choice. Write r_X for the rank of an upper class X and q=q(L). Thus q is the sum of all r_X and of the ranks of the regions. For clarity, each region meets W in a tree. If two classes meet in a region, their common vertex and the connectedness of their intersection force the paths from the common vertex to that region to agree whenever the common vertex is outside the region and they meet there. The detailed justification, including possible disjoint terminal sets, is in §3. The unused parts of the region trees therefore give only trees attached to W.

By W16 all upper classes contain a common vertex v. If they have a common edge, delete it. Otherwise v has three incident directions and deleting any two of them hits at least one edge of every class. An artificial edge of a fifteen can be replaced by the corresponding original link since both have the same cycle coordinate. In each case the remaining short cycles in a class have span of dimension at most r_X−1. Hit those remaining cycles by deleting pivot coordinates of the span, or successively delete an edge of a remaining short cycle. This uses at most q−h deletions including the region openings, where

    h = c−1 for a common edge,    h = c−2 otherwise.

Only the remaining cycles, which have upper sum above 64, need the PACKING bound. Region tree choices for discounts will matter only at regions used by one class, so all choices needed for deciding sharing and common contacts can be made simultaneously.

## 2. Signed gain and the complement inequality

In the signed comparisons contract L to one vertex, independently in both comparisons. Use −13/2 at each exterior incidence for S and −7 for S_int, by THIRDROUTE. If there are g exits counting both ends of any returning edge, the new local contributions are 1−7g and 1−15g/2. Keep the original conventions of MIXEDONE §1 for the mass comparison after actual openings. In particular use d from DENSITY with the allowance cost F_v equal to 184 times the original maximum turn mass, or active port mass. Write A for the sum in L of these d entries, plus 162 and 24 times the respective signed gains, plus 184 per unit of mass omitted on all later cycles. Our target is A≥1472(q−h).

For a nonspanning L with p ports, H3 on H minus the vertices of L gives

    T = g−p+b(L)/15 ≥ E/15,

where b(L) is the total vertex weight. Indeed the remaining deficiency is at most D−p+g, and b(H)=15(D−2)+E. For a proper spanning L the missing edge gives two returning incidences, so g≥2. Here p=D, hence T=g−2+E/15≥E/15 directly. We will prove the target even after subtracting 405T from A.

The number of trivalent vertices in L is 2q−2. Temporarily add 719 per such vertex. With this addition the contribution in A−405T, apart from the once-per-component subtraction of 186 and the mass discounts, is bounded below by

| row | baseline ν | extra at an exit |
|---|---:|---:|
| three | 980 | 190 |
| seven | 408 | 190 |
| eight | 311 | 190 |
| fifteen | −552 | 190 |

Indeed before the complement adjustment and the trivalent addition the row contribution at a cubic of H is 736−70r−184M_v, and at a port it is 1050−70r−184M_v, with r the weight and M_v the mass allowance. At an exit also add 7·162+(15/2)·24=1314. Now subtract 27r everywhere, subtract 405 at exits and add 405 at ports. The table uses the maximum possible allowance in each row, so lost seven and eight ports can be counted as mass two, also at soft turns. The actual discount plus any table slack then covers 368 per lost such port.

Write Q=1472+2·719=2910. With V the total table payment including the discounts used below, it suffices to prove

    V ≥ Qq−1472c + 220    with a common edge,
    V ≥ Qq−1472c + 1692   otherwise.                             (1)

## 3. Sharing rules

Use the ordinary expansion of fifteens and degree-two doubles in the templates of MASS16. For every class X minimize its region trees independently as in that reference. Charge one whole baseline ν per ordinary vertex, subject to the losses below. Charge an entire negative −552 for each fifteen used by a class, even on multiple uses by different classes. This undercounts its available payment. Each class uses one turn or the full star of that fifteen. In the template these cover two consecutive degree-two units, three consecutive degree-two units, or a trivalent unit with two adjacent degree-two units.

A region R used by two different classes must be a pentagon. First, if they share an exterior edge at R this follows by MASS16 §2. If their terminal sets are disjoint, change the tree of R to make the two spanned subtrees intersect by the crosswise construction in THIRDROUTE §4. If the original common vertex v is outside R, it is still common after changing just this tree. Their connected intersection would then contain an exterior edge shared at R, impossible with disjoint terminals. If v is in R then all classes use R. For a nonpentagonal R the two meeting classes would meet only inside it, hence the common vertex after the change would again lie in R. This prevents any shared exterior edge by the same argument as in THIRDROUTE §4. This proves the assertion. At a central pentagon containing v the spanned subtrees already all contain v. At every other contested pentagon all users enter through the same exterior edge on the route from the centre. In detail the paths from the common vertex to first entry agree by the short shared path argument of MASS16 §2. They cannot enter at different terminals, by the preceding disjoint-terminal test and the prohibition on any interior nonordinary region of a common path. Thus the intersection of W with each region is connected as used in §1.

For every ordinary vertex or pentagon claimed by several classes, use the payment only once. At a central pentagon use zero throughout for now. For other contests give the payment to a class minimizing m_* on a short cycle containing the shared path from the centre, trimmed of the interiors of the end regions. At an ordinary centre minimize through that vertex alone. Here m_* is the mass with each region passage minimized independently. Break ties by one fixed class order. The comparison is the first, full comparison of MASS16 §2. It works for a contested two-terminal pentagon piece of size two as well, since shared entry has just been established. Use **only** this comparison for ordinary split doubles, awarding the full price to one winner.

The possible losses are overestimated in a template as follows. For a centre position i and template positions j at distance d≤4, let u(i,j) be the shortest template mass of a short cycle containing both. Mark j if

    u(i,j) ≥ 17+max(1,floor d).                                (2)

This is MASS16 §3, comparison (3), using the position nearest the shared path at a split double or pentagon, and the union of possible positions in a central double or pentagon. Indeed the actual distance is at least the tested distance. In a lost comparison the two minimum masses sum to at least 33 plus twice the actual distance, by MASS16 §2. The winning minimum is no larger than the losing minimum. At a zero distance ordinary centre, minimizing cycles still share an edge by subcubicity. The actual minimum in each comparison is bounded above by the corresponding template minimum. Thus allow losing the full payment on a marked ordinary vertex or on a split double or pentagon with any marked position.

For an ordinary centre which is an unsplit double in a class, some template short cycle through it must have mass at least 19. In fact at that trivalent vertex any short cycle of another class through the centre uses two links present in this class. Those links occur together on a short cycle here. The shared two-edge path has length at least three. The other cycle uses the same double so its mass is at most 20. Comparison (2) of MASS16 §2 gives at least 19 in this class, for any chosen short cycle through the two links in its template. The two links can be taken exterior to U, with the ends admitted as terminal sites. This restriction is applied only to an ordinary unsplit centre.

## 4. Prices for the region pieces

For a region R assign its baseline sum less Q times its rank. In a private region the price may include 190 per exit of L there and 184 per unit of the longest consecutive port run in a thread between trivalent vertices of L. The discount is possible by cutting in that run and extending to a spanning tree, exactly as in MIXEDCIRCLE §4. Compute the least combined increment over all exit subsets by the cap recurrence there.

For each two-terminal piece use the 1066 entries of MIXEDCIRCLE §1. On a region circle of mass m with j doubles the number of sevens is at least max(0,3m+2j−31), since the upper sum is 3m+j plus the number of eights. In a noncircular region pay only 311 per double. In a pentagon, private or shared, ignore all increments and price the whole pentagon at 5·980−2910=1990. Take the minimum price at each signature (a,s) of MIXEDCIRCLE. This uses a consecutive path of a degree-two unit positions and charges s on every short cycle meeting it. The script drops options dominated at the same size by a cheaper option consuming no more slack.

For branching pieces use the path, terminal marks, cycle segments and possible gains of MASS16 §4. A pentagon has unit marks. On a nine or ten circle there are exactly three terminals, of equal sizes on a nine, with at most one double on a ten. The minimum passage mass between two terminals on these circles is at least four by [PRICES](../bridge25_series/double/PRICES.md). For clarity these are the checks in third_price.py.

* For a piece on a circle of mass k, omit a largest open gap between terminal marks. All remaining open gaps have mass no larger. The sum of the omitted gaps less the smallest open gaps is at most the rank-specific template mass bound in W16 less the current mass. This is the simultaneous gain test in MASS16. It is enough to charge it on branching pieces only.
* For total double count j, require j to include the double terminal marks. Additional doubles must fit into the open gaps, including the omitted one. Use the same baseline price less Q, with at least max(0,3k+2j−31) sevens for k=9,10. If there is a nonterminal vertex on one of these private circles, add 184. It is either an exit paying 190 or a port available to the cut. At k=5 keep the price 1990.
* A short cycle using the piece uses a segment of mass D between two marked terminals. If their masses are b_1,b_2, the alternative adds f=k+b_1+b_2−2D. The new mass must be at least 17. Both choices contain the end doubles. Thus the extra upper slack consumption is at least the number of double ends plus max(0,3f), less the number of unsplit template doubles on the old segment, truncated below at zero.

Use short-cycle capacities 63−3m−j on the templates, counting unsplit doubles in j. Alongside the above pieces an ordinary pair of consecutive degree-two units can become a seven or eight using one or two units of capacity, or a fifteen using nine. The three-position version of a fifteen uses six when both end positions are included and nine otherwise. The necessary upper consumptions add by independence of choices, as in MIXEDONE. A remaining unit earns 980 and a remaining trivalent double 311 before the sharing losses.

## 5. The numerical bounds

For each upper class of rank r let M denote the **largest short cycle mass of its template**. After all losses define its margin as its payment in §§3–4 less Qr−1472. This class payment already includes subtraction of Q per rank in its regions. A lost pentagon contributes zero, corresponding to the winner handling this subtraction. A central pentagon, priced nowhere, has its entire net 1990 free.

The checker takes the least payment over legal decorations. At each step the first still uncovered position may stand alone or form part of any piece whose first position in the order it is. Remove the covered set, subtract the capacity requirements and gain, and restrict the loss mask to the remaining set. In each central double or pentagon trial reserve that piece first. An ordinary centre test with the loss mask of its one position can leave all decorations free. This only decreases the minimum.

The winner column below uses one refinement when the ordinary centre v has degree two in a class winning the comparison there. Reserve its actual unit or split double with payment, and unmark its neighbours in the template. Indeed every short cycle of that class through v uses both incident links. Thus for an adjacent ordinary vertex the same minimum still wins along either link. At a pentagon first entry on either link the same is true for the trimmed path. This unmarking still allows loss of the payment on a split double or pentagon if any other position is marked.

| rank | templates | all | M≥20 | winner with M≥19 |
|---:|---:|---:|---:|---:|
| 1 | 5 | 933 | 5579 | 4348 |
| 2 | 36 | 120 | 4281 | 2003 |
| 3 | 110 | 1859 | 3662 | 3732 |
| 4 | 102 | 7953 | 7953 | 10321 |
| 5 | 7 | 21379 | 21379 | 24319 |

All entries are minima in the indicated columns. In particular a common edge gives at least 120c≥360 and proves the first inequality of (1).

## 6. No common edge

If the centre belongs to a pentagon use its free 1990 to settle the second inequality of (1). Otherwise v is ordinary. All three turn types occur among the classes at v, since otherwise they have a common edge. Every class uses exactly two of its incidences. Indeed, suppose some class X uses all three. Take two other classes of types ab and ac using exactly the indicated directions at v and fix short cycles of these types. Choose a short cycle of X using ab. Along it in direction a, take the first vertex at distance greater than four from v, hence at distance at most six. A short cycle of X through the last edge of this path and the edge in direction c exists by the two-edge property. It contains the whole path, since the shorter route along the new cycle has length at most 10.5 and the girth is at least 17. Thus one can change the X turn from ab to ac keeping the a-side path for more than four units. For the triple of cycles the lone departure at the far end of the common path is unchanged, since cross-class intersections have diameter at most four. The lone departure at v changes, contradicting [HIERARCHY](HIERARCHY.md), first section.

Take three classes of the three distinct turn types at v and choose one short cycle through v from each. Their masses m_* can be attained simultaneously. Indeed a region used by only one of these cycles poses no conflict. Any region used by several is a pentagon. It is entered through a common exterior edge on a path from v. It cannot be visited by all three cycles since their total common part is just v. More explicitly, any two visiting that pentagon have a common terminal, by changing its tree if necessary as in §3 with the two cycles themselves. Two distinct approaches to the pentagon from v would give a cycle in W of length at most 12, by the paths of length at most four and the pentagon tree of length four. The two shortest passages from the common terminal use at most two edges each inside the pentagon and their union is a forest. Thus they extend to one tree.

The three cycles with masses c_1,c_2,c_3 now form the three-spoke pattern of THIRDROUTE §3. Each pair sum is long, of length at least 33. Their triple sum is the outer circle whose length is at most 42 since the sum of all three lengths is at most 63. Each spoke occurs twice in the three individual circles and twice in the pair sums. Each outer arm occurs once in the individual circles, once in the outer circle and twice in the pair sums. Therefore

    c_1+c_2+c_3 ≥ 3·33−42 = 57.

A central fifteen is impossible. The three turn types at its central branch give two ordinary and one exceptional fifteen traversal, bounding the three masses by 18,18,19. A degree-two expansion vertex cannot serve as a three-direction centre.

If any template has M≥20, the middle column of §5 more than covers 1692. Otherwise every minimum through v is at most 19. Choose the three classes above including the winner at v, and cycles attaining the three minima. Thus the winner has M≥19 by the last display. Use the winner column in §5 to settle the second inequality of (1).

## 7. Boundaries and reproduction

If L is proper, (1) gives a payment of at least 1472(q−h)+27E. It has at least two exits by bridgelessness in the nonspanning case and by the two returning incidences in the proper spanning case. The signed contractions therefore preserve rank at least one in each global quotient, as in [the rings review](../astra64_ref_rings25/REVIEW.md) §8. If both ranks are one the possible combined deficit is 186, covered by 116+70E and the extra 27E of one such component. The previous cases without a new component already have the stronger rank guarantee in that review.

If L equals H, use the price algebra only, with g=0 and T=−2+E/15. Write M_0 for the original total allowance and D_0 for the amount actually omitted, using true masses on lost soft ports. The identity of DENSITY gives the formal expression

    A−405T−1472(q−h) = 1252−97E−184(M_0−D_0−8h).

The actual deletions leave rank at least h≥1. By PACKING, M_0−D_0≥8h+16. Indeed at scale k≥32 the opening count is at most 2(M_0−D_0)/k. If the last occupied scale is k then M_0−D_0≥k by a surviving cycle of that scale. The omitted infinite tail of the geometric sum is at least two rank units. This proves the stated extra 16, making the formal expression negative in contradiction to (1).

Reproduce in this directory after generating the inputs of MIXEDCIRCLE. Both orders use all 260 weighted templates, in reversed presentations with altered recursion order. The control program checks all exit pairs in explicit examples with three length-20 circles, including both the nested and three-turn patterns.

    for i in 1 -1
    do
        python3 -IB third_price.py 405 "$i" > "third_price$i.log"
    done
    python3 -IB third_controls.py > third_controls.log

The control graphs have their long circles of masses 34,38,38 and 34,34,34,42. The maximum actual pair scores are −34 and −36 respectively. The payment argument uses no bound on the number of classes. This completes the proposition.
