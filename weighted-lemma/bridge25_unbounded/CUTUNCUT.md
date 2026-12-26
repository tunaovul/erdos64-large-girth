# Positive contributions for the bundles without cut pairs

**Proposed strengthening, pending review.** Use FREEARM.md, FREEALLARM.md and FREEOPPOSITE.md. Keep bundles on distinct high pairs with $t\ge2$ arms and with mutually disjoint interiors, but when $t=2$ require $z=0$. This means no two opposite exits have identical coordinates in the original cycle space. Write $F$ for the number of lower-three turns and $b$ the number of eights on these arms. For $t\ge3$ let $m$ count exit incidences, and for $t=2$ let $s$ count exit incidences without an opposite. Then
$$
 S\ \ge\ 4+
 \sum_{t\ge3}(t-1+3m/4)+
 \sum_{t=2}\left(1+3s/4-\tfrac12\mathbf1_{F=b=1}\right).
$$
Thus each selected two-arm bundle pays at least one half. CUTPRUNE.md separately treats cut pairs.

## Lower virtual-edge cost

Make just two changes to the proof of FREEOPPOSITE.md. For each selected bundle set
$$
     \delta=2F+b\quad(t\ge3),\qquad
     \delta=\min(2,2F+b)\quad(t=2).
$$
Give its virtual edge cost $3-\delta$ instead of three. In the cycle induction give an attached active A exit the additional bonus $5-\delta$ instead of five. All other charges, including the opposite-pair XOR terms, stay unchanged. In particular a nonzero opposite-pair XOR stays nonzero by the projection from the original cycle space.

No attached active exit loses its bonus in a cut. Introducing a virtual edge twice costs $2\delta$ less than before and reduces the bonuses gained on that bundle by at most $2\delta$, since at most two pending exits are split off at its A vertex. Thus both inductive steps remain valid.

## Final lifts

When an active A exit is attached, its adjusted charge together with the virtual edge is unchanged. Check the other cases involving a used virtual edge.

* Without an exit of this bundle at either end, choose the arm giving the smaller lower end and the arm giving the larger upper end. With both high endpoints included the former is $10-F$ and the latter $16+b$. The intervals overlap since even the largest lower end is at most ten. The score $4-2F-b$ is at most the adjusted allowance $4-\delta$.
* For only a B exit the allowance is at least $4-3-1=0$, sufficient by the one-exit comparison of FREEALLARM.md.
* For an inactive A exit the opposite B exit is used, and $t=2$. The direct passage of FREEOPPOSITE.md costs at most the sum of the two weak exit charges plus two. Here $4-\delta\ge2$ suffices.

The other comparisons are unchanged. In the rank argument a virtual bridge may have zero cost but never negative cost. The expected gain over the previous estimate is $\delta/2$ per bundle, proving the result.

The reductions giving this bound and CUTPRUNE.md are separate. Their two lower bounds on $S$ are not asserted to add.
