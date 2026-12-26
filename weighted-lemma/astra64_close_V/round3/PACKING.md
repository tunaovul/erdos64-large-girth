# PROVED conditional on the reviewed structure — Disjoint cycles paying for an entire band

Use the reviewed geometric inputs through CENTER and HIERARCHY as in TRANSFER. This strengthens the change of metric in that file. Let G be finite simple subcubic with positive edge lengths m giving every simple cycle C a scale $P(C)\in\{k,2k,4k,\ldots\}$ by
$$
 P(C)<m(C)<4P(C)/3.
$$
Let U be the support of all cycles of scale k. In each nonempty component of U of rank r there is a family of **vertex-disjoint simple cycles** with
$$
 \boxed{\sum_C P(C)\ \ge\ kr/2.}                                  \tag{1}
$$
Consequently for **any** nonnegative vertex masses with $w(C)>P(C)$ on all cycles, the mass of this component exceeds $kr/2$. There is no upper bound on w, even on a single vertex. The same holds for nonnegative edge lengths w satisfying just these lower bounds. In fact only comparisons at the first three scales are used for this transfer.

Use k=1 until rescaling. As in TRANSFER, for a single system of t labels there are $t-1$ independent cycles. Every even selection of its labels determines an even edge set. In the common-centre case independent even selections in each system are completed in the separate outer trees and the central tree. In particular a specified selection on the entire component is the binary sum of the separate completions. A simple cycle using only one or two systems has scale exactly half its number of labels, by TREES and the composite-link argument of CENTER as detailed in TRANSFER. This counts labels of the representation through which the cycle is formed. No link belongs to two systems in this case. The even sets used below decompose into vertex-disjoint simple cycles by subcubicity.

## A component with a shared circle

The last section of the geometric proof in TRANSFER counts h further labels and one edge in a fixed gap of the shared circle A, at total rank $h+1$. It proves for each simple cycle that its scale is at least half the number of these marks it uses. Realize the further labels **all at once**. Indeed take their sum of individual short closures with A, choosing one closure per label. Each contains just its own further label among the h. Toggle A itself if needed to include the chosen gap edge. The resulting even set contains all $h+1$ marks. This proves (1).

## Common edge — no cycle needs three systems

Consider any nonempty family of systems through an edge e in a component with no shared circle. We prove that **every simple cycle in its union uses at most two of these systems**. Here a system is used when at least one of its labelled links occurs. Subdivide as needed for the tree description. The central and outer path argument of CENTER applies to any subfamily, including two systems inside a larger family.

Induct on family size. Sizes one and two are immediate. At size at least three use the top partition I,J in HIERARCHY. Their supports intersect in a single path P through e, present in every system. For any two systems of I and one of J, the two in I are closest on either side of e for **all** choices of terminal leaves there. Likewise with the roles exchanged.

Suppose I has at least two members. There is no branch of the I support in the interior of P. To see this, root the terminal paths on each side at a cut point of e. If at any internal point an I path could leave the common path, choose an I leaf in another system and a J leaf both going farther along P. They would be closer than the two I leaves, a contradiction. All relevant directions are represented by leaves since we use pruned trees including the terminal twigs to the links. Hence in the I completion either all of P occurs or none of its edges does.

Further, **a simple cycle of the I support containing e uses a single system**. Otherwise it uses exactly two, say X and Y, by induction. In the two-system proof in CENTER its central path through e belongs to a composite link. Keep that composite link and any other one of the circuit, closing them by the two outer tree paths. This yields a four-label long cycle L through e in X and Y. Its only contact with J is on P and it contains all of P by the preceding paragraph. Take any short pair cycle R through e in a member of J. Its intersection with L is one path of length f. Indeed R meets the central tree in a single path, and the entire common part lies in P. A short cycle D in X through the ends of P contains P by the central tree path description. Weak contact then gives
$$
 m(R)+m(D)-2f\ \ge\ m(R+D)>2 .
$$
Since $m(D)<4/3$, the simple cycle $L+R$ has length above $2+2-4/3=8/3$ and below $8/3+4/3=4$, impossible.

Now complete a simple cycle's label selections separately in I and J. Within each child all its completed cycles are vertex-disjoint. A completed cycle in a child of size at least two meeting the other completion must use an edge of P, since intersecting cycles share an edge in a subcubic graph. Hence it contains e and is the unique such cycle in the child. It uses only one system by the preceding paragraph. In a child of size one all completed cycles necessarily use just its single system. All cycles away from contacts persist separately. Thus in forming the binary sum every cycle using both children uses at most one system from each. This proves the induction. In particular selecting the largest even number of labels per system gives (1) in the common-edge case.

## Common vertex with three turn groups

Use the three groups ab, ac, bc of HIERARCHY at the central vertex v. Consider first a group with at least two members, say ab. Its contacts with the other two groups are paths from v in the appropriate directions, by HIERARCHY applied to the union of each two groups. Each path is common to all the systems in the involved groups. As in the common-edge proof, there is no branching of the ab group in the interiors of these paths. At v the group uses only directions a,b.

