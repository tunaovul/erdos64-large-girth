# One upper class of rank at least two with arbitrary lower attachments

Proposed proof with finite certificates, 25 December 2026. Assume no highs or units. Use F for the support of the cycles of upper sum below 64 and U for the lower support, of masses 5,9,10. In a component of F choose spanning trees of the components of U there. Use the upper classes of the remaining cycles of mass 17 through 21, as in [W16](../bridge25_light/W16.md). Neither these classes on the edges outside U nor their ranks depend on the choices, by [MASS16](../bridge25_light/MASS16.md) §1.

**Proposition.** Suppose a connected component L of F contains exactly one upper class X, of rank at least two, and meets U. Then L can be paid at its entire rank cost 1472q(L). This applies jointly with the components of [FREEBLOCKS](FREEBLOCKS.md) and [ALLRINGS](ALLRINGS.md). Thus in the no-unit, no-high case there must be a component of F either with several upper classes, or with a single upper circle and at least one lower attachment.

The proof uses the weighted templates in W16 and [double/RESULT](../bridge25_series/double/RESULT.md), the support and movement facts in MASS16 §1 and the disjoint packing theorem in [round3/PACKING](../astra64_close_V/round3/PACKING.md). The incidence and restoration calculations use FREEBLOCKS.

## 1. Tail and accounting

After opening F to spanning trees the graph is subcubic. All cycles have upper sum above 64. Give a turn its actual lower end divided by two, additively on edges by the positive incidence lengths in DENSITY. For example before division by two, the three incidence lengths of a fifteen are 1,3,3. Each surviving cycle has this length in (k,4k/3) for its assigned dyadic k≥32. Use the vertex allowance M of DENSITY, taking the original maximum over turns at a cubic vertex and the active value at a port, in both cases divided by two. One may omit mass unavailable on every surviving cycle. The corollary of PACKING gives q'≤M/8 after these omissions.

Consequently the table of [DENSITY](../bridge25_series/highmetric/DENSITY.md) is still valid with F_v=184 times the original vertex allowance and a separate saving of 184 per omitted unit. This increases d on C3 by 138, P3 by 69 and C7 by 46. We need only the following entries d+162s in the original S assignment. They replace the corresponding lower bounds of FREEBLOCKS §3.

| row | cubic | port |
|---|---:|---:|
| three | 306 | 632 |
| seven | −110 | 168 |
| eight | −156 | 122 |
| fifteen | −662 | −480 exceptional, −200 ordinary |

When the mass of a lost seven or eight port is counted as two, the combined port entry plus 368 is valid at either lower end. In particular a soft seven gives 584, enough for 168+368, and a soft eight gives 538, enough for 122+368. A lost ordinary port fifteen counts two, a lost exceptional one three.

For the signed quotient contract L to a single vertex, leaving S_int unchanged on it. Each exit from L has exterior incidence y+1/2. An exit at a cubic row pays the cubic entry less 162y. The local comparison subtracts 162 once per L and 1472 per rank, including ranks inside lower components. Nonnegative balance is sufficient. The actual opening for the tail uses spanning trees and need not equal the representation used for the signed quotient.

## 2. Exterior lifts

A lower component R in L will be called a region. It is used by X. Indeed every edge of F outside U lies on an upper cycle, each of which still has a representative on changing the trees in U by the single-visit results of double/RESULT and MASS16. Every region has mass at most 19. For an independent certificate use [region_terminals.py](region_terminals.py) with argument 1 or -1 from this directory, with outputs [forward](region_terminal1.log) and [reverse](region_terminal-1.log). On each split template take two disjoint terminal sites of size one or two compatible with the cycle bounds. A site of size two represents a double, with the passage using both of its positions. Compute the minimum mass m of a passage and the largest upper sum B on these passages, increasing the split upper sum by one per merged terminal. All other merges only increase upper sums. Any short closure needs exterior mass at least 17−m on the shortest passage, contributing at least 3(17−m) to its upper sum. The common-gap passage test hence requires B−3m at most 12. Of the 185 templates exactly 13 pass this necessary test. Across the 37,424 compatible site pairs on templates of mass above 19 the minimum difference is 15. On a pentagon the two possible differences 9 and 3 each occur five times. In particular every simple cycle of a region has upper sum at most 63, even when not itself a lower cycle.

