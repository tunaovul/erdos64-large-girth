# A positive contribution at every balanced bundle with a cut pair

**New proposal, pending review.** This note replaces the zero-pair treatment in FREEZERO.md when only the bundles with a cut pair are selected. It does not assume the colour argument. Read FREETRI.md and FREEBUNDLE.md for the small-cycle facts, and the corrected [signed rank lemma](../bridge25_reviews/SIGNED_2026-12-25.md) for the surplus.

Let $h\ge2$ be the number of highs and let all other rows be heavy. Take any family of balanced six-cycles
$$
                      x-u-v'-y-v-u'-x
$$
with $x,y$ high and the other four vertices ordinary. The ordinary vertex sets are disjoint across the family. In particular these can be the balanced two-high singletons of FREEEARLY.md. In each cycle assume there is a pair of opposite ordinary vertices, labelled $u,v$ here, whose two exterior edges form a two-edge cut. An exterior edge uses the third slot at a vertex of the six-cycle. We choose just one such pair per cycle. Write $m$ for its six-cycle's total number of ordinary exterior incidences, $F$ for the number of lower-three turns taken on the six-cycle and $b$ for the number of eights. Then
$$
                   S\ge4+\sum(8-m-2F-b)\ge4+\#\{\text{chosen cycles}\}.       \tag{1}
$$
Indeed $m\le4$ and $F,b\le1$. Hypothesis (H3) enters in the first step. The improvement is useful in particular if both opposite pairs are cut pairs or if an eight takes its lower-three turn.

## 1. Two independent ways around each six-cycle

Delete the two exterior edges at $u,v$. All six listed vertices are on the same side. Write $P$ for the other component, called the pocket. The two edges are distinct. A direct edge $uv$ would be a chord of the six-cycle, giving a quadrangle. More generally this cycle has no chord and cannot share any ordinary vertex with a triangle, by the argument at the start of FREESHORT.md, which uses only the two-high and four-ordinary counts. One path between $x$ and $y$ goes through $u,P,v$.

Discard $P$ and remove the four ordinary vertices of the six-cycle, retaining any exterior edges at $u',v'$ by moving their incidences to $x,y$ respectively. We claim that **another path** from $x$ to $y$ exists in this graph. Suppose otherwise. In the graph without the moved edges call the two components containing $x,y$ respectively $X,Y$. Both contain vertices besides their high by the high degree and the absence of chords. In $H-x$ there must be a way from $X-x$ to the rest. Thus one of $u',v'$ has an exterior edge leading to $X$, and similarly the other has an exterior edge to $Y$. This accounts for both, so there is no other component.

The exterior neighbour of $u'$ must be in $X$, since otherwise its moved edge gives the desired path. Likewise the exterior neighbour of $v'$ is in $Y$. Consider the smaller graph on $X$ with a new port of weight 15, lower endpoint six, joining $x$ to the exterior neighbour of $u'$. The old passage excluding $x$ can go directly through $u'$ or via $u,v',y,v,u'$. The first interval has lower end at most four and upper end at least seven. The other has lower end at most seventeen and upper end at least 29. Closing through $X$ in the first way gives a non-triangular cycle, so there are at least three other ordinary vertices, providing interval width at least nine. The two closures cover the whole new interval. This yields a witness-free simple graph. Here and below any degree-three high left by a deletion receives a unit row. The new deficiency is $D_X+1$ where $D_X$ counts original ports in $X$, since $x$ lost two incidences and gained one. Thus by (H3)
$$
                  b_X+15\le15(D_X-1),\qquad b_X\le15D_X-30.
$$
The same holds for $Y$. The induced graph on $P$ has deficiency at most $D_P+2$, so $b_P\le15D_P$. Summing, the remaining four vertices are all cubic and together weigh at most 29. This gives $b(H)\le15D-31$, impossible. The claim follows.

## 2. Simultaneous removal of all virtual edges

In the original graph collapse $u,u'$ onto $x$ and $v,v'$ onto $y$, preserving the exterior edges. Replace the two middle edges by one virtual edge $e=xy$. Do this for every member of the family to obtain $J_0$. Loops and parallel edges are allowed. Let $J$ be the graph deleting all virtual edges from $J_0$.

For each $e$, the pocket is still separated off by its two exits. Every other six-cycle is entirely on one side of this cut since it uses neither cut edge. The two exits are exterior to the selected six-cycle at the ordinary vertices $u,v$, which lie on no other selected six-cycle. The two paths of §1 still project to paths after trimming walks. On the pocket side, use the two exit edges and the interior of the pocket. On the other side, use a path avoiding both the pocket and $e$, allowing the reattached exits at $u',v'$. Each may for now use other virtual edges.

We give the details that let us drop all virtual edges without losing either path. Partition the edges other than $e$ into the following two sets.
* $A_e$ consists of the pocket edges together with the two cut edges.
* $B_e$ consists of all remaining edges other than $e$.

