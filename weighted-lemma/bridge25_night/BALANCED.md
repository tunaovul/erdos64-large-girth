# Balanced isolated circles at scale 32

Proposed extension, 25 December 2026. Use [ISOLATED](ISOLATED.md) and its inputs in [bridge25_unbounded](../bridge25_unbounded/INDEX.md), with the distinct-arm correction in FREEARM and FREEALLARM. Here all ordinary rows are heavy, with arbitrary number and degrees of the highs and at least two highs.

**Claim.** The isolation condition alone on every surviving 32-cycle suffices in ISOLATED. This now includes balanced cycles with two highs separated by four ordinary vertices on each side. The estimate is local to each isolated 32-cycle even if other cycles remain to be treated. Isolation is in the original H relative to all other cycles of scale 8, 16 or 32. Intersections at highs alone are allowed.

## 1. Direct terms and the replacement

Number a balanced cycle C from 0 to 9 with highs at 0 and 5. It has eight ordinary vertices, all sevens or eights, at most five eights and at most one lower-three circle turn. Use $w(i,j)$ and $\phi(i,j)=1-w(i,j)$ from ISOLATED, including both terminals. Two high terminals give
$$w(0,5)=6-2F-\max(j_1,j_2),$$
where F counts the lower-three turns and $j_1,j_2$ the numbers of eights on the arms. Any nontrivial passage has a common gap for both choices of arc by isolation. This works also for two disjoint passages changing simultaneously on C, provided both choices lift simply using exterior edges. The change in upper length is still at most 63.

In quarters of the DEGREE_PRICE unit pay directly
$$81+7a+17p_8+56(z+e)+8L.$$
Here a counts cubic sevens on C, the port counts are restricted to C and L is the largest ordinary mass loss from deleting one cycle edge. At a cubic use four minus the lower end of the turn using the other cycle edge and the exit. At a port lose its active lower end. Use zero at the highs. If the amount exceeds 131 no further payment is needed. These resources are disjoint from earlier payments and other isolated cycles.

Work after the first collection of DEGREE_JOINT and ISOLATED, before replacing directed bundles. The high locations remain distinct. In fact each earlier connection between distinct highs has actual passage score at most $-9$. An unbalanced six-cycle gives at most $2\cdot6-23=-11$, an ordinary-ended theta at most $-12$, an unbalanced ten-cycle at most $-9$. Sum along the tree and remove one per repeated high. If the two locations merged, one balanced arm would close this route adding at most four, impossible. Two distinct bundles, old and new included, cannot have the same pair after merging if an identification of distinct highs is required. The two chosen arms add at most eight and the end costs are at most $-9,1$, contradicting the cycle score bound three. The lifts are simple since a single arm has no internal high and merged end pieces are disjoint. With both original ends identical, a new arm and an arm of the other bundle give a different cycle of lower sum at most 34 sharing an edge with C, forbidden by isolation and H1. Thus pair uniqueness is preserved. This still works with the enlarged pieces of DEGREE_EXTEND, whose distinct-high comparisons give at most $-16$.

The ordinary replacement keeps the two supervertices and adds one virtual edge between them. Its signed edge cost is $J-1$ where $J=\max(1,w(0,5))$. This is a correction of $J-2$ to the basic edge cost one. Including the outer half-incidences gives allowance J. Move exits to the supervertices at their original high locations as follows.

Call two ordinary positions opposite if they differ by five. Mark a pair if both have exits and their XOR vanishes on the cycle space of H. The edges are distinct since a chord gives a different small cycle sharing edges. They form a two-edge cut. Each lies on a cycle and a path avoiding both between the ends of one would distinguish their coordinates. The component off C after removing these edges is the pocket.

Move both marked ends to the **same** high, say 0. Discount $\phi(i,j)$ on one linear edge term, of either sign. They stay a cut pair. A simple cycle using one must use both and is in the pocket except at this visit. The other end supervertex is outside it. It can therefore use either arc on C for this passage. There is a further gain of two by the block count of ISOLATED. In §5 a special rule instead keeps two specified pairs across the highs.

## 2. Weak costs

