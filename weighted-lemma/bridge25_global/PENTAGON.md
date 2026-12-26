# Pentagons of threes, 25 December 2026

**PROVED, refereed by a fresh Astra run only (astra64_ref_pent25).** In a high-free uniform weight-three instance at any D, no pentagon contains a port. In fact, the same conclusion for a particular all-three pentagon holds under the mixed-row sufficient conditions at the end.

Here the deficit is the sum of the vertex shortfalls from degree three. Write $E=b-15(D-2)$. In the uniform case $n\equiv D\pmod2$, so $E=3n-15(D-2)$ is divisible by six. Hence $E\ge6$ by (H2). Every simple cycle on $L$ vertices has interval $[2L,3L]$. The only allowed order below nine is five.

Fix a pentagon $C$ with at least one port. Let $k$ count its nonports. It is chordless and each nonport has one link out. The outside endpoints of those links are distinct, since otherwise two adjacent or distance-two vertices on $C$ give a triangle or a square. Two-connectivity, $n>5$ and the existence of a port on $C$ give $2\le k\le4$.

## Replacement rules

Keep all outside vertices, edges, rows and slots. We replace the entire pentagon by a tree attached to its $k$ links. We call the $k$ original nonports the exits. A route on the new tree must use distinct exits.

For a single passage with adjacent exits, the old choices offer
$$[4,6]\ \cup\ [10,15].$$
For a single passage with exits at pentagon distance two they offer
$$[6,9]\ \cup\ [8,12]=[6,12].$$
The outside path contributes $[2q,3q]$ where $q$ counts its vertices. With adjacent exits, $q\ge3$ since the direct arc otherwise gives a cycle of order three or four. Thus the two intervals in the adjacent case overlap or touch after adding the outside path, covering every integer from $2q+4$ to $3q+15$. For distance two the corresponding range is $[2q+6,3q+12]$. Lowering either lower endpoint by one is harmless since it is even and all targets are even.

* With $k=2$ or $3$, use one vertex of row 7 and a neighbouring vertex of row 3. Let one exit link attach at the 3 and the rest at the 7. If $k=3$, choose adjacent exits for the two links attaching directly at the 7. Such a pair exists since the independence number of a pentagon is two. Give that pair the exceptional turn $[4,7]$. All cross passages can be given $[5,10]$ in total by using $[3,7]$ towards the 3 at the 7. The new weight is ten, and the new deficit $4-k$ is one below the previous $5-k$.
* With $k=4$, the nonports form a path on $C$. Split them in order into two adjacent pairs. Use an edge joining a 7 to a 3 with one pair assigned to each. Subdivide one of the two exit links at the 3 by one unit vertex. The pair turn at the 7 is $[4,7]$. A passage within the other pair uses $[3,4]$. Cross passages have $[5,10]$ or $[6,11]$. The new weight is eleven, and the deficit remains one.

Each single passage interval lies in the permitted ranges above, including the one-unit relaxation of the lower endpoints. In the four-exit case a cycle can have two passages. They must be within the separate pairs, since any cross passage uses both branching vertices. The two passage intervals add to $[7,11]$. They can be replaced simultaneously by the disjoint direct arcs of the two pairs, which add to $[8,12]$. The two exterior paths have an even total lower sum, so once again the lower difference of one loses no even target. Replacing these passages preserves a single simple cycle, as the pairing and the disjoint exterior paths have not changed. A cycle outside the tree already occurs in the original graph. Hence (H1) implies the smaller graph has no witness.

All these graphs are simple. With $k=2,3$ the smaller deficit and weight loss of five leave excess $E+10>0$. With $k=4$ the excess is $E-4>0$. Both contradict (H3).

## Consequences

Suppressing any port in the uniform case leaves a smaller simple graph with deficit $D-1$ and weight $3n-3$. By (H3) it has a witness which must use the new edge. Restoring that port gives an original cycle on $L$ vertices. Some target $t$ lies in $[2L-2,3L-3]$ but outside $[2L,3L]$, so by parity $t=2L-2$. Thus **every port belongs to a cycle of order $9,17,33,\ldots$**. This uses no uniformity assumption on which port (H5) concerns.

In addition, raising just that port to the row of weight 7 increases the top by four and does not lower the bottom. By (H4) some cycle on $M$ vertices through the port has a target in $[3M+1,3M+4]$. The pentagon exclusion and the allowed order test imply $M\ge10$. For $L\ge9$ of the preceding form the next target above $3L$ is $4(L-1)$ and differs from $3L$ by $L-4>4$. Thus **each port has two different cycle orders**, one forced by suppression and one by raising.

## Mixed-row extension

For an all-three pentagon use the same replacement when the following sufficient hypotheses hold.

1. There are no chords, and the exit links reach distinct outside vertices.
2. Every exterior path between exits, with slots towards the links, has even lower sum. For adjacent exits assume also width at least three. These conditions suffice for the two-passage argument by adding lower sums.
3. In the four-exit case assume $E\ge5$.

No lower bound on $E$ beyond (H2) is needed in the two- or three-exit cases. No claim is made that the exterior conditions are automatic for arbitrary mixed rows.

## Independent check

The [referee](../astra64_ref_pent25/REVIEW.md) also verified all 25 exit placements and the two-passage cases independently. With even exterior lower sums, width two is sufficient for adjacent exits. With two exits one can use the deletion bound without any exterior hypothesis.
