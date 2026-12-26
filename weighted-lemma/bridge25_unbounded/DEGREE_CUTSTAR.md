# Balanced two-arm classes with a cut pair

**Proposed proof, pending review.** This covers the cases omitted from DEGREE_UNCUT where a pair of opposite exits forms a cut. In the notation of DEGREE_PRICE and ISLANDS, take $k=2$ and either value of $\epsilon$. Open both ordinary middle edges and, for $\epsilon=1$, one edge incident with the internal high on the extra arm. The operations and charges below pay 32 per opening, independently of every 32-cycle. They can be performed simultaneously with DEGREE_STAR16 and DEGREE_UNCUT. We use a different signed argument and the same openings as DEGREE_UNCUT, so its proof that no 32-contact survives applies unchanged. In the $\epsilon=1$ case there are three arms in the full geometric argument there.

## Layout

Write the circle in cyclic order
$$
                x,u,b,y,v,a
$$
with $x,y$ high. Use letters $u,v$ for the chosen opposite pair of ordinary terminals having exterior edges forming a two-edge cut in $H$. The component detached from the circle is their pocket. The other two ordinary positions $a,b$ may have exits or be ports. The numbers $F,E_8$ of circle defects and eights satisfy $F,E_8\le1$. The ordinary positions of these two arms belong to no other early class. Only the two arms are involved in the signed comparison. Except in the split case below, make the replacement of CUTPRUNE. Thus $u,a$ attach to $x$ and $v,b$ to $y$, and the virtual edge $xy$ is deleted. Use that proof for the two bypasses, connectivity and preservation of nonvirtual nonbridges. Use DEGREE_STAR §4 for simultaneous use with permanent stars.

Consider the components of the original graph after removing just the six circle edges. Keep as terminals the two highs and every ordinary position with an exit. Each high has exterior incidences. Every terminal belongs to a component with another terminal by 2-connectivity and the absence of chords. The pair $u,v$ forms one component on this list. Thus there are three possibilities.

* The two highs belong to different components. Then both $a,b$ have exits and each high is paired to one of them. This is the split case.
* There is a second cut pair, so the other components on the list are $\{x,y\}$ and $\{a,b\}$.
* All remaining terminals are in one component.

### Split case

Here replace the circle by a **permanent star** of DEGREE_STAR with both spoke costs zero. Every simple cycle at that centre pairs two terminals of one of the indicated components. Indeed each other connected piece uses no edge of this circle, hence lies in just one component and cannot connect distinct ones away from the centre. This includes the initial replacements at other cut pairs, and discarding virtual edges cannot add connections.

For ordinaries let $\eta_i$ be the improvement from DEGREE_STAR16, two at a hard seven, zero at a defective seven and one at an eight. Give the pair $u,v$ linear discounts with sum $-3+\eta_u+\eta_v$. Give $6+\eta_i$ to each of $a,b$. These satisfy the passage inequalities of DEGREE_STAR16 on just the permitted pairs, and every charged exit is a nonbridge. No XOR is needed. Since $\sum\eta_i\ge5$, the gain is at least $1-4-3+12+5=11$.

## Coordinates after pruning

For nonsplit cases let $p$ be the common edge bit of the two pocket exits in the graph after the replacements and deletions of the virtual edges. Also write $a,b$ for their exterior edge bits, using zero for absent exits.

In the third case all present bits among $p,a,b$ are independent on the reduced cycle space. Before any other virtual deletion one can realize the unit vector at $p$ by joining $x,y$ on the pocket side and closing through the component of $x,y$ off the circle. For $a$ use its path in this component to $x$, and for $b$ use its path to $y$. Neither of the other ordinary terminals can be internal to such a path since it has degree one off the circle. Project these even sets through the other operations, retaining the indicated bits.

For the second case write $q=a=b$. These equalities persist by the cut, and $p,q$ are independent by the same paths via the common component of $x,y$. For clarity, when activating the second pocket use the pair $a,b$ as the two pocket exits and interchange the names of the pairs. The pruned graph is the same.

To see survival for both cases, consider deleting any other cut-pair virtual edge $e$. Its two closed bypasses of CUTPRUNE are available avoiding all virtual edges other than $e$. One has all the bits under discussion zero. Indeed the entire original circle lies on one side of that pocket cut. If it lies on the exterior side, the bypass through the pocket cannot use one of these bits, since each of the cut edges enters the pocket from its own ordinary terminal, distinct from every terminal of this circle. If it lies inside, use the exterior bypass. This argument uses the paths with their original edges recorded, as in DEGREE_JOINT. Add the indicated closed bypass modulo two whenever a projected even set needs to lose the edge $e$. This leaves its bits unchanged. Consequently every nonempty XOR of the listed independent bits may be counted at full value in the signed sum.

## Direct charges and a single use