Normally assign positions $1,2,8,9$ to 0 and $3,4,6,7$ to 5. In an alternative used only with the marked pairs $(1,6),(4,9)$ and all exits present, assign $2,3$ to 0 and $7,8$ to 5. Forget marked positions in listing unmarked exits but retain their original row costs on all arcs. On each arm the direct routes from opposite assigned ends use disjoint portions.

For an unmarked exit take the true score $q_i$ of the direct path to its assigned high excluding the high. For the farther of two positions assigned to the same high on the same arm increase the cost if needed so
$$1+q_i+q_j \ge \text{true score of their direct segment}.$$
The segment uses the two exterior turns and omits the high. Apply this increase even for a fictitious nearer exit using its specified row completion. This proves the direct comparison for two exits continuing to the same high, using their direct segment on one arm and the path via the high on different arms. The rule includes the alternative assignment where the two available positions on each side are consecutive along one arm.

## 3. One direction

Colour the supervertices independently A or B as in DEGREE_JOINT. On opposite colours try the orientation with A high x and B high y. Skip a rejected certificate or one with negative gain. The special rule in §5 is independent of colours.

For a pair of opposite unmarked exits $i,j$ on A,B respectively choose integers
$$u=\max(0,w(i,j)-J-q_i-q_j),\qquad c\ge0.$$
Add $q_i+u-c$ to the edge at i and $q_j+c$ at j, with coefficient $-c$ on their XOR. Both present give total correction $q_i+q_j+u$, covering direct use and the passage between them with a virtual edge. B alone gets $q_j$. A alone has correction $-p_i$ with $p_i=2c-q_i-u$. For a single exit with absent opposite use $q_j$ on B and choose a linear correction $-p_i$ on A.

An unmarked A exit is active if used without its opposite. An active exit is attached if its virtual edge is used, and pending otherwise. A pending exit requests its B end. In the adjusted cost subtract an additional $b_*=\max(0,2J-3)$ for each attached active A exit. This is only for the cycle induction. Require
$$
\begin{array}{rl}
 w(x,j)&\le J+q_j\quad(j\text{ on B}),\\
 p_i&\le J-1-b_*+\phi(i,y),\\
 p_i&\le J-1-b_*+\phi(i,j)+q_j\quad(j\text{ on B, not opposite}),\\
 p_i&\le\phi(i,x),\\
 p_i+p_k&\le\phi(i,k)\quad(i\ne k\text{ on A}).
\end{array}
$$

Only present unmarked exits are tested. The first three bounds and the opposite rule cover an attached virtual edge including one or both outer positions. With neither use J. The fourth covers a single requesting exit to x, using y if needed. The last covers two exits asking for the same absent y at x, including two positions on the same arm. In each comparison $w$ uses the minimum lower and maximum upper over the paths. A location at a high is omitted only if both contacts on the cycle at that end are accounted for by the same replacement.

The gain in S upon selection is
$$
 G=\sum_{\text{ordinary on C}}S_v+2-J
 +\sum_{\text{marked }(i,j)}(\phi(i,j)+2)
 -\sum_{\text{unmarked exits}}q_i
 +\sum_{\text{full unmarked pairs}}(c-u)
 +\sum_{\text{single A exits}}(p_i+q_i).
$$
The old $S_v$ are $-1$ at a cubic and $2a_v-b_v$ at a port. Every high still contributes one before discounts. With $G_0,G_5$ the two gains (zero if skipped), add $6(G_0+G_5)$ in quarters since the surplus coefficient is six before scaling and each orientation has probability one quarter.

## 4. Cycle induction

Apply the cuts of FREEOPPOSITE and DEGREE_BONUS to all directed bundles together. Order first by number of exit incidences present, then by number of pending exits. For a pending exit whose y is visited, split at its x and y, closing both arcs with the unused virtual edge. For a y requested from two distinct vertices, split at these and close the arcs through y using the two unused edges. These are simple cycles. No new exit incidence is introduced, so a child retaining all exits cannot newly activate an opposite pair. A triggering exit becomes attached on its side. An old attached active exit remains so, because a split A vertex had a pending exit, precluding an old attachment there, and B vertices have no attached bonuses. Linear terms add except at inserted edges. Negative XOR terms only decrease the sum on the children.

