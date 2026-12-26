# PROVED conditional on the repaired structural chain — Transfer between two length assignments

Use the structural results of closure23 for HALF including CENTER and HIERARCHY, with the revised MATCHING of closure24. The following separates the lengths for recognizing the structure from those for measuring it. The argument uses only the first attachment bounds in DEBIT, reproduced here.

Let G be finite simple subcubic, with positive edge lengths m in whose metric every cycle has length strictly between P and $4P/3$ for some $P=k,2k,4k,\ldots$. Call this P its scale. Write U for the union of cycles of scale k. Give the edges a **second**, nonnegative length w. For every simple cycle C of scale P require only

$$
 P < w(C)<2P.
$$

Then for the entire short support, and separately in each nonempty component,

$$
 \boxed{w(U)> k q(U)/2.}
$$

The factor two for w allows the actual bands of H1. In particular m can be **any** positive assignment realizing the narrower windows with the prescribed scales. There is no bound required on individual m lengths or on their sum. Normalize k to one for the proof. Use the word short for the first band and long for the second, both specified by m.

## No common cycle

By COMPONENT and CENTER, in this case the systems in a component meet at a common point v in their central tree. They have separate outer trees, and their ranks add. A system with t labels has rank $t-1$. A part here keeps any two or more labels in one system with the two minimal spanning subtrees on their ends.

One part or a union of two parts in different systems, with t labels **in total**, has w-length greater than $t/2$. Indeed the even sets of this graph are obtained by independent even selections of the labels of each part, completed in the trees, as in CENTER. One-colour cycles have two or four links by TREES, and are short or long respectively. A mixed simple cycle has four or eight links. In detail, CENTER shows that all its central passages go between opposite colours, with the two incident links forming a composite link. These composite links have all pair cycles long. TREES at scale two gives two or four composite links on the circuit, with scale two or four respectively. These arguments apply to restrictions by taking the cycles in the two full systems, since a link cannot gain new uses under restriction. Thus each simple cycle pays in w more than half its number of labels. Average over the selections, counting each edge at most half the time and each label exactly half. Nonempty selections occur. This proves the estimate, also for disjoint parts by addition.

A path forming the intersection of two systems costs less than **one** in w, even though the original bound below $1/3$ was in m only. Choose a short pair cycle in each through its two endpoints. The common path is in both by the shorter-arc argument of COMPONENT. These cycles have w below two each, and their sum is long with w above two, proving the bound. The same estimate holds for any path in an intersection tree. For points inside edges one may assign w proportionally when subdividing.

### Common edge

Use the binary hierarchy of HIERARCHY for a group of h systems through one edge. At each split into children, the overlap is a path belonging to **every system** of that node, except that a bottom pair may have a branching overlap. Pair off the systems from the bottom up. At a bottom pair take the two together. At a singleton leave it available. At an internal join pair any two available singletons, one in each child. Thus $\lfloor h/2\rfloor$ pairs form at different joins. Measure each pair as a union by the two-part bound. Compared with summing individual system lengths the total overlap to be subtracted is normally the sum of intersection lengths at the $h-1$ joins. Each paired join can instead be omitted from that subtraction, since the paired systems already include its entire intersection just once. More formally, summing the pair unions and remaining singleton subtracts exactly the intersections of each matched pair from the individual sum, and those are precisely the corresponding join intersections. All unpaid joins have w-cost below one.

Writing r for total rank, the resulting length is greater than
$$
 (r+h)/2-(h-1-\lfloor h/2\rfloor).
$$
This gives spare length $1/2$ above $r/2$ for odd h, one for even h. In the odd case the unpaired system is still available for a later pair estimate without losing any of these deductions.

### Three turn groups

In the absence of an edge common to all, HIERARCHY gives three groups through v, using directions ab, bc and ca. The three overlaps between groups lie in distinct directions and have no common edges with one another. Each is a path contained in every member of the two involved groups unless these are both singletons, in which case it can branch.

