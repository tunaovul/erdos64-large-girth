# Clean singleton classes with the ordered-star prices

Proposed, 26 December 2026. Assume at least two highs, every ordinary vertex heavy. Use the multipliers and tail in [ISLANDS](../astra64_close_V/round4/ISLANDS.md), the early operations in [DEGREE_STAR16](../bridge25_unbounded/DEGREE_STAR16.md) and the signed lemma in [DEGREE_STAR](../bridge25_unbounded/DEGREE_STAR.md). Use the [CLASS](CLASS.md) classification after the early openings.

**Claim.** Every clean singleton 32-class can be opened at full cost. This is simultaneous with the earlier purchases and the clean families of [MANYPRICE](MANYPRICE.md), conditional on those reductions. Here a singleton is one whole class of arbitrary rank with no edge on any original cycle of scale at most 32 outside that class. No credits from the old colour averaging are used.

## Prices and simultaneous use

Pay $p=5.64$ per high incidence, $v=9.35$ per unit of degree above four, proportionally on the incidences as in MANYPRICE, and $g=3.9384$ per unit of signed gain. At a high using three incidences in the class, obtain a further 5.6. Indeed at degree four the fourth incidence belongs to no other small piece since a cycle needs two. At degree at least five the proportional excess supplies at least $3v/5$. If a high uses $k\ge4$ incidences the excess supplies at least $v(k-4)$. At $k=4$ and degree above four it supplies at least 7.48.

In the direct ordinary estimates below count 1.70 per cubic seven, using $1+\beta+4\delta+7\lambda=1.72405$ with $\beta=0.4923$, $\delta=0.0309$, $\lambda=0.01545$. Credit 1.96 per lost ordinary mass unit. A soft seven or eight port pays at least nine besides this loss. Hard seven ports break even. A hard eight port pays at least 2.44. A cubic fifteen pays at least 17 and a hard fifteen port breaks even before losses. Other contributions are nonnegative. Use the original multipliers without these roundings when invoking ISLANDS directly.

Take whole classes as stars when indicated, except that a pure-arm star below uses just those arms. In an isolated class any two points lie together on a pair cycle. Therefore a short arc between two shared highs costs at most 19.5 in original mass. Along such an arc in an earlier piece or another singleton take consecutive visits to this class and close inside it. This would give a cycle leaving the class and shorter than 64, impossible. This proves at most one shared high, using the same short-arc test of [THETA](THETA.md) for the earlier pieces. The corresponding property against a larger family is in [MANY](MANY.md). Ordinary vertices and high incidences are disjoint. The cut bypasses and preservation of nonzero projections are those of DEGREE_STAR. All lifts using edges of the class and leaving it have scale at least 64, so the separate extrema on a circle or bundle are justified by [ISOLATED](ISOLATED.md) and THETA §1. For pure subgroups see below.

For each rank drop $r$ require at least $r$ from half the number of cubic ordinary vertices plus a quarter of the high incidences, all inside the operation. These resources are disjoint and leave the original additive one in the rank bound. Negative high spokes are used only at highs with an exterior incidence.

## Circles

Use the deletions and payments of ISLANDS verbatim with the following implementation. Only the zero-high, one-high and special two-high circles there require replacements. For zero highs the centre has just exits. For one high there is one spoke of cost zero, and for the special two-high case use two zero-cost spokes. The passage tests of ISOLATED and ISLANDS give exactly the star inequalities. The gains agree by DEGREE_STAR §3, including the term for number of highs minus one. The degree count covers the rank as in the simultaneous-use section of ISOLATED, with at least two, one and zero cubic ordinary positions respectively in these three cases.

The block credit for zero exit XORs on a one-high circle is especially direct. Its zero-cost spoke has nonzero projection by the exterior incidence at that high. The centre therefore has one more nonbridge incidence outside all the zero pairs. A zero pair occupies a block with just its two incidences there. Thus the block forest supplies two per zero pair by the final section of ISOLATED. For the no-port six-eight refinement of ISLANDS, if a pair is zero in this final graph, its two incidences occur together on every cycle. The extra linear discount is tested only on this joint use. The same condition holds on both children of every cut in the star lemma.

## Pure arms

