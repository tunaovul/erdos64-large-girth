# Combining the two reductions at scales 8 and 16

**Proposed proof for review.** This note uses FREESHORT and its inputs, CUTJOINT and its inputs, and DEGREE_BONUS. Suppose $h\ge2$ and all rows except the highs are heavy. Take $r,p,u,\mathcal T$ as in FREESHORT, meaning the counts of triangles, one-high pentagons and unbalanced two-high singletons and the set of ordinary-ended theta classes, with the triangle openings chosen as there. Call these the first collection. From the remaining classes take each bundle on a pair of highs with at least $t=2$ arms of two ordinary vertices without internal highs, keeping just these $t$ arms. Call this the second collection. Leave any extra arm with an internal high in the graph. Put
$$
 G_1=8r+5p+3u+\sum_{\mathcal T}(7d+4m),\qquad
 G_2=\sum_{\mathrm{second}}g,
$$
where $d,m$ are as in FREETHETA and $g$ is as in DEGREE_BONUS including the CUTPRUNE row. Then the half-integer surplus satisfies
$$
                           S\ge3+G_1+G_2.                            \tag{1}
$$

## Contraction first

Let $J_F$ be the multigraph obtained by FREESHORT alone, retaining the original high locations in each contracted vertex. Call a supervertex the result of merging one or more highs and adjoining ordinary vertices. A high outside all contractions also counts as its own supervertex. Besides linear charges, FREESHORT uses negative coefficients on binary functions of the retained incidences. A passage between two different original highs in the same supervertex costs at most $-5$ including both highs. Indeed the tree path between them crosses at least one theta or unbalanced cycle. Each permits at most $-5$, with one subtracted per repeated high.

All second-collection arms have mutually disjoint ordinary interiors untouched by this contraction, by FREEBUNDLE and the triangle exclusion in FREEALLARM. Neither endpoint pair of such a bundle can be identified. A two-ordinary arm returning to the same supervertex gives a simple cycle of $J_F$ whose two ordinary turns cost at most two together and whose passage through the supervertex costs at most $-5$. This contradicts the cycle lower bound three of FREESHORT. Likewise no two originally distinct bundles acquire the same endpoint pair. Taking one arm from each would give a simple cycle of $J_F$. At one end it costs at most $-5$, at the other at most one, and the four ordinary turns at most four, impossible. The original endpoint pairs were distinct by FREEBUNDLE.

Colour the supervertices. Include every cut-pair bundle and every other bundle with ends of different colours as in CUTJOINT. Test cut pairs and nonzero XOR conditions on $H$ itself. Replace included arms in $J_F$ to form $J_0$, retaining all virtual edges for now. Record on each moved exit and virtual edge the location of the nearest original high. Delete the cut-pair virtual edges to give $J$.

## Projection and nonzero functionals

For a bundle $x-u_i-v_i-y$ on the original highs $x,y$, the parity of its old incidences at $x$ is the parity of the moved exits at $u_i$ plus the coordinate of the virtual edge, since the latter is the sum of the middle-edge coordinates. Similarly at $y$. Thus binary projection from $J_F$ preserves each high-side parity. All ordinary exits of the first collection are retained, even when their other end is moved. Every charged nonzero XOR of that collection remains nonzero on $J_0$. For XORs of the second collection use the original even-set projection as in CUTJOINT.

The paths for each cut-pair bundle still exist after the first contractions. Its pocket in $H$ is separated by two exterior edges of two of its ordinary vertices. No first-collection graph uses either edge since it avoids these vertices. Every contracted connected piece therefore lies wholly on one side. Apply CUTPRUNE §2 on the uncontracted highs for the selected bundles, then project its two bypasses avoiding all cut-pair virtual edges onto the supervertices, trimming walks if needed. Their ends remain distinct. One bypass uses both cut edges and otherwise stays inside the pocket. The other avoids the pocket and cut edges. This preserves connectivity and all nonvirtual nonbridges after the deletions since each virtual edge can be bypassed avoiding any designated nonvirtual edge. Projection from $H$ gives a nonzero coordinate at every retained nonvirtual edge in $J_0$.

