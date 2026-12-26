# An isolated scale-32 cycle with at most two highs

Proposed proof and local computation, 25 December 2026. This note uses the reductions DEGREE_CLASS through DEGREE_PRICE in [bridge25_unbounded](../bridge25_unbounded/INDEX.md), including their inputs. The new reductions are pending review. All ordinary vertices here are heavy. A high is counted with its degree in H.

## Claim and limits

Call a scale-32 cycle isolated if **no edge** belongs to another cycle of scale at most 32 in the original H, before any opening. In particular it shares no ordinary vertex with such a cycle, since ordinary degrees are at most three. It may share highs. Call a two-high cycle balanced if each high-to-high arc contains four ordinary vertices.

Suppose there are at least two highs. Make the scale-8 and scale-16 openings of DEGREE_PRICE. If every surviving scale-32 cycle is isolated and none is a balanced two-high cycle, the instance is impossible. More precisely, in equation (3) of [DEGREE_PRICE](../bridge25_unbounded/DEGREE_PRICE.md), each such isolated cycle can be opened for one deletion using strictly more than 131/4 units of the right hand side. All these contributions are simultaneous, including in the presence of other, unpaid cycles. A balanced two-high cycle is also covered whenever the direct resources listed below suffice.

This does not settle the intersecting classes, all balanced cycles or instances with ordinary light rows.

## Local data

Use the original metric mass 1,4,4,6 at a high, seven, eight and fifteen respectively. Let t count highs and u ordinary vertices on a cycle. Among the latter let i count fifteens and j eights. At scale 32,
$$4u+2i+t>32,\qquad 7u+8i+t+j\le63,\qquad t\le u.$$
For t=0 this forces nine sevens. For t=1,2 there are eight ordinary vertices with i=0, at most $7-t$ eights and at most $t-1$ turns of lower end three. Indeed the actual lower end exceeds 32. For t=3 there are either seven ordinary vertices with one fifteen, or eight ordinary vertices without one and at most four eights.

On each cycle reserve $81/16$ per high incidence, $7/4$ per cubic seven, $17/4$ per eight port, six per fifteen port, $127/4$ per cubic fifteen and 14 per port seven or eight at a lower end of three. Use twice the loss of mass at its ordinary vertices on deleting an edge. At a port one can delete an incident edge for at least three mass units. A cubic seven taking its exceptional turn loses at least one by deleting an incident cycle edge. Indeed it is left with a turn of lower end three. Additional deletions do not increase the remaining mass. These resources are disjoint between cycles and from the earlier openings. Do not use the fall in the high degrees.

For $t\ge4$ the high incidences alone give at least $81/2$. For $t=3$ they give $243/8$. A fifteen suffices to finish. Otherwise a port suffices, or there are at least four cubic sevens with at most two lower-three turns, so one may delete at a cubic seven on its exceptional turn. These payments exceed $131/4$.

For smaller t we also use six times the new gain in signed surplus. This is a separate contraction argument, independent of the deletions that determine mass loss.

## Passage convention

The new contractions include the isolated zero-high and one-high circles and the **unbalanced** isolated two-high circles. At any ordinary vertex of one there is at most one exterior incidence, called an exit. The two terminals of a through passage can be ordinary exits or distinct highs. Include the terminals. At an ordinary terminal use the turn toward the exterior edge. For two locations i,j let
$$
 w(i,j)=2\min(a_1,a_2)-\max(b_1,b_2),\qquad \phi(i,j)=1-w(i,j)
$$
using the lower and upper sums on the two arcs. If both exterior contacts are at the same high, just keep that high at cost one.

Changing the choice on one of these circles keeps every lifted simple cycle in a common dyadic gap, provided both choices are simple lifts and use an edge exterior to that circle. In fact each lift uses one of its edges and is different from the circle. By isolation it has scale at least 64. At any scale P, the upper length is below $2P$ and at least $8P/5$ by FREETRI. Thus two different gaps have upper lengths differing by more than $6P/5\ge76.8$ for the smaller P. Changing arcs changes the upper length by at most 63. Consequently separate extrema can be used. Changes at earlier small regions use the original proofs there. This argument requires neither the two local intervals nor their union to be an interval.

## No high