A pure arm joins high poles x and y through four ordinary sevens or eights with no internal high. Group any $a\ge3$ such parallel arms with private interiors, opening $a-1$ of them. Order the poles by the global order of DEGREE_STAR, say $x<y$. Give them spokes of cost zero and five, with x partner of y. Take the four discounts
$$
                    (0,12,12,4)
$$
in order from x. The passage with both poles costs at most six. For an exit i with discount c the tests against x and y are $1-c$ and $-3-c$ respectively by the effective positive cost $5-9$. Exit pairs use $1-c_i-c_j$. These are precisely [THETA](THETA.md) §4, valid by restricting to three arms. One can also reverse the entire global order, repricing the early operations with their same guaranteed lower bounds. All these arm payments may thus be averaged over two orders.

A lift using a genuine exit on a private arm leaves this class. For a two-pole passage just take a fixed pure arm. This works even if its exterior stays inside the class. The same argument works inside a clean family of several classes provided no other class uses any edge of the grouped arms or any of their internal vertices. Indeed a short lift would be a pair cycle of this class, which cannot use such an exit. No other class of the family is replaced in this use unless its selected region has at most one common high. Each arm has a cubic ordinary vertex by the H3 chain test of [BUNDLE](BUNDLE.md). Hence the rank drop $a-1$ is covered.

The constant in signed gain is $1-5=-4$. After averaging, an end cubic vertex pays at least $g(2-1)$, a middle cubic at least $11g$. A port pays at least 2.44 including its old signed contribution. For a soft port the actual direct amount is at least $2+16\beta-8\lambda$ on a seven and at least $2+16\beta+7\beta-1-7\lambda+3\delta$ on an eight, so even after the old signed term it pays at least $2.44+1.96$. If the two middle positions are ports open at their common edge. Loss and soft bonuses give at least $8\cdot1.96$ extra. Otherwise a middle cubic supplies at least that much extra on each opened arm. Thus after subtracting $32(a-1)$ the group supplies at least
$$
               4.72(a-1)+5.28.                                     \tag{1}
$$
Indeed the base per arm is $2p+4(2.44)=21.04$, and $21.04-4g>5.28$. No pole excess has been counted.

## Three arms

For poles oo, fh, and oh with at most five highs in the oh case use a star with spoke costs $-3$ and ordinary exit discounts eight except two for oh. Here o means a seven or eight, f a fifteen, h a high. The tests are unchanged from THETA §1. In particular no other ordinary pole types occur. The rank check there applies, since oo has at least four high incidences and two cubic poles, while fh and oh have at least nine high incidences.

For $d$ highs and $b$ high poles pay $p(2d+b)+g(4d-1)$. Each ordinary pole costs at most g for o or 18.5 for f. Each ordinary interior o supplies at least 2.44. Each interior f supplies at least $\min(-12,17+g(c-9))$ where c is its exit discount. These follow from the port prices including the old signed terms. A soft fifteen port has the bonus $4+32\beta$ and a change of $-2\delta$ in its allowance. Its direct amount is $24\beta-12+4+32\beta+4\delta=19.6924$, hence $-7.8764$ including the old signed term. The hard case gives $0.0006-3g=-11.8146$. Both exceed $-12$. [single.py](single.py) imports the THETA tests and checks these prices with integer arithmetic. At oh with at least six highs, pay directly by incidences. The [forward](single.1.log) and [reverse](single.-1.log) orders give minima $64.212$, $113.296$ and $73.32$ on 2429, 98 and 514 profiles for oo, fh and all oh. A price demand of 65 fails on ten oo profiles per order.

For hh, six or more highs suffice directly. With exactly two highs use (1) on three pure arms. With three to five use at least $8p+2(5.6)=56.32$. A cubic fifteen or soft port suffices. Any other port can be opened at an incident edge, obtaining at least $4(1.96)$, even on a hard eight. Otherwise there are at least six cubic sevens by THETA §3 and their direct payments suffice. In every theta open two different arms.

## Direct estimate on four or more labels

Use [CENTRES](CENTRES.md) and CLASS. The cases with at least twenty incidences on four labels cost at most 96 and are paid directly. This includes all cases without two high centres and lengths 5,4,4,3. For the rest let $k=a+2b+3c$ count labels, where $a,b,c$ count components of one, two and three labels in the matching graph W. Let $w=b+2c$. There are $2k-w$ incident edges at the two high centres. As in CENTRES let $R=\sum r_i$ be the number of internal highs. A four-unit path has $d_i$ branch positions, equal to its degree in W, and $j_i$ private eights and fifteens in total. There may be one three-unit path, a singleton in W.

