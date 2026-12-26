# At least three threes on a small cycle of order above five

Proposed proof with finite checks, 25 December 2026. In Lemma 7.3 suppose there are no highs or unit rows. Then **some cycle has b(C)<64, has at least six vertices and contains at least three threes**. No bound on D or on any row count is needed. This result sharpens TWOTHREE. It does not assert that all such instances have been excluded.

Use the earlier inputs of TWOTHREE, the class geometry of bridge25_light/W16.md and the new proofs STARCOST and TENS in this directory. Start by assuming the conclusion false. Call a cycle small if b(C)<64 and let U be the union of the small cycles. A circle in a component of U of rank one will be called isolated.

## 1. Small cycles and the pentagons

By PUREPENT, ONEPENT, HEAVYCIRCLES and TWOTHREE the complete list under this assumption is as follows. In the mass column count a three by one, sevens and eights by two, and a fifteen by half the lower end of its active turn. This is additive in the expansion in bridge25_series/double/TWELVE.md §1, which we use only as an auxiliary graph.

| symbol | vertices | threes | sevens and eights | fifteens | mass |
|---|---:|---:|---:|---:|---:|
| P | 5 | 5 | 0 | 0 | 5 |
| p | 5 | 1 | 4 sevens | 0 | 9 |
| H | 9 | 0 | 9 sevens | 0 | 18 |
| I | 9 | 1 | 8 | 0 | 17 |
| J | 9 | 2 | 6 sevens | 1 | 17 |
| T | 10 | 2 | 8 | 0 | 18 |

A fifteen in U uses its exceptional turn and hence has degree two in U. Indeed its only possible small cycle J has maximal lower sum 34, which loses two on the ordinary turn. A cycle outside this list has mass at least 33. These statements concern the actual graph before arbitrary choices of expansion lengths.

Two distinct meeting cycles share at least one edge by subcubicity. The pentagons are pairwise disjoint. Otherwise an excursion from one off another uses at most four edges. Its two closures have at most eight vertices, with lower sum at most 32 and therefore upper sum below 32 by H1. Both must be pentagons, impossible by their opposite parities. A chord of any pentagon would also give a shorter cycle.

Take a nonpentagonal small cycle meeting a pentagon and an excursion from it off the pentagon. Both closures have mass at most 18+9<33, so both are small. Neither can be a pentagon by disjointness. They must have orders nine and ten by parity. Thus the shorter arc has two edges and the longer three. The presence of a T rules out both a fifteen and the pentagon P. On p the longer passage must gain one three over the shorter one, since the nine has at most one three. Thus both endpoints and the shorter arc are heavy, the longer arc contains the light vertex strictly inside, and the shorter closure is I. The exterior path has seven edges and interior mass 17−6=11. Counting its two endpoints gives mass 15. Two excursions on the same small cycle are therefore impossible.

Open each pentagon to a tree, on p by deleting one edge incident to its light vertex. Both possible short paths in p are retained. In cyclic coordinates 0 through 4, with 0 light, they have endpoints 1,3 or 2,4. All small circuits traversing p are now represented by their I choice. In particular no one of them can meet two different such pentagons. Changing just one of those passages would increase its mass from 17 to 18 and still leave the second short passage, impossible since an I is forced at that second passage. More explicitly, selecting the shorter paths at all visited pentagons is always possible by disjointness and single visits, and increasing both by one then gives a forbidden small cycle of mass 19.

## 2. The classes on the remaining support W

After these openings let W be the union of the remaining small cycles. Work in the expansion of TWELVE. By the mass windows there, the shortest band contains exactly the surviving small cycles, of masses 17 and 18. We use only §1 and the tight-ear geometry of §2 of W16. In particular two edges in an adjacency class lie on a common short cycle of that class. Distinct meeting classes have connected tree intersections, and all classes in a component have a common vertex. In a class, a longest short cycle of mass c and its tight ears cover the support. The starts and ends of these ears lie in separate marked intervals. Their two endpoint displacements sum to at most c−16.5, and if one endpoint agrees the shared initial or final length is at most (c−17)/2 by the inequalities there.

