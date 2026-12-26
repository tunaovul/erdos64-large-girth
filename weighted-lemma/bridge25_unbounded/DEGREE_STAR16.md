# A deterministic price for uncut bundles

**Proposed application of DEGREE_STAR, pending review.** Assume the early-class structure of DEGREE_PRICE. Replace each remaining bundle of $k\ge2$ arms $x-u_i-v_i-y$ using just those arms, leaving any extra arm with an internal high untouched. For $k=2$ with an opposite pair whose exits form a two-edge cut use CUTPRUNE instead. Keep the first-collection rules from FREESHORT. The following gains in the lower bound on $S$ hold simultaneously.

| case | gain |
|---|---:|
| $k\ge3$ | $2k+2m-2$ |
| $k=2$, no cut pair | $2+4m-6p$ |
| $k=2$, cut pair | $8-m-2F-b$ |

Here $m$ counts ordinary exits of the $k$ arms, $p$ counts pairs of opposite positions with both exits present, and $F,b$ denote the numbers of lower-three arm turns and eights among the $2k$ positions. Both are at most one. The first row is twice the previous expectation from DEGREE_BONUS. With $k=2$ and no cut pair the lower bounds for $m=2,3,4$ are 4, 8 and 6.

## Proof

Make each noncut bundle one star. The two high contacts have spoke costs zero and $s=3-2F-b$ respectively, giving the larger cost to the higher end in one global order. At a turn with a short ordinary exit put $\eta=2$ on a hard seven, zero on a defective seven, and one on an eight. For calculations using four and seven on each ordinary position, the actual exterior terminal improves $\Phi$ by at least $\eta$, since the exit turns of a hard seven have lower end three. Give these discounts.

* For $k\ge3$ take $2+\eta$ at all exits.
* For $k=2$ take $4+\eta$ at an exit without an opposite. For each opposite pair of exits take $-2+\eta$ individually and discount six on their binary XOR.

The XOR in the last rule is nonzero precisely in the absence of a cut pair there, since the two exits are distinct nonbridges. Thus it survives the projection and any other cut-pair deletions of DEGREE_STAR. On a passage with only one of the pair the resulting discount is $4+\eta$. Together they receive only their individual discounts.

Between the two highs choose the arms for the lower and upper sums independently, allowing equality. An arm supplies lower end $10-F$ and an arm upper end $16+b$ including the highs. These intervals overlap. The score at most $4-2F-b=1+s$ is exactly the required allowance.

For a short-arm exit all exterior lifts are at scale at least 32. Such a vertex is on a two-high 16-cycle and a 16-cycle using its exterior exit would violate the full bundle property of FREEBUNDLE. A triangle is impossible by FREEALLARM. Upper changes within the bundle are below $6\cdot32/5$, since at most two partial arms and one full arm can be used, giving at most six ordinary positions and two highs. More explicitly the maximum upper sum is $6\cdot7+1+2=45$ and a path containing the ordinary terminal and at least one other vertex has upper sum at least eight. Thus the separate extrema may be used.

For a position $u_i$ the passage to $x$ has shorter surrogate lower sum five and longer upper sum at least 30, via the other position on the same arm and another arm. To $y$ the respective bounds are nine and 23. The weaker $\Phi$ bound is therefore six. Even a positive spoke with the largest possible adjusted penalty has effective cost $1-s\ge-2$. A discount $4+\eta$ is affordable.

For two different ordinary terminals use the following surrogate values before the actual terminal improvements.

| positions | upper bound on smaller lower sum | lower bound on larger upper sum | resulting lower bound on $\Phi$ |
|---|---:|---:|---:|
| same arm | 8 | 30 | 15 |
| same side | 9 | 29 | 12 |
| opposite, $k\ge3$ | 13 | 30 | 5 |
| opposite, $k=2$ | 13 | 22 | $-3$ |

The same-arm detour uses a second arm, and the same-side detour goes by the far high. In the third row use a third arm for the upper route. In the last row take the two routes around the six-cycle. The last row needs only $-4$ before the $\eta$ improvements, since opposite exits on a two-arm passage receive no XOR discount together. The other rows are also sufficient. This verifies the local tests of DEGREE_STAR.

If $F_p,b_p$ are defects and eights at ports, the old contribution of these positions is $2k-2m-2F_p-b_p$. Write $F_c,b_c$ for the cubic counts. Then $\sum\eta\ge2m-2F_c-b_c$. For $k\ge3$ the gain is at least
$$
 1+2k-2m-2F_p-b_p+2m+(2m-2F_c-b_c)-(3-2F-b)
       =2k+2m-2 .
$$
For $k=2$ the term $2m$ from base discounts becomes $4m-6p$, giving $2+4m-6p$ as claimed.

The earlier first-collection pieces are included as stars with the old ordinary discount and XOR choices and the old high-branch discounts as nonpositive spoke costs. A one-high piece has a single zero-cost spoke, and a passage through two of its exits may omit the high just as before. The passage and gain checks are exactly FREESHORT. The earlier pieces and the present stars have disjoint ordinary sets and share at most one high by FREEBUNDLE and the earlier meeting results. Use the pocket rule of DEGREE_STAR on the remaining cut pairs. Rank loss is $k-1$ per noncut bundle and two per cut bundle. The degree and cubic count of DEGREE_JOINT pays these ranks even when all bundles are used. Thus the bound on $S$ is three plus the sum of all the displayed gains and the original first-collection gains. No old gain on the same bundle is added to it.

The same proof allows replacing some of the proposed operations by other stars passing the tests of DEGREE_STAR, provided all the disjointness, rank, nonzero and passage conditions are checked again.