First suppose all three overlaps are paths. Write their w-lengths as x,y,z. We have
$$
 x+y+z<2 .
$$
Indeed take one system in each group and a short pair cycle through the outer ends of its two specified overlaps. Use the central tree description. Both points are in the central tree. A pair cycle meets that tree in exactly one path, so it contains the connecting path. The three cycles have exactly those pairwise intersections, so the three exclusive arcs make a simple cycle. In m the sum of its length and the three original lengths equals the sum of the three pairwise difference lengths, above six. The exclusive cycle therefore has m above two, hence w above two. In w its length is the sum of the three short lengths less $2(x+y+z)$, proving the claim.

If any group is even, the spares total at least two, enough. Otherwise pair across the largest overlap using the two available singleton systems. This pays the largest overlap directly by the two-part estimate. The remaining two overlaps together cost less than $4/3$, covered by the total spare $3/2$.

If two or three contacts branch, all groups are singletons. Use the outer-tree separation in the last case of HALF. For each direction take just the labels on that side in each of the two incident systems, omitting sets of one label. The three retained unions are edge-disjoint. At most two labels were omitted, since a branching contact has at least two labels on each system's side. The two-part bound pays more than $(t-2)/2$ where t is total labels, and $r=t-3$.

Suppose exactly one contact branches, in direction c between singleton systems ac and bc. The proof of outer-tree separation in HALF applies to each of those systems individually. It uses just the branching of that contact, and no condition on whether the other two contacts branch. Split both systems accordingly. Keep their two c parts together. Of their a and b parts retain each having at least two labels. These latter two parts are edge-disjoint from each other and from the c union. Let j be the number retained out of these two. Then $2-j$ labels were omitted. The four possible parts after these omissions pay more than half the two original ranks combined plus $j/2$. The remaining ab group gives its common-edge estimate. The j cross overlaps each cost less than one as they are contained in the original cross paths. For $j\le1$ or an even ab group this is covered by the spares. If $j=2$ and the ab group is odd, pair its available system with one retained part. That system contains the entire original cross path on that side. Thus the pair estimate absorbs that overlap, leaving just one. This completes the case of no shared cycle.

## Systems sharing a cycle

By the repaired MATCHING and COMPONENT, there are exactly two systems X,Y in this component and their intersection is just the short cycle A, whose m-length is c. Each has two labels of A and some further labels. Write h for the total number of further labels. The rank of the union is $h+1$. All the following structural length comparisons are in **m**.

### Attachment intervals

Use the two trees of X. Each further label gives an ear of A, of length $p>2/3$ by the exterior bound in Y, with both closures short. Every pair of these ears shares an edge. Otherwise their pair cycle, which uses the symmetric difference off A, would exceed $4/3$. In the trees this sharing implies a common attachment on at least one side. Pairwise agreement of one coordinate forces one coordinate constant throughout, say x. Write I for the span of the other attachments on the other tree's portion of A. In cyclic coordinates starting from x, all such attachments b lie between the ends $u<v$ of any fixed Y ear by interlacing. This span misses x. Indeed the path of A in the other tree does not contain x. As in DEBIT the two mixed cycles of the X and Y ears give
$$
 |b-(u+v-c/2)|<p-2/3 .
$$
Their lengths are above two by incompatibility and the Y ear length is below $4/3-c/2$. The two short closures of the X ear also give
$$
 |b-c/2|<4/3-c/2-p.
$$
Adding the two bounds at the two extremes gives $2|I|<4/3-c$, so $|I|<1/6$. Write y,J for the corresponding point and span of Y. The four sets x,y,I,J alternate by system around A, possibly after reversal. This follows since every pair of ears from opposite systems interlaces, and each variable span lies on the side of every opposite pair away from its own fixed point. In particular the spans are disjoint. A singleton span is allowed.

Every exterior path of X off A with both ends on A is of one of two sorts.