Give each moved incidence the old half unit plus
$$
 w_i=\begin{cases}
 -1 &\text{hard seven},\\
 1 &\text{defective seven},\\
 0 &\text{eight}.
 \end{cases}
$$
Write $N_i,M_i$ for the lower ends when continuing from that exit to the neighbouring high or ordinary vertex respectively, and $r_i$ for its row. Each of these two turns has score at most $w_i$. Let $R=\sum r_i$, summed over all four positions. We will allow further discounts depending on bits. Each discount is a sum of integer multiples of the bits and **nonnegative** integer multiples of their nonsingleton XORs.

Here is a way to verify the discounts one simple cycle at a time. For the proof on any one simple cycle in the final graph, freeze its chosen discount rules as specified below. We may temporarily add new stars at certain cut pairs. These auxiliary stars enter only a proof of the cycle lower bound, never the rank or total coefficient sum.

Suppose $p=0$ on this cycle and just one of $a,b$ is present. Write $i$ for the present exit and $j$ for its nearest high. Subdivide its connection to $j$ by a temporary centre, with two spokes to $x,y$. This replaces its incidence at $j$ by an incidence at the new centre and the spoke to $j$ on the tested cycle. Put $s=3-2F-E_8$ on the spoke to the larger high in the same global order as every other star, zero on the other spoke. Write these costs as $s_x,s_y$. They pass the high-to-high test by DEGREE_STAR16. Choose the absolute exit discount at this centre to be
$$
 c_i=\min_{k=x,y}\{\Phi(i,k)-\max(0,s_k-1)\},
$$
where $\Phi=1-2\min A+\max B$ uses the two actual arcs. These are exactly the other two tests of DEGREE_STAR. The incidence now costs $1/2-c_i$. Thus the ordinary cost on the tested cycle has decreased by
$$
                       D_i=c_i+w_i-s_j .
$$

Apply the induction of DEGREE_STAR to the resulting simple cycle including every such temporary centre. Only its descendants are needed. Neither unused pocket exit nor the absent ordinary exit at any temporary centre can appear in a descendant, since only spokes are inserted. Equivalently one may work in the graph consisting of the edges of the tested cycle and all spokes of the centres on it. New centres satisfy the same restriction on common contacts by the earlier-class meeting property. In a resolved cycle the extra passages at a temporary centre use any of the two original arms, with no other use of their four interior positions. A comparison at an ordinary terminal is in a common gap exactly as in DEGREE_STAR16. Comparisons at two highs use the overlapping intervals there, also if there was an extra arm left in the graph. The adjusted-cost lemma bounds the ordinary cost of the new cycle from below by three.

For the remaining cut pairs we give the frozen linear corrections in the next paragraph. They do not interfere with this induction. Indeed the temporary centres of the tested cycle can never join opposite sides of another pocket, since their original circles lie wholly on one side. Every resolved cycle is lifted first at the stars and then by the direct attachments and pocket switches, using DEGREE_STAR §4. In particular no switch can omit a high required by another passage. For this use, the original pruned rank calculation and survival of binary terms at the permanent stars are unchanged.

## Bounds for frozen charges

* With $p=0$ and both $a,b$ present, take just the direct corrections $r_i+w_i-2N_i$ on those two exits. These remain valid separately even if split between descendants. In the two-pocket case below we have a stronger rule for this situation.
* With $p=1$ use only a linear discount on one specified pocket edge. In a descendant the pair still occurs together or is absent. If absent, the original $w_i$ bounds suffice at any remaining exits. If present, the originally present set of other exits can only decrease. When one such exit remains on a simple cycle, it shares its high with that pocket edge by degree two on the cycle.

Write $D_p,D_{pa},D_{pb},D_{pab}$ for the following raw bounds according to the set of other exits still present. With neither, the direct lower sum through the two highs and the switched upper sum of CUTPRUNE give
$$
              D_p=R+w_u+w_v-2(N_u+N_v)\ge14 .
$$
With just $i\in\{a,b\}$ and the other position denoted $j$, use
$$
 D_{pi}=w_u+w_v+w_i+2+R+1
    -2\min\{N_u+N_v+N_i+2,\ M_u+M_v+M_i+4-f_j+1\},
$$
where $f_j$ is the circle defect indicator. The switch omits one high and adds $j$ as an internal position. This saves at least $r_j-1\ge6$ by the direct lower comparison. With both exits the switch omits both highs. Use
$$
 D_{pab}=R+4+\sum_i w_i-2\min\{2+\sum_i N_i,\ \sum_i M_i\}\ge4 .
$$
For the frozen discount always take the minimum of the applicable bound and all its subset bounds **retaining $p$**. This ensures validity on all descendants. The interval comparisons are those of CUTPRUNE §3. The bounds use the actual smaller lower choice and the larger upper choice on the same two paths there.