Write m for the number of exits and F for the number of turns of lower end three. Here $m\ge2$ by bridgelessness and $F\le3$. Collapse the circle to a new node, initially paying half a unit per incidence. Discount three on each exit with a lower-four circle turn and one on the others. Indeed the shorter path contains at most five vertices, and the longer at least six. Each lower-four exit reduces the upper bound 20 on the shorter lower sum by one. Hence the score is at most $-2-2r$ where r counts lower-four exits among the two. The charge after discounts is $-1-2r$.

Each supervertex contributes one before discounts in the surplus (sum of charges minus half the degree excess over two). Thus the change from the old ordinary contributions to the new ones gives
$$G=8+m-2F\ge 2+m.$$
For $m\ge3$ this and the cubic sevens pay at least $6\cdot5+21/4$. For $m=2$ one also has a port, giving at least $24+7/2+6$.

## One high

Index the high by 0 and the ordinary vertices by $1,\ldots,8$ cyclically. Each ordinary turn on the circle has lower end four. For pairs $(i,i+4)$, $1\le i\le4$, we have $\phi\ge0$. Indeed both paths have five ordinary vertices. With v eights at their two ends the lower sums total $37+v$, and the larger upper sum is at least $36+v$. At all other pairs of ordinary vertices $\phi\ge11$. One path uses at most four ordinary vertices, the other at least six. The shorter lower sum is at most $17-(2-v)$ and the longer upper sum at least $42+v$. At the high and one ordinary exit $\phi\ge4$, since the smaller ordinary count is at most four and the larger at least five, with a lower saving of one at a seven or an upper increase of one at an eight. Except at positions 4 and 5, $\phi\ge 19$ by the same calculation with three and six.

Merge the circle into its high. If both exits of a pair exist, discount five on their binary XOR. Also give opposite linear discounts $-1,+1$ to the far and near positions in a pair of distances four and one from the high, and zero in the other pairs. Thus when exactly one exit of a pair is used its net discount is four, five or six. The only two possible sixes are 1 and 8. Their joint passage has $\phi\ge12$ directly from their short path through the high and long path through all eight ordinary vertices. When both exits of the pair are used the net discount is zero. If only one exists, give it a linear discount of four.

A zero XOR is omitted. It instead gives two units in the rank comparison below. The old surplus contribution of a pair is at least $-2$ for two exits, at least $-1$ for just one and nonnegative for none. Thus every pair gains at least zero, and a single or a nonzero XOR gains at least three. At least one occurs. Use a shortest path in H minus the high from the eight ordinary vertices to a neighbour of that high outside the circle, and close via the high. There is no chord from the high to the circle, as closing the chord by the shorter arc gives a distinct small cycle sharing edges. The projected even set uses just one exit of this circle. Survival of its nonzero coordinate or XOR is checked below.

The gain $G\ge3$ and two high incidences give $18+81/8$. If there is a port, its mass loss suffices. Otherwise at least two cubic sevens and one unit of mass loss give at least $18+81/8+7/2+2>131/4$.

## Two highs, unbalanced

Number the ten vertices cyclically with highs at $0,l+1$ where $1\le l\le3$. A passage from high to high has $w\le-9$, because it has lower cost at most 14 along the shorter arm and upper cost at least 37 along the other arm. Merge the two highs and the entire circle into one node. We need no explicit discount for a passage between its two highs.

List the eight ordinary positions in cyclic order and pair positions four apart in this list. Compute $\phi$ as above, allowing a fictitious exit even at a port (complete its allowed row). At each ordinary i set
$$
 c_i=\min(4,\phi(i,0),\phi(i,l+1)).
$$
A single present exit with partner absent receives linear discount $c_i$. For a pair i,j of present exits set
$$
 d=\min(2,\phi(i,j),c_i+c_j-4),\quad
 r_i=c_i-2,\quad r_j=d-r_i.
$$
Give these exits linear discounts $r_i,r_j$ and their XOR a discount of two. Thus a single use gives at most $c_i$ or $c_j$, and the joint use gives exactly $d$. Distinct nonpartner ordinary exits have $\phi\ge8$ as checked below. The rule covers all passages. Negative linear discounts are allowed.

The gain G is one for merging the highs, plus the old ordinary surplus contributions, plus the sum of the linear and XOR discounts. Count two also for a zero XOR, using the block argument below. An ordinary exit had contribution $-1$, a port $2a-b$ with its actual active turn. Use all the direct prices in the first paragraph and $6G$. There is a loss of at least one ordinary mass unit, since without ports there are at least three sevens and at most one turn of lower end three. With ports take the largest port loss instead.