* A path from x to I uses an odd number of further labels by the two-tree description. Both closures have one additional label so the only possibilities are one or three by TREES. With three the length of the path lies between $2-c/2$ and $8/3-c/2$ by averaging its two long closures. Use any Y ear, disjoint off A, with its ends interlacing the path ends. The larger mixed closure has length above $2-c/2+2/3+c/2=8/3$, and below $8/3-c/2+(4/3-c/2)+c=4$. This is impossible. Hence the path uses one further label and is its ear. Both mixed closures with any Y ear are long.
* A path with two distinct ends in I closes along I to a cycle D on two or four further labels. The latter would be long. A short closure of a Y ear using all of I meets D in just the closing subarc, of length below $1/6$. Their sum would be simple with length above $2+1-2/6=8/3$ and below four. Thus D is short, with two further labels. Call such a path a detour.

These are all possibilities because the two shared links and the tree paths of A exhaust A, and all attachments to A occur at the points specified. The same argument applies to Y.

### Mixed simple cycles

Consider a simple cycle L with excursions off A in both systems. All the excursions have distinct ends and are disjoint from each other since L is simple. At most one X ear from x occurs. If there is one, no X detour can occur. In fact use that ear and an arbitrary Y ear to form either mixed long cycle. One of the two choices uses a positive portion of the detour's closing subarc on I. Their circle portions partition A, and each meets this subarc in at most one interval since only one ear end can be in I. The long cycle and the detour closure thus meet in a single path of length below $1/6$. Their sum is simple, again strictly between $8/3$ and four.

Without an X ear, at most one X detour can occur. Here are details. If two detour intervals are disjoint or interlace, toggle their two short closures on A. The result is simple. For disjoint intervals this replaces them by the two detours. For interlacing intervals it uses the two detours together with the middle arc and the arc around the outside of the four ends. Each single toggle gives a four-label cycle in X, hence has length above two. The double toggle has length at least the sum of the two single-toggle lengths minus c, since any common part of the intervals is restored. This exceeds $8/3$, and the result is shorter than four by summing the three short lengths before cancellation. Thus all intervals are nested. If two or more occur, take the outermost one. No other X excursion leaves its interior for the rest of A, and no Y attachment lies there. The outermost detour already joins the two boundary points, so L cannot both use the inner detour and leave the interval to visit Y. Formally the alternative path of L between the outermost ends cannot meet both regions since it avoids those ends internally.

Finally L cannot use just one detour of each system and no through ears. These have disjoint intervals, so the two single switches on A are long and the double switch is again a simple cycle strictly between $8/3$ and four. Consequently every mixed L uses at most **three further labels in total** and is not short, since all short cycles belong to a system. Its w-length exceeds two.

### Averaging

Count the h further labels and one fixed edge of A outside both spans. A representative edge of each further link is off A. For a mixed cycle the total count is at most four by the preceding bound. For a one-system cycle using a shared label its count is at most the number of its links. If it uses no shared label, any edges of A that it uses are in its system's variable span. Indeed the unique even completion on the trees only needs the subtree joining the further attachments, which meets A on that span and at the single fixed point. Thus a one-system cycle pays in w strictly more than half its count by TREES. A itself also passes. This proves the same for every nonempty even set by decomposition. Every marked coordinate and every edge occurs half the time in the full cycle space, since every edge belongs to a cycle. Averaging gives
$$
 w(U)>(h+1)/2=q(U)/2
$$
on this component. This finishes the transfer.

## PROVED conditional on the same structural chain — Consequences of H1–H3

After the deletion of X excess edges at highs, assign every cycle with $b(C)\ge64$ the unique dyadic scale $P\ge32$ with $2P<a(C)\le b(C)<4P$. Keep this assignment fixed. Call a pair of nonempty multisets A,B of such cycles a certificate if
$$
  \sum_{C\in A}1_{e\in C}\ \ge\ \sum_{C\in B}1_{e\in C}
 \quad\text{at every edge }e,\qquad
 4\sum_{C\in A}P_C\ \le\ 3\sum_{C\in B}P_C .
