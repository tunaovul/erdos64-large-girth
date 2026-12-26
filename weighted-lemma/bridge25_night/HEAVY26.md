# Lemma 7.3 for heavy ordinary rows, every root degree

Proof candidate, 26 December 2026. This is the joint argument under review. All named calculations are local, including at unbounded root degree D. A high is a vertex of H of degree at least four. All other vertices of H, including ports, are ordinary.

**Theorem.** Under the hypotheses of Lemma 7.3, H has an ordinary vertex of weight one or three.

We prove this by contradiction. Assume every ordinary row has weight 7, 8 or 15. No restriction on the number, placement or degrees of the highs is added. This argument does not assert a contradiction with light rows present. In particular unit instances with a single quartic high require a separate argument.

## Two inequalities

Write $h$ for the number of highs, K for their total degree in H and $E=b-15(D-2)$, so $1\le E\le23$. Write $a,j,f$ for the cubic counts of sevens, eights and fifteens, $p_r$ for port counts, and $z,e,y$ for the numbers of the ports of these three types with the smaller lower end.

Give each edge the integer signed cost of [SIGNED](../bridge25_reviews/SIGNED_2026-12-25.md). It dominates the score $2A-B$ on a cycle of lower and upper sums A and B. Every cycle has score at least three by H1. The total signed cost minus the binary rank plus one satisfies
$$
 S=h-a-j-9f+p_7-3p_{15}-2z-2e-4y,\qquad
 8S=9h+30-E-a-7p_8-57f-24p_{15}-16z-16e-32y .
$$
In the first identity use the actual active turn on each port. The second is substitution of b. Debiting each edge at a highest-degree vertex once leaves positive integer weight on every nonempty even set, since it decomposes into edge-disjoint simple cycles. Thus $S\ge1+\Delta(H)$ by the positive integer rank bound. At $h=0$ we have $\Delta(H)=3$ since $n>D$. At $h=1$ it is at least four. Both contradict the second identity. Hence assume $h\ge2$. The finite estimates through five highs are no longer needed for this branch.

Use original vertex masses $1,4,4,6$ respectively on highs, sevens, eights and fifteens, split equally between incident cycle edges. The mass m of a cycle satisfies $A\le m$ and $B\ge8m/5$ since highs are independent. H1 implies
$$
 P<A\le m<5P/4,\qquad B<2P
$$
for a power $P\ge8$ by [FREETRI](../bridge25_unbounded/FREETRI.md). Call P the scale. For any R edge deletions hitting every cycle of scale 8, 16 or 32, let M and L be the initial allowance and its fall in [DEGREE_PRICE](../bridge25_unbounded/DEGREE_PRICE.md). In particular this uses half the original high degree initially, and floor of half the remaining degree finally. The initial rank is $q=1+(a+j+f+K-2h)/2$. By [TAIL](../astra64_close_V/round4/TAIL.md),
$$
                 32q\le32R+(2-\delta)(M-L),\qquad\delta=0.0309 .
$$
The inequality holds also for zero final rank. In the rearrangement add the zero identities from the formula for $8S$ and $b-15D+30-E=0$ with multipliers $\beta=0.4923$ and $\lambda=0.01545$ as in [ISLANDS](../astra64_close_V/round4/ISLANDS.md). This gives
$$
\begin{aligned}
32R\ \ge\ &C(E)+8\beta(S-3)+(1+\beta)a+(57\beta-11)f\\
 &+(7\beta-1)p_8+(24\beta-12)p_{15}+(2+16\beta)(z+e)+(4+32\beta)y\\
 &+(27-9\beta)K/4+(33+9\beta)(K-4h)/4\\
 &+2L+\delta(M-L)+\lambda(b-15D),\\
 C(E)=\ &2-6\beta+(1+\beta)E+\lambda(30-E)>0 .
\end{aligned}
$$
The positive constant is essential. It suffices to allocate 32 per deletion from the other terms. We now specify one such choice of deletions and one simultaneous lower bound for the signed term.

## First two scales

All prices below are the exact multipliers above or conservative roundings as in [SINGLE](SINGLE.md). Use the [ordered stars](../bridge25_unbounded/DEGREE_STAR.md) in the original graph. A signed gain of one pays $g=8\beta=3.9384$. Charge an unused high incidence 5.64 and the proportional excess at the rate 9.35 per excess unit, after the weight correction. An unused cubic seven supplies 1.70, including its original mass and weight terms. The ordinary loss multiplier can then be taken as 1.96 and the high loss per deleted incidence as one using the exact half-degree convention of ISLANDS. The early operations use their own precise prices where needed. No mass allowance on a high incidence is spent twice.

Apply [DEGREE_ALL16](../bridge25_unbounded/DEGREE_ALL16.md) in its stated order, including the paired classes in DEGREE_DUET, the cut rules in DEGREE_CUTSTAR and the additional opening in DEGREE_SINGLETON. On a scale-8 triangle delete the ordinary-ordinary edge and charge the signed gain eight and just one lost unit on each ordinary vertex, worth $8g+2(1.96)>32$. This is the sole substitution in the initial payments. The remaining resources at such a vertex and all high incidence prices there are available as proved in [DEGREE_TRI32](../bridge25_unbounded/DEGREE_TRI32.md).

Call the graph just after the initial openings J and the graph after the additional purchases $J'$. Both have girth at least 33 in the original metric. All remaining 32-cycles in $J'$ avoid the 16-classes in edges and ordinary vertices. They may meet triangles. They may also intersect 32-cycles destroyed by the openings. The original graph H remains the graph of the signed argument throughout.