Here is the needed extension of the restoration argument of FREEBLOCKS §2. Fix two distinct exits of L. Choose any spanning tree inside each region. In the resulting graph the union of the upper cycles is a representation of the one W16 class X. All edges of this graph outside its support are bridges. Indeed the rank is exactly q(X) since in each region its intersection with X is the connecting subtree of the used links. The remaining edges of the region trees give only attachments by trees. The restoration property of FREEBLOCKS for X therefore applies unchanged, with bridges always retained. It shows that all upper sums of paths between the exits are linked between extrema in steps of at most 63.

Every simple path between the two exits in L occurs for some such choice, since its intersection with each region is a forest. Between two choices change one tree at a time by single exchanges. These connect all spanning trees, by adding a desired edge and dropping an undesired one on its fundamental cycle. The minimum upper sum after one exchange changes by at most 63. A path losing the deleted edge can reroute along that fundamental cycle and erase closed subwalks, and the converse holds as well. The cycle is inside a region. Thus a simple exterior quotient circuit using L has all its lifts in one common dyadic window. The step 63 is below the window jump as in FREEBLOCKS. The same reasoning is compatible with the recombinations of STAR2. It suffices to impose the usual pair inequalities

    y_i+y_j+1 ≥ 2 min a_ij − max b_ij.                           (1)

## 3. The template and branching regions

Choose the trees to minimize simultaneously the mass of the part used by X in each region. Split the degree-two doubles of X into pairs of unit positions as in W16. This gives one of its 255 templates of rank r≥2. A region joined by two used links will be called a two-link region. The part it supplies in the template is a path of m unit positions, all of degree two, where m is the minimum passage mass including both terminals.

A region joined by three or more links is a circle of mass 5,9 or 10. Restore all these branching circles first. For clarity the enumeration in mixed_one.py follows the branching test of MASS16 §4. In the template choose a path with degree-two ends. Mark the two end sites of one or two positions and each internal trivalent site. These are the used links. If the full circle mass is k, omit the largest open gap, of size k minus the path mass. All open gaps between consecutive marks in the template must be no larger. For k=5 all sites are single. At k=9,10 there are exactly three links. The marks have equal weights for k=9 and total weight at most four for k=10. The latter weight conditions are those of double/RESULT and MASS16.

The gain in possible template mass for that path is the omitted gap minus the smallest open gap. The gains for disjoint chosen paths fit in the maximum template mass in W16 less the present mass, by choosing the maximum trees simultaneously. For each short template cycle passing through the path, the traversed segment of mass D runs between precisely its two end contacts of weights u,v, including any intervening marks. On switching, the mass change is k+u+v−2D. The new total must be at least 17. For simultaneous increases this switch consumes at least three times the change less the marked doubles of the old segment, or zero if that is negative since one may stay. This is a necessary test against the slack 63−(3m_C+j_C) for that cycle. Traversal of a double end consumes both its positions. These tests are applied to every disjoint set of choices. Restore by identifying each split double end and inserting the missing path with the prescribed number of internal unit positions. A duplicate edge or a violation of the mass windows anywhere in this augmented graph discards the case. Splitting still unmarked degree-two doubles only weakens those tests.

Call this augmented graph G. Its rank is r plus the number of restored circles. All their vertices are marked as used. The remaining two-link paths are disjoint paths of degree-two unit positions outside the marked set. Their lengths m are at most 11. All fifteens are also outside the marked set.

## 4. Prices for the two-link paths

