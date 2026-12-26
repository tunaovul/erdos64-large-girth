# Simultaneous contraction of triangles and one-high pentagons

**Proposed proof.** Use FREETRI.md and FREEBUNDLE.md with $h\ge2$ highs and otherwise only heavy rows. Let $r$ count triangles and $p$ count cycles with one high and four ordinary vertices. Then
$$
                                S\ge 4+8r+5p.
$$
The proof uses the same binary charges as in FREETRI.md.

## Disjoint interiors

Each of these pentagons belongs to the second mass window and all four ordinary turns have lower end four. In fact its maximum mass is $4\cdot6+1<32$, and the first window allows only triangles. Thus it uses sevens and at most two eights. No ordinary vertex of the pentagon can occur in a triangle. Such a vertex would have to be a seven taking its exceptional turn in both, so the other seven of the triangle would also occur in both with the same turn, forcing the pentagon to be the triangle. All these pentagons therefore survive opening the triangles.

Two different one-high pentagons cannot share any ordinary vertex. By the meetings bound of FREEBUNDLE.md they would have to belong to the same bundle. Since a pair of high ends requires at least two highs on a cycle, the ends must be ordinary and there are three arms. At both branch vertices the two pentagons take different turns of lower end four, so both branches are eights. Every pair of arms thus gives a one-high pentagon because at most one high is allowed in the presence of two eights. But the total high count on the three cycles is even, since each internal high occurs twice.

## Turning intervals

Contract all the pentagons as well as all the triangles onto their respective highs, deleting their own edges and retaining all other edges. Let $J$ be the quotient. Each ordinary vertex of a pentagon has at most one exit, meaning an incidence outside that pentagon. At least one exit occurs by 2-connectivity. Label the vertices in order $x,1,2,3,4$ with $x$ high. Two exits are partners within this pentagon if their indices differ by two.

At a single exit continued to $x$, compare the lower cost of the shorter route with the upper cost of the longer, **excluding** $x$. Twice the former less the latter is at most $-6$. At index one or four it is at most $8-28$. At index two or three it is at most $14-21$ for a seven since its exit turn is nonexceptional, or $16-22$ for an eight. Thus assign an extra $-6$ at such a passage on top of the ordinary high unit. This applies independently when arriving and leaving via different contracted cycles, using the triangle bounds of FREETRI.md for triangle exits.

Between two exits on the same pentagon use the better lower and the better upper from its two arcs, including the high if used. If consecutive along $1,2,3,4$ the score is at most $16-29\le-11$. For the outer pair $1,4$ the shorter route via $x$ costs at most $7+j$ at the lower end, where $j$ counts eights at the two exits. The other route has upper end at least $28+j$. Thus the score is at most $-14+j\le-12$. Both cases allow the high unit less six on each exit.

For partners the two routes use three ordinary vertices each, one route also using $x$. If $j$ of the two exits are eights, the lower ends of the two routes sum to at most $21+j$. Each seven at an exit contributes three twice, each eight contributes three and four since it already takes a lower-four turn on the pentagon, and the interior ordinary turns cost four. The larger upper end is at least $22+j$. Thus the combined score is at most $-1$. This permits the high unit less one per exit, in place of six.

For clarity these comparisons are valid on a simple quotient cycle even when the intervals at one contracted vertex alone do not touch. Each arc choice lifts to a simple cycle, and choices at different contractions are independent. A loop after contraction also uses two such exit incidences or one exit and an edge to the high, and is covered by the same argument. If the quotient cycle uses any pentagon exit, every lift contains a nonexceptional seven turn or an eight there, hence is not a triangle. It has at least four ordinary vertices by FREEBUNDLE.md. Begin with the routes using fewer ordinary vertices, breaking ties in favour of the smaller lower cost. The alternative lower cost at a single pentagon exit leading to the high increases the cost of this portion to at most sixteen, while its original upper cost is at least seven. In the only case of a one-ordinary route the rest supplies width at least nine from three other ordinary vertices. On the two-ordinary routes the upper cost is at least fourteen, an alternative lower cost is at most seventeen, and the rest supplies width at least six. On the three-ordinary routes upper costs already exceed the opposite lower costs. These comparisons use $x$ only once, omitting its cost on a passage from one exit to $x$ alone. The shorter ordinary-count route always has the smaller lower cost if counts differ, by the row bounds here. Wider choices elsewhere cannot decrease the available width. The triangle choices already overlap. Thus changing routes one at a time covers the desired interval, which consequently avoids every target.

## Binary charges and their support

Use the previous triangle charges. At a pentagon exit with no partner subtract six. At each partner exit subtract one and give coefficient $-5$ to the XOR of the two partner coordinates. These charges give exactly the allowances above on simple cycles. When an XOR is identically zero, omit its coefficient in the total sum. Negative coefficients still give the required lower bound on all even sets by decomposition.

In each pentagon with any exit at least one exit is single or has a nonzero partner XOR. Indeed in $H-x$ take a shortest path from the four ordinary vertices to a neighbour of $x$ off the pentagon, and close it via $x$. Such a neighbour exists since $x$ has degree at least four. There is no chord joining $x$ to an ordinary vertex of its pentagon because that would give a triangle there. The cycle uses exactly one pentagon exit. Its even projection after **all** contractions retains this property. The same argument works for a triangle as before, so all the triangle XORs are nonzero.

Let $s$ be the number of single exits, $j$ the number of partner pairs, $k$ the number of their nonzero XORs, and $b$ the number of eight ports on this pentagon. Then $s+k\ge1$ and $b\le\min(2,4-s-2j)$. The old ordinary contribution to surplus was $4-2(s+2j)-b$, since port eights take turns with lower end four and both cubic rows contribute minus one. The new correction is $-6s-2j-5k$. The gain
$$
                        4+4s-2j-b+5k
$$
is at least five. If $s=0$ this follows from $k\ge1$ and $b\le4-2j$. For $s\ge1$ use $b\le4-s-2j$.

The quotient is bridgeless and retains all the highs. Hence $S\ge3+8r+5p$ already by positive rank. From $8S\le9h+29$ it follows that $40(r+p)\le9h+5$. Therefore the quotient rank $q-r-p\ge h+1-r-p$ is at least two. The integer rank lemma gives the stated inequality.