Open a private edge in each of $k-1$ links, leaving one uniformly at random, maximizing loss on private ordinary positions. Equivalently take a best choice among these. A four-unit link contributes
$$
                      1.70(4-d_i-j_i).                              \tag{2}
$$
To check it, a cubic fifteen covers the demand, and so does a hard fifteen port with average loss payment at least $6\cdot1.96\cdot3/4$. A soft fifteen port pays by the bonus. Otherwise there is just a demand per private seven. The direct price covers cubic sevens. A soft port or up to two hard seven ports are covered by the bonus or the loss at one. Three hard seven ports imply two adjacent by the chain condition between consecutive highs. If the path has an internal high, three ports would leave too few cubic positions. If there is none, the positions are consecutive apart from at most one gap. When $d_i=0$, $r_i\le1$ and there is a second such four-unit path, add 1.4 to (2). The preceding port or fifteen estimates cover this too. Otherwise one unit of loss is possible since four defective eights would give lower sum at most 32 on that pair.

The high incidence and excess contributions are at least
$$
                 11.28R+14.99(2k-w)-74.8 .
$$
Here we allow a fictitious negative excess at a degree-three centre. The true amount then improves by at least $9.35+5.6=14.95$. For $w=0$ and four-unit paths only, $\sum(r_i+j_i)\le 2k+1$ by BUNDLE. Thus the margin after $32(k-1)$ is at least
$$
                         1.38k+12.98R-44.5.                         \tag{3}
$$
With $w>0$, use $\sum(r_i+j_i)\le2k+2$ from CENTRES, $\sum d_i=2w$, and obtain
$$
                  1.38k+12.98R-18.39w-46.2.                         \tag{4}
$$
In (4) a single path of length three costs at most 6.8 more by applying the sum bound just on the other $k-1$ paths and using $r_0\le2$ on the short one. For $k=4$ with a short path and $w>0$ we have $R\ge7$ by CENTRES, hence at least twenty high incidences and no sum bound is needed.

## Finishing the estimates

First take $w=0$. With a three-unit arm $R\ge k+1$ by BUNDLE, so the high terms alone pay. Otherwise a group of $a'\ge3$ pure arms uses (1), leaving $l=k-a'$ other arms with at least one internal high each. Delete on all those l arms. The total margin is at least
$$
             4.72(a'-1)+5.28-9.44l+18.7(k-4).
$$
This is positive for $k\ge4$. With fewer than three pure arms $R\ge k-2$ as any two zero-high arms must both be pure. At $k\ge5$ formula (3) suffices. So does $k=4,R\ge4$.

For $k=4,R=2,3$ and some pole above degree four add 7.48. At $R=2$ add also $4(1.4)$ by (2) since all four arms have at most one internal high. This suffices even at $R=2$, since $5.52+25.96-44.5+7.48+5.6=0.06$. With both poles occupied use BUNDLE §4, spoke cost $-10$ on each internal high and exit discount three. The poles have zero-cost spokes and are leaves, so no simple cycle needs a passage to them. The rank drop three is covered by twelve high incidences. The constant and high gain alone pays $g(1+11R)$, losing at most 12 each on at most two fifteens and nothing on o. Even adding just the high incidence terms this suffices.

Next let $w>0$. Then $R\ge4b+5c$. With at least two nonsingleton components, (4) gives at least
$$
                 1.38k+33.53b+28.12c-46.2-6.8>0.
$$
With exactly one three-label component, CENTRES gives $R\ge7$ by taking a fourth label. This suffices in (4) even with the 6.8 loss. With one edge in W and a three-unit path, $R\ge4+(a-1)+2$ by the pairing bound with that path. This gives at least seven. With one edge and all paths length four, $R\ge5$ suffices. At $R=4,k=4$ add 14.95 at the three-incidence centre. For $R=4,k\ge5$, all $a\ge3$ singletons are pure. Use (1) on these, deleting on both other links as well. Their own eleven high incidences pay $62.04$, which with the margin of (1) exceeds the 64 needed. The private exits on the pure arms leave the class, as required.

This proves the singleton payment for all class shapes. The calculation leaves two-class families and contacts with original short cycles outside the surviving family.