At every degree-two position t of G compute the integer y_t of FREEBLOCKS §4 by the same path comparison on G. Thus for positions t,u the incidence sum y_t+y_u+1 is at least the minimum 4m over paths less the maximum 4m−n over paths, where n here counts path vertices. Optional lowering of offsets retains all these inequalities.

In an actual two-link region R with terminals x,z, write a(i,j) for minimum mass between i,j, and b(i,j) for maximum 4m−n, always including the two ends. Its signature is

    m=a(x,z),         s=b(x,z)−3m.

Every short cycle using the region must reserve s of its upper slack, since one can choose the maximizing path. In particular 0≤s≤12. These tests are simultaneous over the two-link regions of a cycle by the same single-visit correspondence.

Take Y to be the maximum of −7 and all template offsets on the m unit positions. For a potential exit v in R other than the two terminals, start its offset at least

    Y + min over 1≤t≤m of
       max(4a(v,x)−4t, 4a(v,z)−4(m+1−t))
       + max(3t−b(v,x), 3(m+1−t)−b(v,z)),

where both maxima are inside the minimum. One can also raise this initial value to at least −6. In fact a position t attaining the minimum represents v on the template for a path to any exit outside R. The template uses t positions towards x or m+1−t towards z. The two displayed maxima bound the change of doubled minimum lower end and of negative maximum upper end separately. Internal two-link passages have an alternative of mass m for the lower estimate and upper sum at least 3m for the upper estimate. Template paths lift simply since no two-link path can be visited twice by a path between distinct represented regions. The endpoint and interior comparisons at ordinary double and fifteen replacements are exactly those of FREEBLOCKS §5.

For two potential exits v,w in the same R, use 4a(v,w) for the doubled lower bound and at least b(v,w) for the maximum upper sum. Increase the estimate on the latter also by considering two disjoint paths from v,w to x,z in either pairing. Their combined 4m−n plus 3(17−m) is valid. Indeed a fixed short cycle through R with minimum passage has exterior mass at least 17−m. It supplies a simple connection outside R. Raise the two offsets as necessary to cover (1) with these bounds, preserving the earlier inequalities.

Enumerate all actual lower regions from the 185 split templates using all disjoint merges as in FREEBLOCKS. Keep those of mass at most 19. For every pair of possible terminals with a signature as above, subtract 1472 times the region rank and use the §1 entries at all its vertices. The terminals are cubic and cannot be exits from L. Distinguish the following two cases.

* Without an exit to the exterior of L, all the remaining degree-two positions in R are ports. Call this region inactive.
* With at least one exit, charge the cheaper total over all possible exit subsets, using the offsets at this Y. Call this region active.

In either case add 184 times the largest mass of a consecutive port run within R. This is available by cutting in that run and extending to a spanning tree. Every edge of R is on a cycle of R. A run means an interval of a path of degree-two sites between trivalent vertices or the two distinct terminals. In the active case the program minimizes for each cap on the run mass, keeping the length of the current run and an indicator of at least one exit. Taking the minimum over caps of the cost plus 184 times the cap is exact. Take the least price among all regions of the same signature, separately in the inactive case and for active cases indexed by Y. The 1825 terminal choices give 45 signatures. These prices include the entire rank cost of each two-link region.

## 5. Ordinary decorations and the dual test

Use the ordinary decorations of FREEBLOCKS §5, disjoint from the two-link paths. On the marked branching circles allow only a seven or eight replacing two consecutive unmarked-in-weight degree-two unit positions within the marked set. At any double treat the seven and eight separately. A seven consumes one extra unit of upper slack on the cycles through it, and the exit offset is the smaller of its two template offsets plus three. An eight consumes two units and uses plus two, since it adds at least two to the upper end compared with two unit positions. At a fixed trivalent double use the cheaper cubic payment −156 without any additional slack charge.

