# PROVED conditional on the listed inputs — including balanced two-high circles

Consider at least two highs, all ordinary rows heavy. Use night02's openings through 16. **If every surviving scale-32 cycle is isolated in the sense of night03, this is impossible, even allowing the balanced two-high cycles.** Isolation means no edge is on another cycle of scale at most 32 in the original H. Thus the ordinary vertices on such a cycle are also disjoint from all other such cycles and all earlier classes, by degree. Highs can be shared.

This proof assumes the same inputs as HIGH32, including the gains, disjointness and opening structure through 16, with the corrected comparisons from night04 FREEARM and FREEALLARM. It also assumes the simultaneous contraction, passage and block assertions of night03 ISOLATED. Some dependencies cited in those proposals, such as FREEFIVE, are not included by that name in the supplied leads. I do not use the finite computation there. This is a conditional result, not a verification of those dependencies.

## Prices

Apply TAIL after openings through 32. Use original allowance M and loss L as in DEGREE_PRICE, beginning at half original degree and ending at the floor at highs. In (1) of that file we can add
$$
 \delta(M-L)+\lambda(b-15D+30-E),
 \qquad \delta=0.0309,\quad\lambda=0.01545.
$$
Indeed $32q\le32R+(2-\delta)(M-L)$ and the parenthesis multiplying $\lambda$ vanishes. Take $\beta=0.4923$. After the baseline $S\ge3$ the constant $2-6\beta+(1+\beta)E+\lambda(30-E)$ is strictly positive, since $1\le E\le23$. Pay 32 per edge deletion. Decimals below are exact.

* Use $I=5.642325$ per high incidence with at least $1.86$ extra per incidence at degree at least five. Give each high incidence $\lambda/4$ from the weight term. At degree above four this uses $\lambda(d-4)/4$ more than the high's share, allowed since $((33+9\beta)-\lambda)/20>1.86$.
* Use $A=1.4923$ per cubic seven, $g=3.9384$ per unit of gain in S, $7\beta-1=2.4461$ per eight port and at least 9 per lower-three port.
* Include $2L+\delta(M-L)$ vertex by vertex. At each high incidence count $1/2$ in M, and $1/2$ lost if deleted. This is conservative at odd remaining degree. For ordinary vertices add $\lambda$ times their weight minus $15\lambda$ per port. Thus a hard port seven breaks even with zero loss, since $4\delta=8\lambda$. A soft port seven can use its lower-three bonus to cover $2\lambda$. The fifteen-port term $24\beta-12=-0.1848$ is covered by $6\delta$ at lower end six or by its lower-four bonus. Every vertex can be left uncharged at nonnegative total. Additional losses at a vertex always increase its payment. In particular a cost L already guaranteed can be credited at $2L$ if we separately allow for any negative port term.

## Earlier openings

As in HIGH32 take the early estimates of DEGREE_PRICE. Here the possible debit from each seven or eight port is at most $8\lambda$ when we spend $2L$ and ignore all residual mass.

* Triangles have $8g+2I$ and unbalanced singletons $3g+4I$, sufficient even allowing four port debits. Ordinary-ended thetas have at least $21g$ for two and need no mass loss. One-high pentagons have $5g+2I$ and at least two sevens since their upper sum is at most 31. Use A at a cubic seven or open on a port seven costing at least three in lost allowance. With a cubic seven there are at most three ports, giving at least $32.09815$, and without a cubic seven take the port opening. The seven payments are separate from arm classes by the early-class assumptions. After the triangle openings, distinct scale-16 classes cannot touch a one-high pentagon in an ordinary vertex since a shared edge of length at least 2.5 forces a short difference with a cycle of mass 17. Use the singleton property from the early structure for the pentagon itself.
* Use the arm notation as in HIGH32 with I and A now **prices**, not counts. For $t=1$ take $5.5I+2.5A>34$ without losses. For $t=2,\epsilon=0$ take $4I+A+6+g-16\lambda>33$ or $4I+3A+2+g>32$. For $t=2,\epsilon=1$ the minimum is $7.5I+5.5A+6+2g>64$ at four exits. Each port gains at least $6-A-g/4-8\lambda>0$ compared to this minimum.
* For $t\ge3$ the surplus after paying for deletions is at least
$$
 12.5693-1.91555t+0.4457P_{\rm ports}+3.4788875\epsilon .
$$
This works through six, and thereafter use the extra $1.86$ per incidence at the two ends on the first t arms. Those incidences are disjoint from any other payments of degree excess.

## At least two highs at scale 32

Use $u,j,w$ of HIGH32. If $j\ge3$, then $6I>32$ already. If $j=2$, the circle contains eight ordinary vertices, all sevens and eights, with at most five eights and at most one lower-three turn. Indeed at $u=7$ one needs at least two fifteens, too much, and at $u\le6$ the bounds $4u+2w+2\ge33$ and $7u+8w+2\le63$ are incompatible. Nine ordinary vertices cost too much. The original allocated mass of this circle is 34 except for a possible soft port losing one. If p counts ports the $\lambda$ contribution is $\lambda(b(C)-1-15p)$, since four high incidences get one unit of weight in total.

### No ports

