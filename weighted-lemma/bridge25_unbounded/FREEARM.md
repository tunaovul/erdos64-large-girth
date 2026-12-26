# A signed bound for simultaneous high-to-high bundles

**Proposed proof.** Work under FREETRI.md with $h\ge2$ highs and otherwise only heavy rows. Take any family of bundles between distinct high pairs, each containing $t\ge3$ internally disjoint paths
$$
                          x-u_i-v_i-y.
$$
Both internal vertices are sevens with exceptional turns on the path. All path interiors are mutually disjoint across the family. A high can be an endpoint of arbitrarily many bundles. We may use the perfect arms of FREEBUNDLE.md. The calculations are in the original $H$.

At $u_i,v_i$ the third edge, if present, will be called an exit at the corresponding vertex. Let $m$ count these exit incidences for one bundle. Then $t\le m\le2t$, since two internal ports in one arm are impossible by (H3). With $S$ as in FREETRI.md we prove
$$
             S\ge 4+\sum_{\rm bundles}(t-1+3m/4).
                                                           \tag{1}
$$

## The reduction with a chosen direction

Colour the highs A or B arbitrarily. Use only bundles joining opposite colours, denoting the A end by $x$ and the B end by $y$. In each selected bundle remove the arms, moving the exits at the $u_i$ to $x$ and those at the $v_i$ to $y$. Replace the arms by a single new edge $xy$, called the virtual edge. All other edges are retained including edges which are exits at both ends. Loops and parallel edges are permitted. The resulting connected graph $J$ has rank $q'=q-\sum(t-1)$ over selected bundles.

Use ordinary signed edge charges as in SIGNED.md, with the following corrections.
* Each virtual edge has two extra units, hence weight three.
* Each exit moved to an A vertex gets $-6$, and each exit moved to a B vertex $-1$.

Each remaining vertex carries its original incidence charges. At a high all incidences, including moved exits, start with one half. We claim the resulting cost of each simple cycle of $J$ is at least three. This requires the proof below, since moving an exit near $x$ can make it much cheaper.

## Pending exits

On a simple cycle call an A exit *attached* if its own virtual edge is used, and *pending* otherwise. A pending exit at $x$ requests the B vertex $y$ of its bundle. For use in induction subtract **five more** from the cycle cost for each attached A exit, obtaining its adjusted cost. We prove even the adjusted cost is at least three by induction on the number of pending exits.

If a request is already on the cycle, cut at $x,y$ and close each of the two pieces by the unused virtual edge $xy$. This gives two simple cycles. Each has fewer pending exits since the one used in the cut is now attached on its piece. No old attached A exit loses its attachment. Indeed the only A vertex split was $x$, with a pending exit, so it had no attached exit on this cycle. The sum of new adjusted costs exceeds the old one by at most $2\cdot3-5=1$. The induction hypothesis proves the bound.

If $y$ is not on the cycle but is requested by two different vertices $x,z$, cut at $x,z$ and close both pieces through $y$ by the two unused virtual edges. Again no attachment is lost, and two pending exits are attached between the two pieces. Thus the sum exceeds the old adjusted cost by at most $4\cdot3-2\cdot5=2$. Induction applies again. This leaves the case when each requested B vertex is absent and is requested by only one A vertex. Two exits there may make the same request.

## Lifts in the remaining case

The following choices lift portions of the cycle to the original graph. Each high contributes one to both interval ends. An exit continued at its original seven into an arm edge uses a nonexceptional turn $[3,7]$. Each intermediate seven along an arm uses $[4,7]$. A B exit when its virtual edge is unused is lifted by its one direct seven on the way to $y$, giving $[3,7]$ and score $-1$ just as charged.

For a used virtual edge include both endpoint highs in its charge, as well as any incident exits from **this** bundle. Do not include any extra turns contributed by exits from other bundles. If there are no attached exits on either side take a whole arm, with $[10,16]$ and score four. If just one side has an exit, start at that exit and go to the opposite high either through the remainder of this arm or through the nearer high and a different arm. This covers $[8,15]$ and $[13,23]$, giving score $-7$, as required even for an attached A exit.