In that group choose even subsets of labels per system with an even **aggregate** number on side a. This ensures its completion avoids all edges of the two contact paths. One can do so selecting at least the sum of the ranks of those systems. In detail, normally take every label for even size and all but one for odd size. Both sides are nonempty in each system. With any odd size the omission in that system can enforce either parity. If all sizes are even there are at least two spare labels above the rank sum. If needed omit one label from each side of a single system. In the other two groups make the usual maximum even selections separately. No cycle from the first completion can meet the remaining completion, by the contact paths and subcubicity. The union of the other two groups is itself a common-edge family. The preceding case now proves (1).

There remain just three systems X,Y,Z, one per turn at v. In at least one of them, say X of type ab, arrange **even parity on each side**. With an odd size in any system choose that one as X, omitting one label on the odd side. With all sizes even use any system, dropping one on each side if needed, which loses at most two of the three spare labels. Use maximum even subsets in the other systems.

Form the three individual completions. Put an edge between two systems when these completions meet. We show this graph is disconnected.

* A path of contacts X,Y,Z in this order is impossible. For a chosen XY contact edge, use an X pair cycle through it whose two labels are on just the side shared with Y. Such a cycle exists since we may pair all selected X labels on that side among themselves and likewise on the other side. Their sums give the X completion, and the edge lies in the shared direction in the central tree. This pair cycle misses Z altogether, as its central path avoids v and is in the direction not used by Z. Choose a Y pair cycle through the two contact edges, and a Z pair cycle through the YZ edge. The two-edge property supplies these cycles. They contradict the first observation of COMPONENT. Indeed the two outside cycles are disjoint, and switching their contacts on the middle cycle individually gives long cycles. Switching both gives a simple cycle of length above $4-4/3=8/3$ and below four.
* The same argument applies to X,Z,Y. If the contact graph were connected it would therefore have precisely the edges XY and XZ. If the Y or Z selection has even parity on each side, the preceding argument with that system as the endpoint again rules out the path. Otherwise both have odd parity across v, so both completions use the edge in their common direction at v. This gives YZ, a contradiction.

Thus every cycle of the resulting even set belongs to a union of at most two systems. The number of labels selected is at least the total rank. This proves (1) in the last case.

## Corollaries with no bounds on individual vertex masses

Suppose G has a positive m as above. If nonnegative vertex masses totaling M satisfy $w(C)\ge P(C)$ everywhere and $M>0$, opening the successive supports gives
$$
 q(G)<4M/k .
$$
Indeed at scale $2^ik$ each deletion count is at most $2M/(2^ik)$ by (1), and only finitely many bands are nonempty. The inequalities for w can all be weak, and it suffices to check them on cycles of G itself. For example the minimum total mass in the linear program with one lower bound per cycle can be used. These claims do not need integrality of the weights or of k.

In TRANSFER after hitting all early cycles and unrestricted positive-edge certificates, apply this with $k=32$ and the following vertex masses, using the maximum original lower end at a cubic vertex and the active lower end at a port, divided by two. This gives $w(C)\ge a(C)/2>P(C)$ on the retained cycles of the original graph. In particular with lights, $M=N+u/2$ and
$$
 \boxed{|F|>11N/40+97u/240+E/30-X/2.}
$$
Here N counts threes and u counts units including highs. The coefficients follow from $2/5-1/8$ and $7/15-1/16$ respectively. The all-unit high-free bound is greater than $.404n+E/30$. Alternatively for any rows use $|F|>q(H)-X-M/8$. This is independent of the signed assignments. The hypothesis on F is essential.

Another test uses just the orders of cycles. For **any** $K>0$ label raw cycles of size at least K by $P=2^iK$ with $P\le |C|<2P$. If F hits all smaller cycles and every positive-edge certificate of TRANSFER using these labels, the rank left after deleting F and X is below $4n/K$. Here one may equally use smaller assigned scales down to K on any cycles, as long as the certificates are tested for the actual choice. In particular in the high-free all-unit problem one needs
$$
 |F|> n/45 + E/30
$$
at $K=9$, including every cycle below nine in the test. This last inequality uses $7/15-4/9=1/45$. Neither dyadic alignment with four nor avoidance of powers is required in this purely raw test.

As controls, on a first-band single circle one pair of labels can be taken, on a theta with all three closures short the omission leaves exactly two labels, and on a common-edge group of two systems the composite-link argument permits four original labels at scale two. On three systems without a common edge the possibility of three odd parities at v is real in the label formalism. Selecting both labels of each of three singleton pairs does this, but deleting one whole pair still leaves four labels for rank three. The proof deliberately prevents that triple from contributing to the count. It never assumes that individual cycles in arbitrary systems can be chosen disjointly.

### Explicit checks of the connected configurations

For a component of two systems sharing a circle, take a square with four m-lengths $.30$ and two diagonals of length $.71$. The perimeter has length $1.20$, the four triangles $1.31$, and the other two quadrangles $2.02$. These are all cycles of this $K_4$. The two diagonals give incompatible ears. The selection with both further labels and one fixed square edge uses a long quadrangle, scale two for rank three. No two simple cycles in this graph are vertex-disjoint, so a count using only first-band cycles would fail (1).

For a common vertex with three singleton turn groups take a wheel on a triangular rim, with the three spokes of length $.20$ and three rim edges $.87$. The three hub triangles have length $1.27$, their pair sums $2.14$ and the outer circle $2.61$. These seven cycles exhaust the graph. Each short system is just a circle. The parity prescription drops one pair of labels, leaving a quadrangle of scale two for rank three. Both tests use positive m-lengths. Neither example purports to satisfy the original hypotheses.
