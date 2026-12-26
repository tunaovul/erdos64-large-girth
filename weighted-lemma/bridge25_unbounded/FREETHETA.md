# Ordinary-ended bundles at the second mass window

**Proposed proof.** Use FREETRI.md and FREEBUNDLE.md, with $h\ge2$ highs and all other rows heavy. Work with the short classes after deleting one edge per triangle. Consider all classes that are bundles with ordinary ends. Each is a theta. For one such theta let $d$ count its highs and $m$ count the exterior incidences at its ordinary vertices in the original $H$. We show
$$
                        S\ \ge\ 4+\sum_{\theta}(7d+4m).
$$
In particular each contributes at least 21 to this bound on the half-integer surplus.

## Shape restrictions

The branch vertices $A,B$ are ordinary, and each of the three arms has one ordinary interior vertex, called its middle vertex. It may have a high between $A$ and the middle vertex, or between the middle vertex and $B$, or both. Each pair of arms uses between one and three highs. Hence the sorted counts of highs within the three arms are
$$
                     011,\quad012,\quad111,\quad112.
$$
Here 011 is impossible since both one-high cycles would take lower-four turns at both branches, forcing both branches to be eights, impossible on the remaining two-high cycle. In 012 the three-high cycle requires both branches to be sevens. The one-high cycle already uses the exceptional turns at both. The two-high cycle then has at least two lower-three turns, impossible.

Call a lower-three turn a defect. In 111 there are at most three defects over the three two-high cycles. A branch that is a seven costs two defects and one that is an eight costs one. Both cannot be eights. Therefore there is exactly one branch of each type and no defects elsewhere. The middle vertices are sevens since every cycle already has its only allowed eight. In 112 all ordinary vertices are sevens by the three-high cycles. At least one branch must take its exceptional turn in the two-high cycle. If both do, each three-high cycle has already spent its two permitted defects. Otherwise the two-high cycle and one three-high cycle have spent all their defects. In either event every middle vertex takes its exceptional turn. Thus $d=3,4$ respectively.

Two such thetas meet only at highs. The only other meeting allowed by FREEBUNDLE.md involves two three-high cycles sharing one high-seven edge. In that case the symmetric difference has mass 33 with no eight and must take the maximum lower end at every ordinary vertex to avoid 32. Each of the two original cycles then has no defect away from the shared seven. In a 112 theta any shared seven must be the middle vertex on the two-high arm, since all other ordinary vertices also lie on a two-high cycle, which cannot meet another class at an ordinary vertex. But every three-high cycle of this theta has a branch defect. This rules out such a meeting. Also no triangle in $H$ uses a middle vertex. It would have to use its two arm edges since the exceptional turn is already taken. Its two neighbours are either both high, or one high and a branch vertex. In the latter case they are nonadjacent since every edge at the branch belongs to the theta.

## The incidence graph is a forest

Form the bipartite graph between theta classes and their highs. Two different classes cannot contain the same two highs, since there is a short cycle through any two of their vertices in each, contradicting the meeting bounds. Suppose there is a shortest incidence cycle, involving at least three classes. Select paths between consecutive highs through each class. Any such choices give a simple cycle in $H$. Indeed another high shared between two of these classes would shorten the incidence cycle or give two classes sharing two highs, and no ordinary vertex can be shared.

For each passage between two highs there is a choice with at most two ordinary vertices and lower sum at most ten. There is another with three ordinary vertices and upper sum at least 23. All costs for this observation include both high endpoints. On the same arm use the middle vertex or go through the other branches and one more arm. For different arms each high is adjacent to one of the two branches. If the adjacent branch is the same, use it alone or go via the other branch. If different, one can go via either single branch with two ordinary vertices. Choose the one using no extra high, possible since at most one arm has two highs. The other required path uses both adjacent branches and the third arm.

These choices give overlapping full-cycle intervals on switching one path at a time. The largest new lower cost locally is sixteen, the smallest old upper end at least nine, and the rest of the cycle supplies at least six units of interval width from two other ordinary vertices. Endpoints common to two paths have fixed cost one and are counted only once. The segment comparisons therefore yield a combined score at most $2\cdot10-23=-3$ per class, with one further unit subtracted per repeated high. This contradicts the lower bound three on a covered interval from simple cycles. Thus the incidence graph is a forest.

## Passages inside a theta

Consider two distinct terminals, each a high or a middle vertex with an exterior incidence. We require a local score bound of $-11$ for a passage between them, including the terminals. As before we may use one route for the lower end and a different one for the upper end. In fact the following bounds give at most $-12$.