A new edge type increases the sum of the adjusted costs by at most $2(J-1)-b_*\le1$ in these cuts. The earlier types cost at most two each. Thus a request to a visited y proves cost at least four at its parent. A collision of two requests, at least one new, costs at most three combined, giving cost at least three on the parent. If a collision involves only earlier types apply DEGREE_BONUS. In particular take a collision including a new type first if one exists. The surviving two-request exceptions from that proof use only earlier types.

In the terminal case each requested y of a new type is absent and uniquely requested from one x. There is only one selected bundle on that pair. The direct and adjusted comparisons above give simple lifts for its used exits. In particular when both opposite exits occur without the virtual edge we may take direct routes. No active A exit can remain in this bundle with a visited B end. When two pending exits at x request different ends, take their choices independently and subtract a repeated x. At a merged supervertex use the unique tree route between the two actual locations as in DEGREE_JOINT. A bypassed end uses both contacts of its own replacement at the same original high. Other absent ends consumed by detours are unique. Thus the direct lifts and the independent route choices are simple apart from the prescribed closing vertex. A detached pair uses a passage out of its pocket only through its own circle. The pocket cut confines every other operation on that cycle to its side, as detailed in §6.

The path changes on C preserve the dyadic gap by §1. Other pieces use their own overlap or common-gap comparisons. Pocket switches preserve the same property. Hence the adjusted score of each terminal cycle is at least three. Induction gives this on every simple cycle. Removing the bonuses now preserves the lower bound, and decomposition proves it on all nonempty even sets.

## 5. Four marked pairs

For some full exit masks with all four opposite pairs marked we use a second replacement. Move pairs $(2,7),(3,8)$ to single sites with their block gains as in §1. For $(1,6),(4,9)$ move the two ends to their respective nearest highs, leaving a crossing path through each pocket. Delete the virtual edge. Each of these two pairs gets a linear discount of six in total. Its two incidences occur together. The gain, without averaging, is
$$
 -8+12+\phi(2,7)+2+\phi(3,8)+2.
$$

To check the crossings, start with direct passages to the nearest high. A cycle using one crossing pair and no other crossing of this circle can also reverse the pocket path, connecting its two ends to the opposite highs by the two four-ordinary paths. The two direct connections together have lower sum at most ten including both highs, the two switched connections have upper sum at least 58. Their score allowance $2-6$ suffices. No detached exit can accompany this passage at that node as both incidences of a detached pair must occur together.

If both pairs are used, the direct connections are $9,0,1$ and $4,5,6$. Instead use $1,2,3,4$ and $6,7,8,9$. Each pocket still has its two boundary edges. The two new paths join the two separate pocket paths to one cycle. The direct lower sum is at most eighteen and the other upper sum at least 56. The allowance $2-12$ suffices. Both omitted highs were used only by this replacement at their respective nodes.

These switches can be made after the direct lifts and the earlier cuts. A pocket is attached by just two edges in H. Any other selected connected piece lies entirely on one side, so its switches preserve those boundary edges and whether they are used. The new connections may reverse the traversal through a pocket, which preserves unoriented turns. A visit using a crossing pair survives every other choice. A switched portion with two new connections still uses at least one edge of C and its lift uses exterior edges, so §1 applies to each change. No cost for a common high is duplicated.

## 6. Projection, simultaneous deletions and blocks

A selected circle is connected in the projection before deleting its virtual edge. An original even set projects with all exterior coordinates unchanged. Set the virtual coordinate to the parity of the retained exterior incidences at one of the two locations contributed by the circle together with its two old arm incidences at that high. The analogous parity at the other location is identical by summing the original parity equations over all ordinary vertices of C. This works even for the two regroupings, with both marked ends at one site. In particular it preserves each original high-side parity at a merged vertex.

A marked pocket is still separated by its two boundary edges. Indeed no other replaced piece contains a boundary edge, since each such edge has an incidence at a private ordinary vertex of C. Other pieces therefore operate entirely on one side, even if the far side identifies their own two opposite coordinates on the same boundary. A cycle using a detached pair stays inside that pocket apart from its visit at the attachment site. Its two-terminal lift can be inserted into a simple path on the pocket side because the whole rest of C, including the other high, is outside that side.

