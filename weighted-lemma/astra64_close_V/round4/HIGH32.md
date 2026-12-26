# PROVED conditional on the early openings and arbitrary-degree geometry of night02

In the branch with h at least two highs and every other row heavy, use the openings through 16 in night02 DEGREE_PRICE. Count an incidence at a high as free if it has not been used by any of those early classes, including the triangles. Then **there must be a surviving cycle at scale 32 using at most eleven free high incidences**. Even if all the scale-32 classes overlap, it is impossible for every such cycle to have twelve free incidences. This counts incidences, so both or just one at a visited high can be free.

The proof also gives an alternative test on individual cycles and pairs with unequal available payments. I take as hypotheses the opening structure and disjoint accounting inputs listed in DEGREE_PRICE, DEGREE_JOINT including its gains and earlier dependencies, the original strict mass windows, and DEGREE_CLASS and DEGREE_PACK. I use the central-path proof, not just the numerical consequence of DEGREE_PACK. These are proposals, not all independently verified here.

## A different choice in DEGREE_PRICE

Use its notation, including K for the total degree of highs, a for the number of cubic sevens, f for the number of cubic fifteens, S for the corrected surplus and E for $b-15(D-2)$. Use original vertex masses $1,4,4,6$ for highs, sevens, eights, fifteens. Measure edges by the half-sum of the endpoint masses. The lower end on a cycle must exceed the assigned scale P, with the original mass between P and $5P/4$.

Let R count our deletions through 32 and L be the mass drop for the allowance in DEGREE_PRICE (degree-two ordinary vertices take their surviving lower turn, smaller degrees cost zero, and a high goes from half its original degree to the floor of half its surviving degree). When only windows from 64 remain, the tail rank is at most one sixteenth of the surviving allowance. This follows by applying DEGREE_PACK per band and using at most half the current degree, rounded down, visits per vertex. Thus the inequality (1) of DEGREE_PRICE applies.

Use $\beta=1/2$. By direct substitution and $S\ge3+G_1+G_2$,
$$
 32R\ge -1+3E/2+45K/8+3a/2+75(K-4h)/8+4(G_1+G_2)+2L
    +35f/2+5p_8/2+10(z+e)+20y.                           \tag{4}
$$
Here $p_8$ counts eight ports and $z,e,y$ count the lower-turn ports of sevens, eights and fifteens respectively. In particular the constant with E is at least $1/2$. Use only the indicated incidence, seven, degree excess, gain and mass loss terms to pay 32 per deletion. At every high of degree at least five we have at least $15/8$ of degree excess payment per incidence since $75(d-4)\ge15d$.

## Paying scales 8 and 16

Use exactly the counts in the purchase section of DEGREE_PRICE, but these payments.

* The triangles have gain eight each, enough by itself. A one-high pentagon gets $20+90/8$ and we delete an edge at the high, giving at least one more in twice the mass drop. The high losses here and below are counted as half per deleted incidence, so they add even at common highs. The pentagons can be opened at an incident edge since their edges are separate from the other surviving classes. Unbalanced singletons get $12+180/8>32$ and ordinary-ended thetas at least $4\cdot21>64$.
* Use $t,\epsilon,I,A,\ell,P_{\rm ports},m,g$ as in that purchase section, with $P_{\rm ports}$ the P there counting ports on the first t arms. For $t=1,\epsilon=1$ the incidence and cubic seven terms give $(45/8)(11/2)+(3/2)(5/2)>32$.
* For the rest use $(45/8)I+(3/2)A+2\ell+4g$. For $t=2,\epsilon=0$ we have $I=4,A\ge m-1,g\ge1$. If $m=2,3$, opening an arm with a port gives $\ell\ge3$, hence payment at least 34. At $m=4$ take $\ell\ge1$ as there, giving at least 33. For $t=2,\epsilon=1$ insert $I\ge15/2,A\ge m+3/2,\ell\ge 3+3(4-m),g\ge1+m/4$. The minimum at $m=4$ gives $1031/16>64$.
* For $t\ge3$ use the same lower bounds as in DEGREE_PRICE. In order they are $2t+7\epsilon/2,2t-P_{\rm ports}-1+5\epsilon/2,2t+3P_{\rm ports}-7+6\epsilon,3t-P_{\rm ports}-1$.

  Substituting gives
  $$
   121t/4+P_{\rm ports}/2-39/2+567\epsilon/16 .
  $$
  Subtract $32(t-1+\epsilon)$. The result is at least $25/2-7t/4+55\epsilon/16$, positive through seven arms. At eight or more the two endpoint highs have degree at least t. Use $15/8$ on each of the $2t$ incidences of the first t arms from the degree excess. These incidences are unshared and the extra $15t/4$ suffices.

Thus all early deletions are paid, leaving at least $45/8$ per free high incidence and $3/2$ per cubic seven outside the earlier classes, plus twice any unused mass losses. High degree extras on free incidences are still available. This calculation did not use any eight or fifteen price.

## Only one or two excursions in the packing

Call surviving scale-32 cycles short. Their original masses are integral from 33 to 39. Use the edge-disjoint selection for their span of dimension r in DEGREE_PACK. In its central-tree construction a two-excursion cycle is the binary sum of two short pair cycles with just one common positive path and otherwise disjoint, and has mass from 65 to 79. Indeed the two distinct excursions are disjoint outside the tree and their tree closures intersect along a path. This applies within a class as well as across classes by the four-label bound.