For an XOR of the first collection consider the two cycles formed by adding a given cut-pair virtual edge $e=xy$ to these bypasses. At least one has the XOR zero. If its supervertex is inside the pocket, use the other bypass. If outside, use the pocket bypass. The only incidences outside the pocket in the latter cycle are the virtual edge and a moved exit at each end, both recorded at the very same original high there. Thus all first-collection functions vanish outside the pocket, including branch parities. Deleting $e$ cannot kill the XOR, since otherwise it would have been the coordinate of $e$. This works in any order. The same argument for the second-collection XORs is in CUTJOINT, since the separation still holds on $J_0$. Thus the coefficients counted in both bounds may still be used.

## Joint cycle comparison

Retain all first-collection corrections and use the charges of DEGREE_BONUS on included bundles. Its induction applies on $J$ with supervertices playing the roles of highs. Other linear terms add across a cut and other negative XOR terms do not increase the sum on the two children since their binary sum equals the parent. All inserted virtual edges are available. The additional unit of slack on a request to a visited vertex is unchanged.

For a terminal simple cycle, resolve virtual edges and detours as in DEGREE_BONUS using direct attachments at cut pairs. Inside each visited supervertex there are the following possibilities.

* A used virtual edge can omit a supervertex only when the other incidence is an exit at the same end of its own bundle. These locations were the same original high. No first-collection correction was charged. The same holds for two exits requesting one absent supervertex if their nearer high is omitted.
* An absent supervertex used for a detour is visited only by that bundle, at the required original high. No other detour uses it. The two-vertex request rule of DEGREE_BONUS needs a detour for only one of the two requesting bundles. Two requests to the same target at a single vertex belong to one bundle by uniqueness of endpoint pairs.
* At a retained supervertex the original locations of its two incidences determine the path within the first-collection forest, including the triangle and pentagon rules for ordinary exits. Those locations do not change when using other arms of the same bundle, since a retained end is always the same original high. Use the FREESHORT passage with high units already counted in adjacent portions subtracted once. Equivalently a nontrivial passage replaces the single supervertex unit by the score for its two locations.

All lifts are simple since ordinary interiors are disjoint and different contracted nodes contain disjoint sets of original vertices. The passage argument also works on a loop at a supervertex. Now perform the CUTPRUNE pocket switches at cut pairs. On the original lifted cycle the pocket is still separated by exactly its two edges, so its path may be reversed. The switch preserves each original high unless the other connection uses the other moved exit at this very same high in the same bundle. Thus it preserves the first-collection passages and corrections, with no passage needed at any omitted high. The independence of the switches follows as in CUTJOINT.

Consequently the bounds on lower and upper ends of the lifts add with the described removal of repeated high units. The separate overlap arguments in FREESHORT, CUTJOINT and DEGREE_BONUS apply in the original graph to each single change. In particular any width comparison requiring a non-triangle is made on a lift with a theta or unbalanced passage, a pentagon exit or an ordinary vertex of a two-high six-cycle, as in those proofs. Triangle choices already overlap. The union covers the required combined interval. This proves the bound three on each terminal cycle and completes the induction. Decomposition into edge-disjoint cycles gives the bound on all nonzero even sets.

## Rank and averaging

Let $T$ be the total number of arms in included bundles, and $B$ the number of included bundles other than cut-pair bundles. Let $N=|\mathcal T|$ and put $K_0=2r+2p+4u+2\sum_{\mathcal T}d$. The remaining rank is
$$
                       q'=q-r-p-u-2N-T+B.
$$
Each triangle and pentagon has an ordinary exit, each unbalanced cycle and ordinary-ended theta has at least two ordinary cubic vertices, and each included arm has a cubic vertex. Their ordinary sets are disjoint. Total high degree satisfies $K\ge\max(4h,K_0+2T)$. Hence
$$
 q\ge1+(r+p+2u+2N+T)/2+K/2-h
   \ge1+(r+p+2u+2N+T)/2+K_0/4+T/2,
$$
so $q'\ge1+u+\sum_{\mathcal T}(d/2-1)+B\ge1$. Any bridge is a virtual edge of nonnegative weight. The integer signed lemma gives a surplus at least three, allowing rank one. Costs at every supervertex begin with half a unit per incidence, so altering its degree adds nothing to its surplus contribution. Thus the first-collection gains persist and the second-collection gains add. Averaging over independent fair colours of the supervertices proves (1).