The finite test [isolated.cpp](isolated.cpp) uses these formulas in quarter units. At an ordinary position there are six oriented states. A seven with a lower-four turn gives exterior lower ends $(3,3)$, a seven with a lower-three turn gives $(3,4)$ or $(4,3)$. For an eight these lists are respectively $(3,4)$ or $(4,3)$, and $(4,4)$. Select all oriented assignments with at most five eights and at most one lower-three circle turn. Both arcs use the clockwise exterior turn at their start and the counterclockwise turn at their end when oriented clockwise, with the choices reversed in the other direction. Check the nonpartner inequality, the two crossing caps and the pair sum. Then try all 256 possible exit masks, without using any further feasibility exclusions. This includes all port orientations.

| l | oriented assignments | masks tested | minimum before mass loss | final minimum | control failures |
|---|---|---|---|---|---|
| 1 | 36,777 | 9,414,912 | 198 | 220 | 12 |
| 2 | 36,777 | 9,414,912 | 181 | 203 | 18 |
| 3 | 36,777 | 9,414,912 | 123 | 145 | 104 |

All final minima exceed 131 in quarter units. As a control, underpay the additional two per full pair by one. The last column counts inputs failing that stricter comparison. The two orders reverse the shorter-arm list, vertex and state recursion, direction of the first arc and mask traversal. See [forward](isolated.1.log) and [reverse](isolated.-1.log).

    clang++ -std=c++17 -O2 isolated.cpp -o isolated
    ./isolated 1
    ./isolated -1

## Simultaneous use of these gains

We give details because contractions used for the surplus are made on H itself, before opening any band.

1. Start with the first collection of DEGREE_JOINT, adding the new isolated zero-, one- and unbalanced two-high contractions. The only new connections between different highs are the unbalanced two-high circles. The incidence graph joining the contracted pieces to their highs is still a forest. Otherwise take a shortest incidence cycle. Two consecutive pieces can meet only at a high, and on a shortest cycle any choices of paths between successive highs are internally disjoint. In the case of just two pieces sharing several highs one piece is a new two-high circle, so there cannot be a third common high. Earlier passages between distinct highs have $w\le-5$ by FREESHORT and the new ones have $w\le-9$. The paths give simple circuits using a new piece, with all choices in a common gap by the passage rule above. Thus the combined score would be negative. This proves the forest assertion. The argument includes pieces sharing only one high, without any upper bound on its original degree.

2. The paths through any one contracted component follow the unique tree route. At internal highs subtract one for the duplicated fixed unit. Each new passage pays the indicated discounts, and any earlier negative branch terms remain the same on the earlier path. A passage between two different original highs within a new merged node still admits the estimate $w\le-5$. This last fact is needed for the *actual* lifted passage, independently of whether its assigned charge was weakened to one. The same short-arm and double-arm contradictions as in DEGREE_JOINT apply before inserting virtual edges. For example, two formerly separate bundles producing the same high pair give two ordinary arms with total internal score at most four, and at least one merged passage of score at most $-5$, with the other at most one. Thus the ordered supervertex construction and the two-colouring can be used without identifying endpoints or duplicating a pair.

3. Perform the second collection of DEGREE_JOINT, with the same cut-pair deletions. The extra ordinary vertices were disjoint from all those arms. Hence each connected new piece is wholly on one side of each pocket cut. Projection of an original even set preserves all our ordinary exit coordinates through the initial contractions and virtual replacements. If a pair term was nonzero, it remains so through each cut-pair edge deletion. Indeed the pocket bypass and its virtual edge have zero value on that term when its site is outside the pocket, and the other bypass does so if it is inside. Neither cut edge has its pocket-side incidence at our ordinary vertices unless the entire piece lies in the pocket. The bypass argument only needs the zero value on one of the two closed bypasses. A surviving exit itself lies on a cycle by the nonbridge argument there. The same proof for old branch terms is unchanged.

