# Packing short cycles without a degree restriction

**Proposed proof, pending independent review.** Use DEGREE_CLASS.md. Let $G$ have positive edge lengths. Every simple cycle shorter than $4k$ must have length in $(k,5k/4)$ or $(2k,5k/2)$. Let $r$ be the dimension of the binary span of the cycles in the first window. There are **edge-disjoint simple cycles**, of the first or second windows, with
$$
                         \sum_C P(C)\ge kr/2,                        \tag{1}
$$
where $P(C)$ is respectively $k$ or $2k$. Thus at vertices of degree at most three the cycles are vertex-disjoint as well. The graph may have arbitrary degrees. The rank in (1) is the rank of the span, which suffices for opening a band by deleting pivot edges, even if the support has larger rank.

Normalize $k=1$. By DEGREE_CLASS take a single positive-contact family, with central tree $A$, class-specific outer trees and labelled links between them. All classes of the family meet at a common point. Each class has rank $t-1$ on $t$ labels. Different families have disjoint edge sets. We may include distinct terminal twigs for the links in both trees. This is a narrower-window variant of the selection in [PACKING](../astra64_close_V/round3/PACKING.md).

## A four-label fact

In a single class an even set with exactly four of its labels has length greater than two. To recall the proof in [TREES](../bridge25_series/highmetric/TREES.md), write $F$ for this length. Each of the three pairings gives two short cycles with total length $F$ plus twice their overlap. Edges in an overlap split the labels two against two in one tree. All such edges in one tree induce the same split and occur in the overlaps of the two pairings different from that split. Unless some pairing has no overlap, the two trees have different splits. Writing $x,y$ for their respective split lengths gives the three sums $F+2x,F+2y,F+2x+2y$. Add the first two and subtract the third to obtain $F>4-5/2>5/4$. A nonempty even set of this length must exceed two. This proof uses no degree bound.

## Simple cycles in the central representation

Take any simple cycle $L$ of the family. Its excursions from $A$ each comprise two labels and their connecting path in one outer tree. Close each excursion by the central path between its ends, giving a short pair cycle $C_i$ with central path $J_i$. Since the tree has no cycles, $L=\sum_i C_i$ in binary arithmetic. The excursions have disjoint interiors, and all their ends are distinct leaves. Any two of the $C_i$ have binary sum of length greater than two. This follows from the four-label fact within one class and nonadjacency across classes. Thus common paths have length less than $1/4$.

If there is more than one excursion, the positive-edge intersection graph of the $J_i$ is connected. Otherwise the binary sum splits into two nonempty even sets with disjoint edges, impossible for a simple cycle. In fact each two paths share an edge. To check transitivity, let two outside paths meet a middle path in positive lengths and suppose the outside paths share no edge. They are disjoint or meet at a single point. In the latter case the point is also on the middle path by the subtree property. Since the excursions are disjoint, in either case the binary sum of the three cycles is simple by the two replacements described in DEGREE_CLASS. Its length, the sum of the two binary pair differences less the middle length, lies strictly between $4-5/4$ and $15/4$, impossible.

The central paths consequently have a common point $v$. If they have no common edge, each uses two directions at $v$ and these pairs are pairwise intersecting with empty overall intersection. Thus they use exactly three angles $ab,bc,ca$ for three directions $a,b,c$. First treat a common edge.

## Compatible rooted trees in the common-edge case

Cut the central tree at an interior point of the common edge. The paths $J_i$ now give labels $i$ with one leaf on each side. Consider the two rooted trees of the paths to these leaves. For a triple of labels, call a pair resolved on one side when their paths share a strictly longer initial segment than all three do there. High degree allows no resolution on one or both sides.

If both sides resolve the triple they resolve it the same way. Otherwise the binary sum of its three short cycles is simple, as in [HIERARCHY](../bridge25_factor/HIERARCHY.md). Indeed the triple path is followed at one end by an extension shared by two of the three paths, and at the other end by an extension shared by a different two. Cancelling these two extensions leaves the triple path and three exclusive arcs forming a cycle. Say $C_i$ is in both repeated pairs, $C_j,C_l$ in one each, and the triple path has length $s$. The sum length is
$$
                  |C_i+C_j|+|C_i+C_l|-|C_i|+2s>4-5/4 ,
$$
yet is below $15/4$.

Hence the rooted trees admit a common refinement. In detail the leaf sets cut off by their oriented edges, taking both trees together, are nested or disjoint. A crossing pair of sets would give three leaves, one in each difference and one in the intersection, resolving differently. The inclusion tree of the distinct sets, including the whole set and singletons, is a simultaneous refinement after suppressing repeated edges. Include the cut point as a further leaf at the root when needed.

On each side the paths in the actual simple $L$ match these leaves by vertex-disjoint paths in the rooted tree, adding the root leaf when the number of excursions is odd. Indeed the common edge is present precisely in the odd case. The two matchings must coincide. Each is still vertex-disjoint on refinement, since contracting the extra tree edges recovers the old tree paths. A disjoint matching of prescribed leaves in a tree is unique, as the parity of the leaves on one side of every edge determines the used edges, and their disjoint paths determine the pairing. Thus two matched labels on one side also join on the other side and produce a separate cycle with their two excursions. A label matched to the root similarly gives its own cycle. Simplicity of $L$ forces at most two excursions.

## Three angles

Suppose no edge is common. Choose three paths using the three different angles at $v$. The binary sum of their short cycles is simple, comprising the exclusive arcs between the three ends of the repeated branches. Its length is below $15/4$ and therefore below $5/2$. If $s$ denotes the overlap length for one pair, the same length is the sum of the other two pair differences less the opposite cycle length and less $2s$. Hence
$$
                       5/2>4-5/4-2s,\qquad s>1/8.             \tag{2}