Consequently a class is a single circle or a theta with all three pair cycles small. Indeed two ears with distinct ends on both sides would have displacement sum at least two, impossible since c≤18. Two ears sharing an end share at least one full edge of length at least one by subcubicity, also impossible. For equal terminal pairs the connected-intersection argument of W16 already precludes distinct ears. These conclusions pass back to H since a fifteen in the support uses just its one fixed path.

In a theta, because every arm belongs to two cycles, the three orders sum to an even number. So there are three T cycles, or one T and two nines. In the first case the arm lengths in edges are 5,5,5. If b counts light branch vertices and a_i counts light internal vertices on arm i, then b+a_i+a_j=2 for each i≠j. Thus both branches are light and all arm interiors heavy, or both branches are heavy and each arm has one internal three. Denote the two types by TTT3 and TTT7.

With one T and two nines the arm lengths are 5,5,4, the T using the long arms. A fifteen, if present, is internal on the four-edge arm and occurs in both nines. Both nines are then J, with precisely the same equations for the threes as above (types TJJ3 and TJJ7). Otherwise the nines have at most one three each. Since the T has two, each long arm has one internal three and the four-edge arm including both ends has none. The nines are both I (type TII).

In each p crossed by W only one of the two candidate exit pairs can occur in a single class. Otherwise the two-edge property applied to the exits at 1 and 2 would force a short cycle using a forbidden pair. Within that class the crossing therefore uses an unbranched path of two edges. It cannot be used by two distinct classes because two such I cycles sharing an edge have sum of mass at most 32 and would be adjacent. The two different candidate pairs also share the middle edge. A class cannot use two distinct pentagons by the two-edge property and the single-pentagon test in §1.

Thus to restore a crossed p, start at a single I using a two-edge path of heavy vertices, or at the short arm in a TII. Indeed both cycles containing the path in a theta must be I. In the TII the two ends of this path are internal positions on the short arm, because they have degree two within the class. Add a three-edge path between the ends, with one internal three and one seven. These yield the types PIT and PTII. The restored support contains the whole pentagon, and this restoration supplies exactly the possible missing portions of the small-cycle support at p.

## 3. Loose contacts

Two cycles from distinct classes which meet have a common path of mass length at most (18+18−33)/2=1.5, by W16 and the mass gap. Thus they share only one edge. The same holds for the whole classes by the two-edge property applied in each. Each such contact edge has at least one light end. It is internal at both ends in each of the two classes, in the sense that each end has degree two within that class. If it were trivalent there the other class would use a second shared edge.

There cannot be three classes in a component. They would have a common vertex v. Three classes cannot share one edge since at one end two of them would also share a continuation. Thus their three turns at v are distinct. Use one small cycle through the turn in each class. Their binary sum follows the three exterior arcs between the neighbours of v and is a simple cycle, since every pair intersection is exactly the one shared edge including its ends. At most one of these cycles has mass 17, since two such cannot share an edge across classes. The sum has mass at least 17+18+18−2·3·1.5=44, and below 65, impossible.

Every I is excluded from contact since at mass 17 contact requires a unit-length edge, joining two threes. In TII each edge is on an I. In TJJ each edge is on a J and no J there contains consecutive threes, by the arm descriptions above. In TTT3 every edge touching a three meets a branch. A singleton H has no three. Thus possible sides are singleton T, singleton J with adjacent threes meeting along their edge, and TTT7 with a contact internal to an arm. Two J sides are impossible. The earlier restored p cases therefore meet no further classes. Restoring them cannot introduce a new contact. The other vertices internal to the added path have no surviving W exterior edges, by the exit-pair description. This exhausts the components of U.

## 4. Signed contraction at the nonisolated components

Call a nonisolated component L. Its rank a is at most four. The graph H has rank at least six, so L is proper, with at least two exits by bridgelessness. Treat an exit as a degree-two vertex of L carrying one exterior edge, including the possibility that this edge returns to L. Each degree-two position is a potential exit, the others being ports.

