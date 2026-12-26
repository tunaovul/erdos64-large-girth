# The first mass window with arbitrary highs

**Proposed proof.** Let all vertices of H except $h\ge2$ highs have rows in $\{7,8,15\}$. Write $K$ for total high degree. Use mass $1$ at highs and $4,4,6$ at the other rows respectively. A cycle with $t$ highs, $u$ other vertices including $i$ fifteens, and $v$ eights has mass
$$
 L=4u+2i+t,\qquad b(C)=7u+8i+t+v\ge 8L/5,\qquad a(C)\le L,
$$
since $u\ge t$ by independence. Therefore $P<L<5P/4$ for some dyadic $P\ge8$, as $u\ge2$ and $a(C)\ge7$.

In the first window $P=8$ only triangles with one high and two sevens are possible, and both sevens have their exceptional turn on that triangle. Conversely every triangle is of this form. Indeed a triangle with no high has three heavy vertices with $a\le18$ and $b\ge21$, hitting sixteen if there are no fifteens, and hitting sixteen or thirty-two otherwise. With one high, any fifteen or eight allows sixteen, and the two sevens require both lower ends four to miss eight.

Write $r$ for the number of triangles. Then the half-integer surplus of SIGNED.md with actual active port turns satisfies
$$
 S\ge8r+4.
$$
Thus with $a,b_8,f$ counting cubic nonports of the three respective heavy types and $p_8,p_{15},z,e,y$ as in HIGHTHREE.md,
$$
 E+a+7p_8+57f+24p_{15}+16z+16e+32y+64r\le9h-2 .
$$
In particular $65r\le9h-3$ since each triangle needs at least one cubic seven and $E\ge1$.

## Contracting all triangles

Distinct triangles share no seven. A shared seven would have to use the same exceptional turn on both, impossible in a simple graph. Each pair of triangle sevens has at least one exterior incidence, by 2-connectivity and the presence of other highs. Contract both sevens of each pair to their high, discarding the three triangle edges. Use multigraph conventions throughout. This retains a connected bridgeless graph $J$ with all highs. Its rank is $q-r$ where $q$ is the rank of $H$. A contracted high of original degree $d$ loses one degree per pair with just one exterior incidence, and nothing for a pair with two.

At each high in $J$, every incidence coming from a triangle seven is called an exit. The two exits from the same pair, if present, are partners. For a simple cycle of $J$ there are the following choices in lifting it at a high. Intervals below include the high when used and all seven turns involved there. An exterior passage through a seven and one triangle edge always uses a nonexceptional turn.

| used exits | interval covered | twice the lower end less the upper |
|---|---|---:|
| none | $[1,1]$ | 1 |
| one | $[4,15]$ | −7 |
| two, different pairs | $[7,29]$ | −15 |
| two partners | $[6,15]$ | −3 |

For each unpaired passage to the high one can go directly with interval $[3,7]$ or via the other seven with interval $[7,14]$, then add the high. Between partners one can go directly along the edge of the sevens with interval $[6,14]$, or via the high with interval $[7,15]$. Lifts are simple since each contracted vertex is visited only once, and choices at distinct highs are independent. This includes parallel pairs. A loop would need an exterior edge between two different pairs at one high by simplicity, already excluded by the two-exit interval containing eight. The union of lifted intervals covers the sum of the displayed intervals and all other actual turns. It therefore avoids the targets and has twice its lower end less its upper end at least three.

## Binary charges

Give each edge of $J$ the incidence charges of SIGNED.md on its ends, using half a unit at every high incidence. These are integral edge costs. On each exit without a partner subtract eight. On each partner exit subtract two and additionally give coefficient $-6$ to the linear functional which is the binary sum of the edge coordinates of that partner pair. These adjustments give exactly the last column at the highs on individual cycles.

All the new functionals are nonzero. To check a partner pair at a high $w$, use 2-connectivity of $H$ to find a path in $H-w$ from one of the two sevens to another neighbour of $w$ outside this pair, which exists since $d\ge4$. Take a path with as few edges as possible from the pair to the set of such other neighbours. It starts by traversing exactly one exit and never returns to the pair. Close it via $w$ and project its even edge set to $J$ by contraction. The retained edge vector is even, with exactly one of the two partner edges.

The signed cost is at least three on any nonempty even edge set of $J$. Decompose into edge-disjoint cycles. Edge terms add, and each XOR term is at least its sum over the cycles since its coefficient is negative and its binary value on the sum is at most the sum of the binary values. Thus the signed rank lemma applies with the added functionals.

The surplus (coefficient sum less rank plus one) decreases by exactly eight for each triangle. Indeed the contribution after subtracting half the excess of degree over two is one at a high regardless of degree, minus one at a cubic seven and one at a port seven on its exceptional turn. For a pair of cubic sevens their old contribution $-2$ is replaced by $-2-2-6=-10$. For one of each the old contribution zero is replaced by $-8$.

The rank of $J$ is positive as it is connected bridgeless with at least two vertices. This already yields $S-8r\ge3$ by the rank-one bound or the integer rank lemma. With $8S\le9h+29$ it follows that $64r\le9h+5$. Since $q\ge h+1$ by high degrees alone, $q-r\ge2$. Now the rank lemma gives the claimed $S-8r\ge4$.