The three-angle case of that proof cannot occur here. For the three pair cycles in that case write s for the mass length of one of the three pairwise overlaps. The sum of the other two pair differences, less the opposite short length and $2s$, is the three-angle cycle length, as in DEGREE_PACK. Each difference has length at least 65. The three-angle length is below 80 and integral. Thus $2s\ge130-39-79=12$. On the other hand $2s\le78-65=13$. Every edge costs at least $5/2$ by high independence, and none costs more than six. Equality at six for a single edge requires two fifteens.

Here are the relevant counts. On a short cycle let u be the number of ordinary vertices, j its highs and w its fifteens. We have
$$
 j\le u,\qquad M=4u+j+2w,\qquad 7u+j+8w\le b(C)\le63 .
$$
The last bound follows from the original cycle gap. In detail $a(C)\le M<40$, and $b(C)\ge 7M/4-3j/4\ge 8M/5>32$ since $M\ge5j$, so H1 excludes 64. Thus $u\le9$ and $M\le(63+3j/4)/(7/4)$.

A mass of at least 38 requires $j\ge5$, and in fact $u=8$ with $w=0$. To see this, $u=9$ forces $j=w=0$ and $u\le7$ with $w=0$ gives at most 35. For $w\ge1$, $M\le63-3u-6w$ while $M\le5u+2w$, so $u=7$ gives at most 36 and for $u\le6$ adding the first inequality to three times the second gives $4M\le63+12u$. This gives at most 33 at $u=6$.

Each pair in the three-angle case has mass sum at least $65+12=77$, so all three cycles have mass at least 38. There is therefore no fifteen. An overlap must have exactly two edges, and its length must be $6.5$ since the available edge lengths are $2.5,4$. Each pair then totals at least 78, so all cycles have mass 39 and $u=8,j=7$. Each overlap contains an ordinary-ordinary edge. Each short cycle uses two such overlaps in different directions, impossible with just one ordinary-ordinary edge. This proves the exclusion.

## Guaranteed losses on opening

Suppose every short cycle uses at least twelve free incidences, so $j\ge6$. Then $u=7$ or 8. Indeed the bounds above rule out nine, and at six one would need $w\ge2$, giving $b(C)\ge64$. At eight there are no fifteens and $j=6,7$. At seven there is at most one fifteen. Every ordinary vertex flanked by two highs is a nonport. Otherwise deleting it saves a deficiency, losing at most 15 weight, contrary to H3.

At least $2j-u$ ordinary vertices are flanked by highs, by counting the gaps between highs. At least $2j-u-(2j-12)=12-u$ have both of those incidences free. None of these vertices belongs to an early class, since an earlier cycle there would use one of the two incidences by degree three. At $u=8$ at most one is an eight by $b(C)\le63$, leaving at least three untouched cubic sevens. At $u=7,w=1,j\ge6$ we have $b(C)\ge63$, leaving only sevens besides the fifteen and thus at least four such untouched sevens.

On any of these untouched sevens one of the two high edges can be chosen so its removal leaves a turn with lower end three, since only one turn has lower end four. At $u=7,w=0$ there are at least five untouched ordinary vertices between two highs. Even if they are eights this choice is possible at one of them. Indeed when the used turn at an eight has lower end four, deleting a suitable one of its two edges leaves the turn of lower end three. A turn of lower end three loses one against M, so there are at most $M-33\le2$ such defects on this cycle. The eligible vertex cannot have lost a third edge in an earlier opening since such a deletion is on an earlier cycle.

Consequently the eligible high-ordinary edges meet every short cycle. We do not assume that these edges detect every nonzero binary sum. While some short cycle survives, choose an eligible edge on it and delete it. Each deletion reduces the dimension of the span of the surviving short cycles by at least one. Thus at most r deletions suffice. Eligibility is tested in the original graph after early openings. At an eligible ordinary vertex where two edges are eventually removed the mass loss is four instead of the one required for each removal. At a single removal it is at least one. Each deletion also contributes half at a high, even if other high losses are already budgeted at half per incidence. This supplies three units per deletion from $2L$.

## Paying from the disjoint selection

Each selected short needs 58 units and each selected long needs 116. This gives at least $29r$ in total by DEGREE_PACK, since the sum of selected scales is at least $32r/2$. Together with the three per actual deletion this pays for the remaining openings. The charges can be summed without overlap, since edges are disjoint and the ordinary vertices have degree at most three.

A short already has $12\cdot45/8>58$. A long comes from two shorts. Their common path costs at most $(39+39-65)/2=6.5$, so has at most two edges. If they lose at most one free incidence each by cancellation, the payment is at least $22\cdot45/8>116$. If they each lose two then the common length is at least five. Their two masses sum to at least 75, so each mass is at least 36. Thus neither has $u=7,w=0$, and each has at least three untouched cubic sevens as counted above. At most two of the six occurrences are lost in counting the distinct sevens on the long cycle. Indeed a common path with two high incidences either has just one internal ordinary vertex and high ends, or has two ordinary ends and a high middle. In the first case the two occurrences of that internal vertex disappear. In the second case the two ends remain once each. Hence at least
$$
 20\cdot45/8+4\cdot3/2=118.5>116
$$
is available. This contradicts (4) with its positive constant, proving the claim.

### More general test

Keep the same early openings. Attribute $45/8$ per free incidence with $15/8$ extra when its high has degree at least five, and $3/2$ per untouched cubic seven. If every short has an eligible edge as above, one short must have payment below 58 or the simple sum of some two shorts meeting along one path with mass of the sum in 65 through 79 must have payment below 116. If eligibility is unknown the alternative holds with thresholds 64 and 128, by omitting the three-unit saving. This version does not assume a minimum number of free incidences. Small-scale structural inputs remain necessary.