## Third scale

Apply [DEGREE_CLASS](../bridge25_unbounded/DEGREE_CLASS.md) at scale 32 to $J'$. Group the surviving classes by contact along edges. Classes from different families have disjoint high incidences and disjoint ordinary positions, since two cycles through an ordinary position share an edge. Every cycle in this scale is a pair cycle on the class labels, and families have a common edge by [COMMON](COMMON.md). For k labels a singleton pays for $k-1$ openings. For several classes the basic number is $1+\sum(k-2)$ with a possible further saving.

The following choices cover every family. In applying the price calculations use the structural arguments of [CLASS](CLASS.md), [CENTRES](CENTRES.md) and [PAIRS](PAIRS.md) on the surviving graph. These structural arguments use the cycles and edge incidences of the given classes only. For direct prices the ordinary positions still have their original types, with the triangle correction of DEGREE_TRI32. A price for a spare fourth high incidence in SINGLE is valid even at a high meeting a triangle, as the triangle debits none of that price. An earlier 16-region or another surviving family would require two incidences there.

* For three or more classes reduce to two by [DEGREE_PEEL](../bridge25_unbounded/DEGREE_PEEL.md). Use its direct removal prices, preserving the final pair and reserving the spare payment if needed. Apply [DOUBLE](DOUBLE.md) to the last two, or immediately in a two-class family. Its one-edge and star-contact cases are exhaustive. Replace every use of the pure-arm estimate by [PURE](PURE.md), including its exceptional-exit correction.
* For one class with two labels, use [RESCUE](RESCUE.md), including its direct estimates. The exceptional-edge argument uses [PROJECT](PROJECT.md) on J, before any extra 16-class openings. Projection preserves the exterior of a destroyed 32-cycle. A three-high or larger circle needs just incidence prices.
* For one class with three labels use [DEGREE_THETA32](../bridge25_unbounded/DEGREE_THETA32.md), including its local check. For a theta with a triangle edge use the direct payment of DEGREE_TRI32. At two high poles with no further highs use PURE.
* For one class with four or more labels use SINGLE with the explicit replacements in PURE for every pure group. A four-arm class with both high poles occupied and fewer than three pure arms needs special treatment only at two or three internal highs. Use the direct estimate in DEGREE_TRI32 for a triangle contact. Otherwise use DEGREE_THETA32, including the direct correction at three internal highs and the signed case at two. These are all the exceptions in SINGLE. The other four-label shapes and all larger nonparallel classes are paid by its direct estimates or by the pure subgroups just covered.

In particular the use of DOUBLE and SINGLE here imports no passage comparison conditioned on cleanliness that has not been replaced. There is no use of a signed contraction of a whole family with three or more classes. The relevant part of MANY for PEEL is the geometry of three cycles through a common edge.

## Joint signed bound and conclusion

All signed 32-regions called for above avoid the ordinary vertices and edges of every earlier region, including triangles. A surviving triangle position with its first deletion already made can only be used for direct prices. In a family with at least two classes only pure groups are replaced, on private arm interiors. The last section of DEGREE_THETA32 proves the at-most-one-common-high condition for every simultaneous choice, including the paired earlier pieces. In particular the two high poles with no exterior incidence in the four-arm test cannot occur in any other region.

Use a global order of the highs and its reverse. For each order take all the indicated stars together with the pruned cut pairs in DEGREE_ALL16. Use the projection before cutting the virtual edges and then the two bypasses as in DEGREE_STAR. The exit coordinates and nonzero terms used by the local proofs survive. At an original high of a star an external incidence gives nonzero spoke parity by connectivity after removal of that high. No negative coefficient is taken on an identically zero coordinate. For zero exit pairs charged through block splitting at a centre, each occupies its own incident block and there is a further nonbridge incidence at that centre. The block-incidence forest therefore pays these credits simultaneously.

The initial rank is at least $1+(a+j+f)/2+K/4$. The earlier rank costs use only their own cubic ordinary vertices and high incidences as in DEGREE_ALL16. The rank charges for later signed operations, checked in SINGLE, PURE, RESCUE and DEGREE_THETA32, use only disjoint remaining incidences and cubic positions. Hence the reduced rank is positive. If it is one, the simple cycle bound still gives the baseline three in S.

At a resolved cycle the short-circle and grouped-arm comparisons use H, including the bad-edge rule of PROJECT even if the shorter closure is no longer present in $J'$. The special upper paths of DEGREE_SINGLETON and RESCUE are inserted only after the ordinary lifts. Each is on the separated side of its own region, so neither another active region nor a reserved path at a different active region is used. These preserve the gap as proved in those two notes. Thus the ordered-star lemma gives the claimed sum of signed gains for each order. Average the resulting inequalities. All deletion choices may be taken the same in the two orders since the order-dependent tests concern signed prices only. Where private openings were selected by averaging, take a choice attaining at least the lower bound for that class.

The result is a total payment at least $32R$ for R deletions leaving no cycle of scale at most 32. The tail inequality now gives $32R\ge C(E)+32R$, impossible. This proves the theorem subject to the local results and simultaneous checks cited above.

## Numerical checks

The additional small verification in DEGREE_THETA32 runs in its own directory with assertions enabled.

    python3 -I degree_theta32_check.py 1
    python3 -I degree_theta32_check.py -1

Each order checks 243 layouts and 18,874 pairs. Increasing the discount tests by five gives 38 failures. The early counts and their controls are in DEGREE_ALL16 and its inputs. The mixed-row cases allowing a weight-one or weight-three ordinary vertex remain outside this proof.