* Two highs on the same arm give lower end six via the middle vertex and upper end at least 24 via the other branches and one more arm.
* Two highs on different arms, near the same branch, give lower end six. The crossed route through the third arm, from the near branch to the far branch, uses four ordinary vertices and gives upper end at least 30. If near different branches, use lower end at most ten as above, then cross via the third arm from the **far** branch of the first high to the far branch of the second. This uses five ordinary vertices and gives upper end at least 37.
* A high and a middle vertex on the same arm are adjacent. From the direct lower end four one can switch to a route via both branches and another arm with upper end at least 29.
* A high and a middle vertex on different arms give lower end at most nine via the branch adjacent to the high. This route uses two ordinary vertices and at most two highs. For the longer route go first to the far branch of the high and cross the third arm. The five ordinary vertices give upper end at least 35.
* Two middle vertices give lower end at most eleven via one branch. Choose the one requiring at most one high, possible since their two arms have at most three highs together. Both middle vertices take nonexceptional turns towards the exterior. Via both branches and the third arm there are five ordinary vertices.

We justify interval coverage for these comparisons when leaving all other choices on a lifted cycle fixed. Every such lift is a non-triangular simple cycle, since the passage uses two highs or a middle vertex. Thus every route with $j=1,2,3$ ordinary vertices leaves at least $4-j$ ordinary vertices elsewhere, supplying width at least $3(4-j)$. A switch from one to three ordinary vertices works since the new lower end is at most sixteen and the old upper end at least nine in the high-high case. For two highs near the same branch first take the intermediate route via just the other branch with three ordinary vertices. For the adjacent high and middle vertex the old upper end is eight and the new lower end at most eighteen. The middle vertex takes lower end three, and on this route there are at most three highs since the three used highs can consist of two on one arm and one on another. The remaining width nine thus suffices by integrality. A switch from two to five ordinary vertices uses an intermediate route on three ordinary vertices. For highs near different branches cross the third arm starting at their near branches. For a high and a middle vertex use the far branch of the high alone. From two to three or three to four the bounds $16-14$ and $20-21$ suffice even without the full exterior width. From three to five the difference is at most $24-21=3$. In each comparison the reverse overlap follows as the preceding lower end is at most the next upper end. Therefore the full lifted intervals used in the comparisons have connected union.

## Contraction and charges

Contract every theta to a vertex, identifying these vertices whenever they have a common high. Retain all other edges, including loops and parallel edges, giving a connected bridgeless graph $J$. Its rank is $q-2N$ with $N$ the number of thetas, since the theta unions are glued along single high vertices in a forest. Also
$$
    2N\le\sum(d-1)\le h-1,\qquad q\ge h+1,
$$
so the remaining rank is at least two.

Use unaltered signed charges outside contractions and a high charge of one half on every incidence of the new vertices. Subtract six for each exit at a middle vertex. For each incidence-tree edge between a theta and a high, cut that tree edge and take the XOR of all retained edge coordinates at the component on the high side. Here a middle exit belongs to its theta node and a high exit to its own high node, and both incidences of a loop are treated in the same way. Give coefficient $-6$ to this XOR.

The XOR is nonzero. Let $x$ be this high. There is an edge at $x$ outside the chosen theta, since the high has degree at least four. Its other end is off the theta. Indeed a chord from $x$ to another middle vertex would form a triangle or a cycle with fewer than four ordinary vertices, since there is a path between them in the theta using at most two ordinary vertices. Branch vertices are full. In $H-x$ take a path from that neighbour to any other vertex of the theta, stopping on first entry. Close via a theta path to $x$ and the initial edge. The passage outside the theta starts on the high side of the incidence-tree cut and ends on the opposite side. It uses no edge of this theta. All other contracted edges lie within one or the other side, so its even projection to $J$ has XOR one. Equivalently, counting the boundary incidences on the high side modulo two gives one, including any passages through vertices outside the contracted component.

For a simple quotient cycle use the unique tree path between the two exit locations within a contracted component. An XOR is active exactly at a tree edge on that path. A traversal of one theta uses two terminals, each paid by one branch XOR or one middle exit. This gives score allowance $1-12=-11$ as required. A traversal through several consecutive thetas uses the previous local comparisons, subtracting one for each repeated high turn. This gives precisely the combined allowance since the contracted vertex pays its high unit only once. If both locations are the same high no theta is needed. Paths in distinct thetas can be chosen independently because the contact graph is a forest. These choices lift a simple cycle to simple cycles, including when the original quotient cycle is a loop. A loop at the same high is impossible by simplicity of $H$. The interval argument therefore gives score at least three for each quotient cycle, and the signed rank lemma applies because all added XOR coefficients are negative.

Finally a theta previously contributed $-2+3-2m=1-2m$ from its ordinary vertices, and contraction reduces the number of high units by $d-1$ per theta. Its corrections are $-6d-6m$. Thus the surplus decreases by
$$
                    1-2m+d-1+6d+6m=7d+4m .
$$
This proves the bound.