Contract L to one vertex in the S assignment of DENSITY. For each pair of potential exits list all simple paths in L between them, including their ends. Give all eights the temporary upper weight seven and retain the other upper weights. In each list of upper sums the largest step between consecutive distinct values is at most 57 by the finite check below. At most four eights in a diagram have been lowered. Indeed a single T has at most one, J has none, TTT has at most one since any two of its positions lie on one T, and in TII all except the three internal positions of the short arm lie on T. A restored p uses only sevens among its heavy vertices. For PIT all heavy positions outside T are on p. The two sides of loose contacts together have at most two eights. Thus the actual upper sums admit an order with step at most 61, which is below 67.

A simple exterior quotient cycle lifts using any one path per visited L. Such a lift contains an edge outside U so is never small. Its gap satisfies 2k<a≤b<4k with k≥32. The same holds for the simple circuits in the separated trees and the recombinations of STARCOST when they use a contracted region, with fixed disjoint passages at recombined cuts. Changes of one path cannot jump between gaps since b≥3a/2 in every lift and the jump from 4k−1 to at least 3(4k+1)/2 exceeds 66. The steps just proved apply also to a quotient loop, where the two exits are distinct by simplicity and subcubicity. Consequently the sum of minimum lower costs and the sum of maximum upper costs remain in a common gap.

For each path upper-bound its lower cost by two at each three, four at each seven or eight and six at a fifteen, using only four at a fifteen endpoint because the exterior turn is ordinary. Set W_ij equal to twice the smallest such lower cost minus the largest temporary upper cost. This bounds the required passage cost w_ij from above.

For PIT only, decrease W_ij by max(0,2h−1) where h is the number of heavy endpoints. Indeed p and I each tolerate at most one soft heavy turn. Their two branch vertices are sevens since both belong to p. At either branch at least one of the two different turns on p and I is soft. This uses the entire allowance, so every nonbranch heavy position is hard on its circle. At a seven endpoint both exterior turns therefore have lower cost three, saving two in the doubled lower cost. At most one heavy endpoint can be an eight since every possible eight lies on T. Such an endpoint instead saves one through its actual upper weight on every path. This proves the improvement used for PIT.

## 5. Payment check

Take an incidence y_v+1/2 at each actual exit, with y_v integral. It suffices to impose

    y_v+y_u+1 ≥ W_vu

on all potential exits. The signed saving times 162 plus the sum of the d charges of DENSITY, less 1472a, is bounded below by starting with −162−1472a and adding the following entries. The column labelled 7 covers both sevens and eights.

| position | 3 | 7 | 15 |
|---|---:|---:|---:|
| branch | 168 | −156 | −662 |
| exit | 168−162y_v | −156−162y_v | −662−162y_v |
| port | 563 | 122 | −480 |
| additional for a port removed from later support | 184 | 368 | 552 |

The branch row is d(v)+162s_v. The quotient contribution is 1+Σ y_v. At a port the third row lower-bounds d(v)+162s_v using its actual lower end. The fourth row includes the saving of 184 per unit of mass absent in all later bands. The combined third and fourth entries are valid even at a soft port. For instance for an eight with lower end three they total 490, while the true payment is 586−324+276=538. For a seven with lower end three the true payment is 470−162+276=584. The fifteen in L necessarily uses the hard turn.

If W=max W_vu≤−16 take every y_v=floor(W/2). All changes from port to exit increase payment. Starting from all ports add at least the two smallest increases. With any port present, choose an edge at one port for the opening, gaining at least 184. This edge of L is a nonbridge in L and we can finish opening L to a spanning tree. Also check the case of all exits with no such gain. This gives the stated positive margins below.