On each ordinary vertex mark either incident circle edge if deleting it leaves a turn with lower end three, marking both if possible. A hard seven gives two marks, a soft seven one, a hard eight one and a soft eight zero. Thus with a cubic sevens on this circle there are at least $8+a-1\ge10$ marks. There are ten edges. Either some edge has two marks, giving loss at least two, or every edge has a mark and an edge to a high gives loss at least 1.5. With $b(C)=66-a$, payment is at least
$$
 4I+aA+3+32.5\delta+(65-a)\lambda
 \ \ge\ 4I+3A+3+32.5\delta+62\lambda
 =32.00835 .
$$
In particular the estimate needs only half a unit per removed high incidence, regardless of any other openings.

### Ports

At a lower-three port delete an incident edge, earning at least $4I+9+6-64\lambda>32$. Otherwise the ports all have lower end four. At least one ordinary vertex is cubic. If all were ports remove the longer arm's ordinary interior. Both ends are high so the deficiency falls by the port count removed while each weight lost is at most eight. H3 applies at strictly smaller order. Thus $p\le7$. A deletion incident at a port gives at least
$$
 4I+8+30\delta+(57-15p)\lambda .
$$
For any eight port or cubic seven add at least A, giving more than 32 even at $p=7$.

This leaves only port sevens and cubic eights, with at least three ports. Adjacent ports can be opened for loss eight. Otherwise $p\le5$ by nonadjacency. If any port neighbours a high, opening that edge gives at least $4I+9+29.5\delta-18\lambda>32$. If no port neighbours a high, each arc with s ports needs at least $2s+1$ ordinary vertices. Thus $p=3$ and both arcs alternate, starting and ending with cubic eights. In lengths one and seven there are two eights flanked by ports, at least one hard and allowing deletion at a port for loss five.

In lengths three and five use a single unbalanced contraction under the night03 rules (simultaneously for all such circles). Label ordinary vertices from 1 through 8 along the arcs with highs before 1 and 4. Ports are 2,5,7. Give a linear discount of two at exit 1 and no others, merging both highs. The resulting gain is $1+3-5+2=1$. Here are the passage checks with $\phi=1-2\min a+\max b$ from night03.

* High to high has score at most $28-37=-9$. High to exit has lower sum at most 18 on one arc and upper at least 37 on the other, so $\phi\ge2$.
* At nonopposite exits in ordinary cyclic order, the shorter ordinary count is at most four, the longer at least six, so $\phi\ge1-36+42$. The only opposite exit pair is 4 and 8. Their arc through five ordinary positions and no high has lower sum at most 20. The other has upper sum at least $35+2+2=39$, so $\phi\ge0$ as needed.

Now $4I+8+g-24\lambda>32$. The simple gain requires no new XOR. This is the only two-high shape in this proof using an extra contraction.

## Zero and one high

Use the zero- and one-high contraction rules of night03 including its repayment of two per zero XOR by blocks. The zero-high circle has nine sevens with $m\ge2$ exits and $F\le3$ soft turns. The gain is $8+m-2F$. For $m\ge5$, already $7g+5A>32$. For $m=3,4$ use the gain, the cubic sevens and opening at a port. If no soft port occurs, at least
$$
 5g+3A+8+32\delta+(63-90)\lambda>32
$$
is available. For $m=2$ and no soft port $F\le2$, so take $6g+2A+8-42\lambda>32$. With any soft port at $2\le m\le4$ we have at least $4g+2A+9+6-42\lambda>32$.

One high means eight ordinary vertices all hard, with at most six eights. Use gain at least three as in ISOLATED. Write p for ports. Adjacent ports pay by opening between them, since $2I+3g+16-64\lambda>32$. Otherwise if there is a port, $p\le4$. Open at it to get
$$
 2I+3g+8+29\delta+(56-15p)\lambda
$$
plus the cubic seven and eight port terms. Either one term of at least A suffices, or all exits are eights and all ports sevens. In that case add $(8-p)\lambda$ for the eights. The minimum at four ports gives $2I+3g+8+29\delta$, slightly **below** 32. But for four nonadjacent ports at least one consecutive pair of ports in the ordinary ordering is separated by just one hard eight (there are only four eights). Deleting one of its two edges toward a port gives loss five and the extra $2-\delta$ suffices.

If there are no ports, a deletion losing two units is possible. At least two sevens mean at least ten marks on nine edges by the same argument as above. With at least three sevens, $2I+3g+3A+4+29\delta+56\lambda>32$. With six eights use gain at least four in place of three, as follows.

All four opposite pairs have both exits present. If at least two XORs are nonzero we have gain at least six. Otherwise there is one nonzero by ISOLATED and a zero pair is available. At such a pair, with v eights among its two endpoints, the arc lower sums total $37+v$, and the upper sums total $71+6+v$. Thus
$$
 \phi\ge 1-(37+v)+\lceil(77+v)/2\rceil\ge 2 .
$$
Give one further linear discount of one on one exit in the zero pair. This is valid since in the reduced graph a cycle using one always uses both. In particular the induction cutting a cycle into cycles of that graph never produces a single use. Equivalently the extra linear discount can be applied after projection on the reduced cycle space. The paired use originally had net discount zero. The block repayment is unaffected since the extra term is linear. This proves the gain, and $2I+4g+2A+4>32$.

Together the payments contradict the strict positive constant. For the rank hypothesis of the simultaneous contraction use precisely the isolated-circle count of ISOLATED, with only the three kinds actually contracted here. The other circles are opened solely for the tail and need no projection in the surplus argument.