These checks apply simultaneously on any tested cycle, giving three for its signed cost with any stated discounts below the caps. The per-cycle temporary choices are not changes of the final graph. The discounts used on that final graph must themselves be fixed sums of linear terms and nonnegative XOR discounts. Then the ordinary nonzero-even-set and signed rank arguments apply just as in DEGREE_STAR.

## Choosing fixed discounts

In the two-pocket case take
$$
                2p+2q+12(p\oplus q).
$$
When only one pocket occurs use the $D_p$ argument for that pocket. With both use the four-unit bound at the chosen pocket. The sum of coefficients is 16.

With only the two pocket exits take $14p$. With one further exit $i$ take
$$
                      10p-4i+4(p\oplus i).
$$
This gives 14 on $p$ alone, six on both and zero on $i$ alone. No temporary centre is needed in these cases.

For four exits and independent $a,b,p$ use [the exact check](degree_cutstar_check.py). Give masks $1,2,4$ to $a,b,p$ respectively. For each input it finds seven integer coefficients $z_k$ satisfying
$$
  z_3,z_5,z_6,z_7\ge0,\qquad
  \sum_{k:\,\langle k,j\rangle=1} z_k\le C_j,\qquad
  \sum_{k=1}^7 z_k-4-\sum_i w_i\ \ge\ 9 .
$$
Here the pairing is the binary dot product of masks. The caps $C_1,C_2$ are $D_a,D_b$ from the temporary centres. The cap $C_3$ is the sum of direct corrections. The last four are the subset minima of the pocket bounds in mask order. Use $z_k$ as the discount on the XOR of the indicated bits. The search subtracts small nonnegative integers from the seven caps and applies the inverse binary transform, then verifies each accepted candidate directly with integers. Success needs only the displayed feasibility.

For each of the four vertices the six states are the possible tuples of the eight indicator, circle defect, defect at the exit towards the next position and defect at the exit towards the preceding position. Only $F,E_8\le1$ are imposed. Run

    python3 -I degree_cutstar_check.py 1
    python3 -I degree_cutstar_check.py -1

The [forward](degree_cutstar_1.log) and [reverse](degree_cutstar_-1.log) traversals check both high orders. Removing three units of price gives 12 failures in either traversal.

| $E_8$ | $F$ | tests | minimum signed gain | minimum price |
|---:|---:|---:|---:|---:|
|0|0|2|9|72.4167|
|0|1|16|9|70.4167|
|1|0|16|9|68.9244|
|1|1|104|9|66.9244|

## Price and rank

In the nonsplit cases the old gain formula of CUTPRUNE now gives
$$
 G=O-\sum_{\rm exits} w_i+\sum z_k,
$$
where $O$ is the sum of the old four ordinary contributions and the last term denotes the sum of fixed discounts, including signed linear terms. In fact the correction $-4$ at a chosen exit in CUTPRUNE has simply been replaced by the new terms. For $m$ exits this gives at least $4-m-2F-E_8$ before fixed discounts. Thus $G\ge13$ for two exits or two pockets, $G\ge8$ for three exits and $G\ge9$ for four exits. The split case had $G\ge11$. The ordinary positions of all these circles are disjoint. The permanent stars and all prunings lose at most the ranks allowed in DEGREE_JOINT, with cost one for each split circle instead of two, so positive rank remains. No temporary centre counts here.

Use the prices $I=5.642325$, $A=1.4923$, $g=3.9384$ of ISLANDS for high incidences, cubic sevens and signed gain. Opening $ub,va$ gives ordinary loss
$$
 L=\sum_{\rm exits}(4-N_i)+\sum_{\rm ports}(4-f_i)
     \ \ge\ 16-3m-F-E_8.
$$
At four exits the table uses $4I+(4-E_8)A+4\cdot0.10815+gG+2L$. This same price lower bound using $G=9$ and $L=4-F-E_8$ covers the split and two-pocket cases. At three exits take $4I+(3-E_8)A-0.1236+8g+2(7-F-E_8)>64$. At two exits $4I+13g$ alone suffices.

For an extra arm the positions are all sevens. The price on the first two arms is at least $70.4167$ by these bounds, and at least $72.4167$ if $F=0$. For an unshared extra arm add $4I+2A+1$ from four incidences, two cubic sevens and a deletion at the internal high, reaching 96. For a shared extra arm $F=0$ by FREEEARLY. Delete at the internal high next to the unshared ordinary position. This is a hard cubic seven, losing one. Add $3.5I+1.5A+1+2$, also reaching 96. This proves the claim for both values of $\epsilon$.

The proof uses the original earlier structure, CUTPRUNE, DEGREE_JOINT for rank and nonzero projections, DEGREE_STAR and DEGREE_STAR16 for simultaneous lifts, DEGREE_UNCUT for the geometric conclusion, and ISLANDS for the numerical prices. It makes no claim on 32-cycles disjoint in edges from these opened classes.