$$
There cannot be two paths of the same angle. For example two paths $ab$, compared with the same paths $bc,ac$, would share length greater than $1/8$ in each of $a,b$. This contradicts the bound $1/4$. There are thus exactly three excursions.

These three excursions belong to three **distinct** classes. If two, using $ab,ac$, are from $X$ and the third $bc$ is from $Y\ne X$, the $X$ pair cycle using the two labels in directions $b,c$ shares length greater than $1/4$ with the $Y$ cycle. If all three are from $X$, use the following six-label observation. Each of the three passages in the outer tree is disjoint from the other two. For the six labels, pair them in the central tree by the three repeated directions. Those paths are disjoint, since each repeated direction extends a positive distance from $v$. Thus the six labels produce a simple six-link cycle in a two-tree system. Its impossibility is the six-label argument of TREES, which we recall for arbitrary degrees.

Number the six labels cyclically according to those two alternating disjoint matchings. Write $F$ for length of the six-label cycle and $R$ for total length on the two pruned trees of edges splitting the labels evenly in parity. The latter edges split two against four, with the two labels a matched pair. Any three-against-three split contains a matched pair on each side since just one matching path crosses the edge. Summing the four-label bound over the six four-sets complementary to consecutive pairs gives $12<4F+2R$. The odd splits are cut at most four times since a proper nonempty subset of a hexagon has at least two boundary edges. The even splits contribute twice. Summing the short bound on all six pairs at distance two gives $2F+4R<6\cdot5/4$. Indeed an odd split cuts at least two edges of the two distance-two triangles, since the matched-pair condition excludes either triangle as a three-side. Even splits cut four. Doubling the first inequality and subtracting the second gives $6F>16.5$, contradicting $F<15/4$ and the windows.

## Consequences of a three-angle cycle for the full family

Call the three classes $X(ab),Y(bc),Z(ca)$. Every choice of a pair cycle using each indicated angle satisfies (2), since the outer trees are disjoint and all intersections occur on the central tree. We show these classes are the whole family and that each uses only its two named directions at $v$.

If $X$ can also use a fourth direction $d$, choose a pair cycle of $X$ with angle $ad$ and cycles of $Z,Y$ of angles $ac,bc$. The outside two share only $v$, and the middle contacts are positive, giving the forbidden three-cycle sum used above. If $X$ can also use $c$, instead choose an $X$ path of angle $ac$, along with $Y(bc),Z(ac)$. These three have a common edge in direction $c$. On the side of that edge toward $v$ the resolved pair is $XZ$, since their paths continue together along $a$. On the other side $YZ$ continue together more than $1/8$ from $v$ by (2). The $X$ path cannot do this with $Y$, since the **class** intersection $X\cap Y$ already contains more than $1/8$ along $b$ and has diameter less than $1/4$. This gives the different resolved pair $YZ$, impossible. The same holds for each class by symmetry.

Their common intersection is now just $v$. Every other class in the family would have to contain $v$ by DEGREE_CLASS. It must supply at least one angle there, using two labels of that class on opposite branches. A fourth direction is impossible by the same outside-path argument. Duplicating any angle, say $ab$, gives the same two overlaps longer than $1/8$ with $Y,Z$, hence an intersection with $X$ longer than $1/4$. This too is impossible.

## Selection

Each class with $t$ labels permits any even selection, completed in its outer tree and in $A$. Combine the completions by binary addition. The selected links all remain present since they are private. Decompose this even set into edge-disjoint simple cycles. A one-excursion cycle has scale one and a two-excursion cycle has scale two, since it is a sum of two short cycles of length greater than two. In either case the scale is half the number of selected labels on the cycle. A three-angle cycle has scale two and uses six labels.

If there is no three-angle cycle in the family, take a largest even subset per class and the result follows. Otherwise use the description just obtained. In **any** edge-disjoint decomposition, there can be at most one passage from $X$ whose closing path goes through $v$. Indeed two such paths would each have angle $ab$, and comparing them individually with $Y,Z$ as above gives a shared length greater than $1/4$. Their four labels are distinct, contradicting the four-label bound. Likewise for $Y,Z$.

If any class has odd size, omit one label on its odd side at $v$ so that the two sides now each have an even count. Take maximum even sets in the other classes. The parity of crossings of $v$ by the chosen class is even, since its excursions pair just the selected labels. There can therefore be no such crossing. This excludes a three-angle cycle and leaves at least the sum of the ranks in labels. If all sizes are even, take all labels. At most one three-angle cycle can occur, losing two labels in the scale comparison. There are three spare labels above the rank sum. This proves (1) in every case.

## Tail corollary

For a graph with all simple cycles in windows $(P,5P/4)$ for $P=k,2k,\ldots$, let nonnegative vertex masses $w$ satisfy $w(C)\ge P(C)$ for every simple cycle. Then with $M=\sum_v\lfloor d(v)/2\rfloor w(v)>0$ we have
$$
                              q(G)<4M/k.
$$
In each band use (1), then delete independent pivot edge coordinates on the span of that band's cycles, making every surviving cycle belong to a later band. The total number of times a vertex is used in the edge-disjoint selection in that band is at most $\lfloor d(v)/2\rfloor$. Thus at most $2M/P$ ranks are lost there. Summing the geometric series, with only finitely many nonempty bands, proves the strict bound. Similarly nonnegative edge masses suffice with no multiplicity factor.