Except when r=2 without branching regions, the program uses the dual resource calculation of FREEBLOCKS. A degree-two unit has baseline the lesser of its port and exit entries. A two-link path replacement consumes the unit positions and s on every short cycle using the path. Its cost is the lesser of its active and inactive prices. Where no branching circle was restored add the constraint that at least one two-link path is present. The cycle capacities in G use 4k−1 in each band, including the lower bands introduced by restoration, less 3m_C+j_C. All short-cycle constraints are necessary since any realizable cycle using a two-link path is outside U, and all choices of those passages preserve the upper band. Options that increase cost may be ignored unless used for the last constraint. Each dual certificate is rounded on scale one million then verified exactly in integers. It covers all compatible simultaneous decorations with their full costs from §1.

## 6. The theta calculation

If r=2 and no branching circle is restored, the W template is a theta with all three pair cycles short. At each end choose a branch row. A unit branch may become a fifteen by consuming the first position on each of two arms. A marked double branch is either a seven or an eight, using one more unit of slack everywhere in the latter case. A branching fifteen uses six or nine units according as the two traversed arms are its designated pair or not.

Tile each remaining arm interior in order by ordinary decorations or two-link regions. On each tile record its payment, upper addition and whether it is inactive. A single original vertex is inactive precisely at a port. For an inactive two-link region the local payment already includes one lost run. If the entire tile is removed from subsequent cycles, at least m more units of mass can be counted. Indeed after the cut in that run some x,z path remains, of mass at least m. All its vertices are distinct from that run, and the two terminals are included. The soft-port conventions of §1 cover their combined entries. This argument uses the actual opening in each region, which may use longer passages than those in the pricing template.

For each arm let h be the greatest total mass of consecutive inactive tiles, counting the minimum m for a two-link region. Cut each of the two arms with largest h within its selected run. For a zero length, cut anywhere on that arm. Such cuts on the connecting paths after the region openings are possible and leave a spanning tree of L. Both runs are unavailable to every subsequent cycle by inactivity. Thus credit at least 184 times two thirds of the sum of all three h values.

The dynamic program scans each arm and keeps its current and maximum consecutive inactive masses, total extra upper consumption and a flag for occurrence of a two-link tile. For each state keep the least payment. Combine all three arms, testing the three pair capacities and requiring at least one two-link tile. The additional payment just proved is included before minimizing. All payments in the actual problem are integral, so an upward rounding after this lower estimate is valid.

## 7. Conclusion and reproduction

Run in this directory with assertions enabled.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    for i in 1 -1
    do
        python3 -IB mixed_one.py "$i" > "mixed_one$i.log"
    done

The logs give counts by rank and number of restored branching regions. The first order yields the following minimum margins after the whole payment.

| upper rank | restored branching regions | cases | least margin |
|---:|---:|---:|---:|
| 2 | 0 | 36 | 724 |
| 2 | 1 | 91 | 1670 |
| 2 | 2 | 14 | 9690 |
| 3 | 0 | 110 | 21 |
| 3 | 1 | 33 | 8901 |
| 4 | 0 | 102 | 3069 |
| 5 | 0 | 7 | 16889 |

The signed quotient and actual openings combine with the other paid components as in ALLRINGS, since all region mass discounts and the local rank costs concern disjoint components. There is one extra boundary case if L equals all of H, so that the quotient has rank zero. The calculation did not require any external exits. In this case at least two units of the original mass allowance remain undebited, at two trivalent positions of X outside all two-link paths. If a branch is represented by a fifteen it still contributes at least one distinct original unit. If it belongs to a branching circle then the entire circle was undebited in mass. Thus writing M_0 for the original allowance and L_0 for the mass actually debited, the identity in DENSITY bounds the computed margin above by

    466−70E−24 S_int−184(M_0−L_0) ≤ 466−70−96−368 < 0.

This contradicts the nonnegative certificates as well. This proves the proposition.