Otherwise each remaining diagram is a theta. Use initial y_v=max_{u≠v} floor(W_vu/2). In decreasing order of these initial values lower each y_v to max_{u≠v}(W_vu−y_u−1). Pair inequalities are preserved and checked explicitly. On each arm take all possible exit subsets of its interior and compute the total payment and the largest consecutive port-run value using the fourth row. Delete at a largest run on each of the two arms with largest such values, deleting any edge on that arm for a zero value. The remaining graph of L is a tree, and every chosen port run is absent from all surviving cycles. An entire arm may be a single edge with empty interior. The checker groups arm subsets with the same largest run value and same exit count truncated to two, keeping the minimum payment. Combining three arms and requiring at least two exits checks all placements.

The local checker uses only exhibited signed weights and the actual opening. There is no replacement of the graph of the hypothesis H3.

## 6. Reproduction and conclusion

The constructor overlap.py uses row 7 to stand for either heavy weight 7 or 8. Its bases enumerate the arm words in §2, including the choice of light positions and the special fifteen. The two-pentagon symbols PIT and PTII mean one restored p at the specified class. For a loose contact it marks an oriented interior edge on each allowed side from §3 and identifies the two marked edges preserving their row symbols. For adjacent light ends it includes both orientations. The symbol adjT denotes a T with adjacent threes. Permuting equal-status arms and reflecting or rotating a single circle are allowed since their eventual assignments are free. Isomorphism deduplication preserves all vertex symbols, including the two ordered marks where present. The hash comparison is used only as a filter before exact isomorphism.

From this directory use

    python3 -IB contact_cost.py

The checker runs in two orders, changing the vertex labels and the tie order in the incidence assignment. The counts are 811 diagrams in each order. There is no test over orientations of the original turns because the pair bounds already include all orientations. The table gives the largest temporary upper step and largest W per type and the minimum surplus beyond the rank cost. The full output is contact_cost.log.

| type | diagrams | step | W | margin |
|---|---:|---:|---:|---:|
| PIT | 6 | 49 | −1 | 170 |
| PTII | 10 | 49 | −20 | 97 |
| TII | 6 | 49 | −20 | 1440 |
| TJJ3 | 2 | 49 | −17 | 514 |
| TJJ7 | 30 | 53 | −21 | 1603 |
| TTT3 | 1 | 48 | −16 | 914 |
| TTT7 | 10 | 52 | −20 | 2003 |
| TTT7_TTT7 | 465 | 52 | −48 | 4712 |
| T_T | 28 | 52 | 3 | 926 |
| T_TTT7 | 210 | 52 | −26 | 2247 |
| adjT_J | 4 | 57 | −5 | 1634 |
| adjT_T | 7 | 52 | 3 | 1436 |
| adjT_TTT7 | 30 | 52 | −27 | 2571 |
| adjT_adjT | 2 | 56 | 3 | 1436 |

Now combine these payments with the isolated small circles. For P use PUREPENT, for p use ONEPENT, for H the clean-circle estimate of HEAVYCIRCLES, for I use ONENINE, for J use TWOTHREE and for T use TENS. Use the S_int comparisons on exactly those circles in the earlier proofs and TENS where called for. Other components can remain unchanged in this second assignment. The stars and multiple visits are handled simultaneously by STARCOST. A circuit with no visit to a contracted region can use the original signed inequality directly, including a small cycle itself. A node in a tree with at least one cut and each recombination does meet such a region. All these lifts therefore have k≥32. Each exterior edge retains an alternate route because the replacements are connected. Discard any positive joining edges which are bridges in the signed comparison. Apply the signed rank inequality component by component as in PUREPENT.

In either signed quotient the remaining rank is at least one, since every contracted component has at least two exits and contributes a connected tree with total degree excess g−2. If nothing is contracted the original graph has rank at least six. In S_int each proper contraction has at least four exits, so rank at least two holds there. The only possible loss of 162 in S for rank one is absorbed by 116+70E>162. All actual band openings are on disjoint components of U, and all local estimates pay at least 1472 times their rank. Their subsequent mass discounts pertain to disjoint regions. Thus the comparison of DENSITY gives a contradiction. This proves the claim.
