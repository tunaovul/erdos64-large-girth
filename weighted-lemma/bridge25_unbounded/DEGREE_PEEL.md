# Reducing arbitrary families at 32 to two classes

**Proposed proof, pending review.** Use the structure of COMMON, CLASS and MANY in bridge25_night and the prices and estimates of its SINGLE and DOUBLE. This is an alternative to the contraction of an entire large family in MANYPRICE. In particular no such signed operation is needed. Work on the graph after earlier openings, with families defined there. Assume all its high incidence and direct ordinary prices are available as in DOUBLE. Assume the passage and simultaneous-use conditions needed for pure-arm stars in the last two classes. No other signed condition on the classes is needed.

## Claim

A family of $s\ge3$ classes can be opened at these prices, with the only possible new signed operations being pure-arm groups from the final two classes as in DOUBLE. It suffices that such groups have the usual passage tests and intersection properties **in the original family**, even if the larger family is not clean. This last assumption still needs checking wherever this lemma is applied.

## Structure used

Take the common edge $e$ of COMMON. It joins a high $h$ to an ordinary vertex $o$ of weight seven or eight. All edges shared besides $e$ are among the two further edges incident at $o$. To recall MANY §3, in any three classes pick pair cycles through $e$. Two must share an additional edge at an ordinary end. If there were additional shared edges at both ends, take pair cycles witnessing both shares, using in the middle class the two-point rule for the two additional edges. Its short cycle contains the tree path between them by girth. The three-cycle argument there forbids this. In detail the extra edges would have to be shared by different pairs of classes, since the diameter of a two-class intersection is at most $6.5$ in mass. A shared edge at one end has different return directions in the third cycle, as no two cycles share two additional edges. The sum of the three cycles is then simple, of length greater than 79 and less than 128 as in MANY, impossible. Two ordinary ends would force this configuration by the degree bound. An edge to a fifteen at the ordinary end would prevent even the required single further edge by mass. The same structure holds for any subset of the classes with the same common edge. Shared vertices beyond the endpoints of these edges are impossible by the intersection-tree property.

## Removing one class

With at least three classes remaining, take two sharing $e$ and a second edge $f$. Before comparing high counts choose a pair cycle through $e,f$ **in each class** eligible for DOUBLE (5). Where direct high prices alone suffice, take any witnessing pair. Else make the choices of DOUBLE simultaneously on both sides. In particular at an ordinary branch choose the second label outside the forced matched component, using an endpoint or singleton. The two choices are independent, since the common edges are already fixed. By DOUBLE, longer contacts, both cycles have $U=8$ and their high counts sum to at least eleven. Pick the one with at least six, let $C$ be its class, $t\ge6$ its high count and $k$ the number of labels. Use the two marked labels in DOUBLE (5).

The remaining classes will open $e$. At $C$ just open $k-2$ links other than its two marked labels, which suffices by COMMON. The material available from $C$ before correcting overlaps, less $32(k-2)$, satisfies
$$
                   B\ \ge\ 11.28\,t-37\ \ge\ 30.68
$$
by DOUBLE (5). This bound in that proof uses direct prices only. In particular it does not need any of the pure-arm comparisons for $C$. Charge nothing for any further deletion of a common edge.

Leave to the remaining classes **all** payments at the shared high incidences and shared ordinary vertices. We check the deductions.

* The shared path $e,f$ costs at most two high incidence prices $p=5.64$. In the longer-contact estimate the marked positions do not use ordinary payments there. For the theta and circle this estimate uses high prices alone.
* At most one further edge $g$ of $C$ can be shared, also at $o$. If shared with the class witnessing $e,f$ it requires all three ordinary incidences in both classes. For the price correction only its far endpoint matters, even if it is shared with several other classes. A high endpoint costs at most one further $p$. With an ordinary endpoint drop an entire unmarked private-link allowance of at most 6.8 and the total extra allowance of at most 3.90 in DOUBLE (5). Indeed the only possible extra ordinary vertex used by a direct price is that endpoint, so only its own private link can have its ordinary estimate invalidated. Ordinary branch vertices have no such payment. If there is no affected private link nothing need be dropped.
* At a given shared high $C$ shares only one of its incidences with the rest. If the two incidence counts there are $d_1,d_2$, the union has at least $d_1+d_2-1$. Thus the centre excess estimates remain additive, since
$$
          (d_1+d_2-5)_+\ge(d_1-4)_++(d_2-4)_+
$$
for $d_i\ge2$. This uses the excess term of DOUBLE only, without an extra charge for the fourth incidence at a three-incidence high. Negative allowances may always be kept. Outside the family these charges fit the proportional allocation since $(d'-4)_+/d'$ is nondecreasing in $d'$.

So the margin on this class is at least
$$
          30.68-2\cdot5.64-\max(5.64,6.8+3.90)=8.70 .
$$
In these calculations the lower bounds for marked labels of DOUBLE still apply when the two selected classes also have another shared edge through $o$. In particular if the other two directions at $o$ are both shared with the same class, $o$ is an ordinary branch in both. In the regular two-centre cases left after the twenty-incidence fallback of DOUBLE, a pair cycle through the two private directions there has length seven, impossible for a longer contact. This additional configuration is discussed below.

## A three-edge contact at an ordinary centre

For precision, the intersection tree of two classes may a priori contain the whole three-edge star at $o$ of degree three. In that case **the above price correction still suffices**. There is still only one further edge beyond $e,f$, with just one far endpoint. If both classes had three edges at $o$, every pair of the directions appears together on pair cycles in both classes, by the two-point property. Thus every such common two-edge choice has length eight on each of the chosen cycles. In the regular two-centre cases of CLASS the two private directions at a branch lie on a length-seven pair, impossible here. The exceptional lengths $5,4,4,3$ of CENTRES already use the twenty-incidence fallback. A matched 5 and 4 can give eight there. For the corresponding three-edge star, instead take the matched 4 with the stem and pair that 4 with the unmatched 3. The resulting seven again contradicts the common two-edge test. The remaining configurations in DOUBLE (5) use direct high prices alone. Consequently the correction at $g$ is valid also in the three-edge case and does not require absence of such a tree.

## Last two classes

Repeat the removal until two classes remain. Apply DOUBLE to their actual contact. Its openings can always include $e$. For longer contacts choose $e$ as one of the two marked common edges. The case of more than two common edges with high centre cannot arise here, since all contact edges are at $o$. Thus the prescribed $k-2$ openings on every removed class suffice.

The extra 5.6 allowed in the final one-edge argument at a high using three distinct incidences might no longer be free after removing a third class. Just pay it from the first removal margin, which exceeds 5.6. This is the only such additional price in that argument. The remaining direct prices at the final classes were retained throughout. If a pure group is used there, its interior vertices are on arms of a parallel bundle **away from the arm through $e$**. No peeled class can meet them, since any shared edge is $e$ or incident to $o$, still in that marked arm. The signed tests therefore need only the stated original-family hypotheses on these groups. The charges combine as in DOUBLE.

This proves the reduction, with no assumption on class sizes. It uses neither a large-family score bound nor a claim that a subfamily inherits cleanliness from the entire family.