For exits on both sides of the used virtual edge, let the actual entry and exit be $u_i,v_j$. If $i=j$, either take the direct edge of these two sevens or go through both highs and a different arm. These give $[6,14]$ and $[16,30]$. Their combined score $-18$ after filling the gap suffices. If $i\ne j$, take the route through $x$ and $u_j$ to $v_j$, or the route through $x$, a third arm, and $y$. This covers $[11,22]$ and $[16,30]$, giving score $-8$. In both cases the adjusted charge is $4-6-5-1=-8$.

Here and below the portions at the two ends of consecutive virtual edges can meet at the same high. In this event include its unit charge and turn just once, removing one from both sides of the score comparison for the overlap. No omitted high in the shorter routes can be such a meeting point. It was incident on the cycle to its own exit and virtual edge.

For a pending A exit that alone requests its B vertex we may go straight to $x$ through its one seven or go to $y$ through its arm and then back to $x$ through another arm. Excluding the charge for $x$ these give $[3,7]$ and $[16,29]$. The combined score $-23$ after filling the gap is at most $-6$. For two pending exits at $x$ requesting the same $y$ take the route through $x$ or through $y$ and their two remaining sevens. Include $x$ in this comparison. The intervals are $[7,15]$ and $[15,29]$, with score $-15\le1-12$.

All stated choices lift to simple cycles. A used virtual edge occupies only its own bundle and its two ends, with any omitted end unused elsewhere. A pending request can visit its otherwise unused B vertex since no other vertex requests it. Unused virtual edges with only B exits need just the indicated single sevens, and no pending request can use this bundle if its B vertex is visited. Distinct bundles have disjoint interiors.

To justify the gaps, take all shorter choices first. Whenever a gap has to be filled, a seven in that portion makes a nonexceptional turn on the short realization. Such a cycle is not a triangle by FREETRI.md, hence has at least four ordinary vertices by FREEBUNDLE.md. All ordinary turns have interval width at least three. In the pending single-exit case the other vertices therefore contribute width at least nine, sufficient to connect seven to sixteen. In the two-exit case on one arm at least two other ordinary vertices remain, more than enough to connect fourteen to sixteen. These widths do not diminish on changing choices. Change one portion at a time from shorter to longer. The resulting intervals cover everything from the initial lower end to the final upper end. All the cycles are witness-free, so this combined interval has twice its lower end less its upper end at least three. By the comparisons above this proves the adjusted-cost claim.

## Rank and averaging

Each retained nonvirtual edge lies on an even subgraph of $J$. Indeed project an original cycle containing the edge by contracting each $xu_i$ and $v_i y$, then combining the middle edges into the virtual edge by binary parity. Thus any bridge of $J$ is virtual and has positive charge. The signed rank lemma applies, discarding any such bridges from the charge sum if necessary. Also $q'\ge2$. To see this let $T$ count all selected arms, $d$ the total high degree. We have $d\ge\max(4h,2T)$ and there are at least $T$ cubic nonports. Thus
$$
 q\ge1+T/2+d/2-h\ge1+T.
$$
The last inequality follows by taking the average of the two bounds on $d$. If no bundle is selected then $q\ge h+1$ directly.

Hence the new surplus is at least four. A high still contributes one after subtracting half its degree excess over two, irrespective of its new degree. A selected bundle with $m_A,m_B$ exits on the two sides respectively previously contributed $2t-2(m_A+m_B)$ from its sevens. Its new correction is $2-6m_A-m_B$. Consequently
$$
 S\ge4+\sum_{\rm selected}(2t-2+4m_A-m_B).
$$
Taking independent fair colours gives (1). Each bundle is selected with probability half and each orientation occurs with probability one quarter.