$$
This is the unrestricted positive-edge alternative of UNITMETRIC in closure24. Indeed if all $P_C<m(C)<4P_C/3$ with $m_e>0$, sum the upper bounds on A and lower bounds on B to get a contradiction. Conversely the strict finite linear alternative on the edge variables gives nonnegative multipliers on the two families of constraints and on $m_e>0$. Vanishing of their coefficient sum gives the first set of inequalities with the surplus equal to the positivity multipliers. The constant term gives the second. All data are rational, so use a rational solution normalized to multiplier sum one and clear denominators. Neither family can be empty. In particular the test uses **all edges**, not just identical turns at units. It is possible for a graph to violate a bounded-turn test without violating this test.

Let F hit all cycles with $b(C)<64$ and meet at least one of the cycles of **every** certificate. On the surviving graph the strict alternative gives m. Take w equal to half the actual lower sum. It is additive, splitting unit or three turns equally across both incidences, with the positive individual heavy incidences of PORTTAIL and the surviving turn split equally at a bivalent vertex. Thus $P_C<w(C)<2P_C$ by H1. Now TRANSFER gives the HALF lower bound on each successive support in **w**. No control on the total edge mass of m is needed. Deleting edges cannot introduce a new certificate.

In particular for lights set N equal to the number of threes and u to all units including highs. Put $M=N+u/2$. The w-length of a band support of rank r with c nonempty components is at most $M+r-c$ by the degree count. Summing the rank bounds at $32,64,\ldots$ gives
$$
 q(H)-X-|F| < zM,\qquad
 z=\frac1{15}+\frac1{31}+\frac1{63}+\frac2{127}
  =\frac{161897}{1240155}.
$$
The last term bounds the series from scale 256. Thus
$$
 \boxed{|F|>(2/5-z)N+(7/15-z/2)u+E/30-X/2.}
$$
For an all-unit H without highs, more than $0.401n+E/30$ edges are required. The same formula applies starting with any dyadic cutoff $2K$ with $K>2$, changing z to $\sum_{i\ge0} (2^iK/2-1)^{-1}$. The strictness follows by finiteness even when the surviving rank is zero.

For arbitrary rows the proof of DENSITY in closure24 gives with its table of charges
$$
 1472|F|+748 X\ \ge\ 116+70E+\sum_v d(v).
$$
Here the additional inputs are the two signed assignments in SIGNED and HIGHDEBIT. To check the use of DENSITY, its priority deletions apply to the original support in each band and leave the metric w fixed. A positive seven port disappears from all future supports when charged. A cubic seven charged by removing an edge in the exceptional pair loses at least half a unit of future allowance. Every trivalent vertex adds at most $3/4$ over its allowed mass, including former highs. Thus all volume inequalities after the first band are unchanged with this w. The signed arguments use the inherited row scores on the original graph and the chosen subgraphs separately. This application is conditional also on DENSITY. It strengthens the conflict requirement by reducing the family to be hit.

For a control on the distinction, take a theta with arms $6,3,9$, all unit, giving orders $9,15,12$. They have common scale four and taking all arms of m-length $9/4$ works. The 15 and 9 cycles share five identical turns, giving exactly $2(16-15)+3(9-8)=5$, a conflict. Replacing every edge by a path to scale these numbers would change the slacks, so for a late control use arm lengths $2K-2,3,2K+1$ with dyadic $K\ge32$. The orders are $2K+1,4K-1,2K+4$, all at scale K. The first and second share $2K-3$ identical turns. A common arm m-length $9K/16$ works on all three. Conversely the large doubled square of UNITMETRIC has equal edge multiplicities of its two opposite pairs and violates the strict alternative even with unrestricted edge lengths. These controls are local graphs, with no H2–H5 claim.