4. The cycle cuts in DEGREE_JOINT add linear charges and cannot increase the total of the new negative XOR terms on the two children. The location in the original incidence tree is recorded for all exits. As in that proof, an omitted supervertex has both of its implicated contacts at the same original high. No new passage is required there. At each retained visit use its unique tree route and choose paths inside the constituent pieces. Distinct portions have disjoint ordinary vertices, and a common high is retained and charged once. Pocket switches keep the new ordinary passages. Thus the earlier adjusted-cost induction remains valid with the preceding local bounds. For a quotient loop using a new piece the two distinguished terminals are still distinct, or the loop uses just a single high and no passage there. A traversal using an arc of a new circle lifts to a simple cycle also using an exterior edge of that circle. Therefore the common-gap argument applies even at loops.

5. The final rank is positive. Relative to DEGREE_JOINT each of our circles reduces the rank by one and they are disjoint in their ordinary vertices. In the degree count of that proof, each zero-high circle has at least two ordinary exits. A one-high circle has at least one and two high incidences. A two-high circle has four high incidences. In $q\ge1+(\text{ordinary cubic count})/2+K/4$ these pay at least one per additional deletion. As before, bridges can only be virtual edges of nonnegative charge. At any new supervertex, the contribution before discounts is one independently of its degree by subtracting half the degree excess. This proves additivity of the local gains apart from the claimed treatment of zero XORs.

## Paying for zero XORs

Discard bridges for this paragraph. Split the remaining graph into cycle blocks, including loops as separate blocks and using the ordinary block convention for a parallel pair. A block of rank r contributes at least $r+2$ by restricting to its even subspace. In rank one use the cycle lower bound three, and in higher rank the integer rank lemma. The sum of the restricted totals is no greater than the unrestricted total since edge costs are counted once and a nonzero negative XOR term can be counted in several restrictions. Every nonzero term occurs in at least one restriction, by decomposition. Thus each block beyond the first supplies two more units.

At a supervertex a pair of exit incidences with zero XOR occupies a block containing precisely these two incidences there. Indeed any other incidence of the same block at this vertex could be paired with just one of them on a simple cycle. This also handles two ends of a loop. Distinct such pairs at the same vertex occupy different blocks.

We check that at each charged supervertex there is at least one further incidence after discarding bridges. A one-high circle supplies this by the nonzero exit argument already given. If the tree includes an earlier triangle or pentagon it supplies an ordinary exit by 2-connectivity, distinct from the new pairs and still a nonbridge. If any incident cut-pair bundle is selected, a moved cut exit at this end also supplies a retained nonbridge.

In all remaining cases the tree is composed of pieces with at least two high contacts each. Choose a leaf high x. Its sole incident piece uses only two edges there (in an ordinary-ended theta the highs are internal on arms). Pick a further edge at x. In H minus x its far end can reach the rest of the contracted tree. Stop on first entry and close inside the tree to x. For an edge directly into that tree use that edge itself followed by the internal connection. In the resulting even set the chosen edge is the only exterior incidence at x. If it is retained, it gives the extra incidence at x. If the far end is also a new paired exit, the incidence at x is still distinct, and its block cannot be one of the two-incidence blocks counted above. If the edge belongs to a selected bundle, then, unless a moved exit at this end already suffices, the whole bunch of arms has no exit at this end. The virtual coordinate is then the parity of these original arm incidences. It is one on our projected set, so the virtual edge is a nonbridge before cut-pair removal. This virtual edge is not a cut-pair edge by the earlier check. The bypass replacement preserves it as a nonbridge. In particular a virtual bridge cannot be the sole uncounted incidence in this argument.

The block incidence forest now gives at least $1+\sum z_v$ cycle blocks, where $z_v$ counts the new zero pairs at v. Indeed each such v belongs to at least $z_v+1$ blocks and the sum of the excesses over one in the block forest is at most the number of blocks less one. This pays for all missing pair terms together, at two units each.

## Conclusion

The argument holds at every allowed two-colouring of the earlier bundles. Average as in DEGREE_JOINT, retaining the stated two-unit treatment of each zero pair. The new gains therefore enter $S-3-G_1-G_2$ in DEGREE_PRICE simultaneously. The uniform bound on the one-high gains uses only the existence of one nonzero term at each circle. For the two-high gains it is immaterial which pairs are zero.

If every remaining scale-32 cycle is of a covered kind, take one deletion on each as specified. For $R_{32}\ge1$ the right side of (3) exceeds $-3/4+(131/4)R_{32}$, hence exceeds $32R_{32}$. If there is none, use the last paragraph of DEGREE_PRICE. This proves the claim under the stated inputs.