For the virtual deletions in §5 we have two disjoint bypasses before deletion, one in each of the two crossing pockets, using both boundary edges of its own pocket. Use one pocket as the designated side and the other as a bypass in the complement. Thus both sides have the same path property as CUTPRUNE §2. In particular, for a virtual edge e being deleted, partition all edges other than e into the pocket with its boundary edges and the rest. Any other virtual edge f in one part has at least one of its two bypass sides contained in that part minus f. To see this in the pocket part, the connected complement together with e lies on one side of the cut at f. In the other part, the pocket and its two boundary edges lie on one side of the cut at f, since a boundary edge can only be a boundary for another piece on the pocket side. This is the same nesting argument as CUTPRUNE. Recursion on the part size preserves both bypasses after all virtual deletions. This includes the old cut-pair deletions.

This reasoning preserves nonbridges on retained edges, by bypassing any removed edge on a path avoiding a prescribed retained edge. Nonzero XOR terms survive as in DEGREE_JOINT. If such a term became zero upon deleting one virtual edge, it would be that coordinate on the then-current cycle space. But one of the two cycles closing that edge by a bypass has zero value on the term. For a term at a different piece take the bypass on the side avoiding that piece, with boundary incidences at the original high matching their virtual location. For a newly pruned piece the only additional discounts are linear on retained edges. The new marked pairs were tested for equality in H and remain cut pairs after projection.

For the extra block count in ISOLATED we must still have at least one further nonbridge incidence wherever two-incidence blocks are charged. For an ordinary selected balanced circle with a detached pair at such a vertex use any unmarked exit moved there. If there is none, take an original cycle containing one specified arm incidence there and an edge at that original high outside both arms. Such a cycle exists since H minus that high is connected. The parity of the detached exits at this end is zero, so the projected virtual coordinate is one. This is an unpruned virtual edge, hence a further nonbridge. For §5 the retained crossing paths supply the further incidences. For the previously contracted circles the same leaf-high test of ISOLATED applies, since an attached balanced replacement supplies a further incidence by exactly this reasoning. An incidence on the other end of an already counted edge is a separate incidence and cannot belong to a two-incidence block at this vertex unless it is itself part of that pair.

The degree argument of ISOLATED leaves final rank at least one. Each ordinary new replacement costs one rank, covered by its four high incidences in $K/4$. Each §5 replacement costs two, with eight additional cubic vertices available. In the signed sum, bridges can be ignored as only virtual bridges of nonnegative cost are possible. The block argument gives two extra units per detached zero pair along with the earlier bonuses. All gains therefore add before averaging.

## 7. Finite check

Run [balanced.cpp](balanced.cpp) with assertions. The two orders reverse positions, states, mask order, first arc and the list of marked subsets. The proof needs only a successful price certificate at each case. For each of the 36,777 oriented diagrams as in ISOLATED try every exit mask. The direct amount suffices in all but 81,004 of 9,414,912 cases. For the remainder try every subset of the full opposite pairs as the marked ones, 727,440 tests. This is a relaxation since no check for the actual existence of the cuts is imposed.

In each direction initialize the provisional $p_i$ at $-q_i$. Check the B inequalities. In increasing slot order replace each A value using the minimum upper bound from §3 including every current partner constraint for the other A positions. For one with an opposite B take the largest nonnegative integral c permitted by this bound, or skip the orientation if none. Later changes must respect all earlier values. For a single take the upper bound itself. At completion all constraints hold by construction. For the usual assignment the farther weak cost uses the intermediate near vertex. For the alternative assignment the farther weak cost uses two intermediate vertices. In both cases take the maximum with the direct-segment requirement of §2.

The control omits the two extra rules and counts failures of the strict comparison with 131. There are 29 per order. Five have every exit present and just the two marked pairs $(1,6),(4,9)$. Use the alternative grouping of §2. Twenty-four have every pair marked. Use §5. Each direction now has zero failures with the following minima in quarter units among the cases requiring a certificate.

| marked count | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| minimum | 145 | 137 | 137 | 137 | 149 |

See [forward](balanced.1.log) and [reverse](balanced.-1.log). The two runs share the evaluator.

    clang++ -std=c++17 -O2 balanced.cpp -o balanced
    ./balanced 1
    ./balanced -1

Thus every isolated survivor supplies strictly more than $131/4$ against a single deletion. The last comparison of ISOLATED now holds for arbitrary isolated survivors. In particular any remaining heavy-ordinary instance has a surviving 32-cycle sharing an edge with another original cycle of scale at most 32.