Each set connects $x$ to $y$ by the previous paragraph. If a virtual edge $f$ occurs in one of these sets, one of $A_f,B_f$ lies inside that set with $f$ removed. Indeed, if $f\in A_e$, its two ends are inside the pocket of $e$. All of $B_e$ and $e$ lie together on one side of the cut for $f$, since they form a connected subgraph and neither cut edge at $f$ can be among them. If $f\in B_e$, apply the same argument to $A_e$ with $e$ added. In this case neither cut edge at $f$ can belong to $A_e$, since its incidence at the end of $f$ would have to be the very same exit as one of the two incidences of the cut for $e$. These incidences belong to distinct original ordinary vertices. This proves the containment, including the possibility of common high endpoints.

Induct on set size, replacing each virtual edge on a chosen path by a path in the indicated strictly smaller set. Each of $A_e,B_e$ therefore connects its two terminals even after all virtual edges are discarded. This proves connectivity of $J$ and preserves all nonvirtual nonbridges, since in replacing any virtual edge one can avoid an arbitrarily prescribed nonvirtual edge by choosing one of the two sides. All nonvirtual edges were nonbridges in $J_0$ by projecting original cycles as in FREEARM.md. In particular the chosen exit pair at each selected six-cycle is a cut pair in $J$.

## 3. The switch at a pocket

Use the signed charges of SIGNED at all vertices of $J$, giving half a unit at each incidence of a high. On every moved exit add the weak correction $w$ of FREEOPPOSITE.md. This is $-1$ for a seven whose turn on the original six-cycle is exceptional, $1$ for any other seven, and zero for an eight. It bounds the score when the exit is connected directly to its nearest high. For each chosen pair subtract **four more** on just the exit from $u$.

To justify these costs take a simple cycle of $J$ and first lift it by using all the direct routes. A used chosen pair occurs together. On either side of its pocket, we may change the connections from $u,v$ to the remaining cycle. At $x$ the direct connection from $u$ reaches $x$ if the other edge of the cycle there is not the exit of $u'$. Call this a free side. Switch this connection to one from $v$ via $u'$ to $x$. If the other edge at $x$ is the exit at $u'$, switch the direct $u-x-u'$ instead to $v-u'$, omitting $x$. Use the symmetric rule at $y$, swapping the roles of $u$ and $v$ and of $u'$ and $v'$. This exchanges the two attachments of the pocket.

The switches can be performed independently and in any order, and always give a simple cycle. For an explicit check, the pocket boundary has precisely the two exterior edges in question before and after all switches at **other** six-cycles. Each other six-cycle lies entirely on one side of that boundary in the original graph. Thus the current simple cycle using the pair has a single path through the pocket between these two exterior edges. Reversing the path and making the two new connections still gives a simple cycle. All newly used ordinary vertices belong only to the switched six-cycle, and an omitted high was using both of its incidences there on this same six-cycle. On a free side the high is retained. This covers switches with common high endpoints and does not require disjoint pockets.

The following comparisons count the local terminals but count a retained high only once. In taking a lower bound for the available interval we use the **smaller** lower end, and for its top the larger upper end.

* On two free sides the new route adds two ordinary vertices to the two original exit vertices, with no lost high. The upper end increases by at least fourteen. The resulting score comparison gains at least fourteen over the weak direct charge.
* On one free side the switch adds one ordinary vertex and removes one high. The upper end increases by at least six, so the comparison gains at least six.
* With no free side it removes both highs and keeps all four ordinary vertices. Use the switched lower end and the original upper end. Each exit turn has lower end at most $(r+w)/2$, with $r$ its row weight, even when its continuation changes. Thus the combined score is at most the weak direct charge minus four.

The switched intervals overlap after adding the fixed remainder of the cycle. With two free sides, the local lower end increases by at most ten, from the two extra vertices and a turn change of at most one at each original exit. The full direct cycle has at least four ordinary vertices, hence width at least twelve. With one free side the lower increase is at most six, and with no free side at most two. The reverse comparison is immediate in the first two cases from the larger top, and in the last case from a decrease of just two against width at least twelve. These width bounds apply also after any other switches, since a lift using the exits of the pair is never a triangle by §1. The set of choices is connected by single switches, and the local choices giving the indicated extrema can be combined. Hence the interval covered has score at least three. The signed charge with the subtraction of four per used pair dominates this score.

## 4. Summation

If $N$ six-cycles were chosen then $J$ has rank $q-2N$ since each reduction loses four vertices and six edges. This rank is at least two by the final rank argument of FREEZERO.md. For clarity, here the rank-one equality would force exactly $2N$ cubic ordinary vertices, one on each arm, and $h=N$ quartic highs using all their incidences on the selected arms. Each of the $N$ remaining pairs of exterior links then has the zero-coordinate condition in the original sense of FREEZERO.md, meaning that the two coordinates agree. The chain check and the final contraction there use precisely these equality conditions and exclude them.

The new surplus is at least four. The previous ordinary contribution at a selected six-cycle was
$$
                    4-2m-2F_{\rm port}-b_{\rm port}.
$$
The correction now is at most $-m+2F_{\rm cubic}+b_{\rm cubic}-4$ (subtract two for each cubic eight with a lower-three circle turn to get equality), and the unit contribution at a high is independent of its degree. This proves (1).
