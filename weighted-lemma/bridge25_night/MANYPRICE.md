# A joint payment for all clean families with at least three classes

Proposed, 25 December 2026. Assume at least two highs and all ordinary rows heavy. Use [MANY](MANY.md), [DEGREE_STAR](../bridge25_unbounded/DEGREE_STAR.md), [DEGREE_STAR16](../bridge25_unbounded/DEGREE_STAR16.md) and the [ISLANDS](../astra64_close_V/round4/ISLANDS.md) multipliers. Keep the original earlier openings.

**Claim.** Clean families of at least three surviving 32-classes can all be paid simultaneously with the earlier classes, at arbitrary rank and for every D. Cleanliness is relative to the original graph as in COMMON. Do not add the older coloured gains.

## 1. Shared vertices

Fix such a family F of s classes. Choose a common edge e. At any ordinary endpoint o, in any three pair cycles through e from different classes, two must use the same next edge there. By MANY an additional common edge at the other end among any two of these three cycles is impossible. Thus e joins a high to an ordinary seven or eight. A fifteen would force two edges of total length at least seven on a contact. All contacts are in the star at o. Indeed for any other shared edge choose a pair cycle through it and e in each of two classes and one through e in a third. Apply the preceding argument since pairwise contacts have at most two edges.

Distinguish two cycles sharing a second edge. If possible choose that edge toward another ordinary vertex. Write $t_i$ for their high counts, each at most seven. With a high at the far end their sum has U length at most fourteen and at least nine highs. Both high endpoints of the contact cost one in summation, so $t_1+t_2\ge11$. In the ordinary case the sum has U length at most thirteen, thus thirteen highs and $t_1+t_2\ge14$. In this case we have at most three shared ordinary vertices and at least one shared high. Otherwise there is only one shared ordinary vertex and at least two shared highs.

In every class sharing an edge besides e, some pair cycle therefore has at least four highs, at least two private to that class. Every shared high on this cycle must use its edge toward o by girth, so at most two are shared. At most one class shares just e by the two directions available at o and $s\ge3$.

## 2. Degree prices

Locally write H for the number of highs of F, I for its high incidences, C for its ordinary vertices of degree three in F, X for its degree-two ordinary vertices cubic in the original graph, f for its fifteen count, r for its rank and $a_d$ for its number of highs of degree d in F. Then
$$
 2r=2+I-2H+C,\qquad I\le2X+3C.                                     \tag{1}
$$
For the inequality follow each high incidence through any ports. It must reach a cubic ordinary vertex. Deleting a whole port chain between distinct highs would save one deficiency per port at weight loss at most 15 each, violating H3. A chain returning to its starting high violates 2-connectivity and direct high adjacencies are forbidden.

Apply DEGREE_STAR to F with discount nine at each ordinary exit, spoke cost $-9$ at each high of degree two or three in F and zero on all others. Every negatively priced spoke is nonzero by the exterior incidence test. The MANY scores are at most $-17=1-9-9$. The final paragraph of MANY verifies the intersection restriction against other selected families and the earlier pieces. Use the early operations and cut exceptions of DEGREE_STAR16. We check remaining rank below.

The payment includes 5.64 per high incidence and 9.35 times $(d-4)_+$ at a high of local degree d by proportional excess. Indeed after the weight correction the excess coefficient is $(33+9\beta-\lambda)/4>9.35$. The multiplier on star gain is $g=3.9384$. The term $H-1$ in the gain contributes g per high and costs g once. Subtract $32(r-s+1)$, the deletion requirement from COMMON. Thus each high gives
$$
    5.64d+9.35(d-4)_++g(1+9{\bf1}_{d\le3})-16d+32
    \ \ge\ -1.4d+53{\bf1}_{d=2}+44{\bf1}_{d=3}.
$$

Ordinary terms including $-16C$ pay at least $31X-20C-15f$. The old contribution of a cubic seven or eight is $-1$, that of a cubic fifteen $-9$ with direct price $57\beta-11>17$. Add nine at X before multiplying by g. The seven and eight ports have nonnegative combined amounts since soft prices cover the smaller turns. The hard fifteen port loss $3g$ is covered by 15. The soft loss $7g$ is offset by $4+32\beta$ besides the small allowance corrections. Use the port and mass conventions of ISLANDS. No deletion losses were spent.

Combining with (1), the margin is at least
$$
             53a_2+44a_3-25C-15f+32s-68.                          \tag{2}
$$
We dropped the remaining positive X coefficient and rounded the constant down.

## 3. Estimates per class

Let $a,b$ count the private highs of class degrees two and three, c its ordinary degree-three positions and v its fifteens. A private high is on no other class of this family, so its class and family degrees agree. Put
$$
             W=32+53a+44b-25c-15v,\qquad Z=a+b-0.75c.
$$
We show $W\ge0$, and $Z\ge0$ except for a possible loss of one half at the sole class sharing just e. In each distinguished class with chosen high count t we also show
$$
               W\ge35.5(t-2)-81.5,\qquad Z\ge0.7(t-2)-2.           \tag{3}
$$

**Circle or theta.** Write l for the full high count. Every cycle here has at least one high and $2v_C\le t_C-1$ by $4U+t_C-2v_C\ge33$ and $U\le8$. The latter bound follows from CLASS for the theta. A circle contains e. In the theta sum over the three pair cycles, counting poles three times and internal vertices twice, to get $4v\le2l+2-3$. The circle bound is stronger. Thus $v\le(a+b+2)/2$ since at most three highs are shared.

A circle has $c=0$. In a theta $c\le2$ and $a+b\ge1$. For the latter, either a second edge is shared and §1 gives at least two private highs, or just e is shared. A theta has at least two highs since with at most one, that high would have to be a pole, contrary to PAIRS §3 with no internal highs. Hence $Z\ge0$ with the stated exception and $W\ge17+36.5(a+b)-25c\ge0$. On a distinguished cycle $a+b\ge t-2$, proving (3).

**Four or more labels with two high centres.** Use CENTRES, counting R internal highs on the links and the graph of branch matchings of that proof. Ordinary branches are not fifteens. For each pair of labels the pair cycle has at most two additional highs beyond their internal counts $r_i,r_j$. Thus with $v_i$ the internal fifteens, $(2v_i-r_i)+(2v_j-r_j)\le1$. For integers this implies $2v\le R+1$. If a maximum summand is positive the others are at most one minus that maximum.

Each ordinary branch contributes one edge of the matching graph. By CENTRES its nontrivial components have one or two edges. They use at least four or five internal highs respectively when all lengths are at most four, so $c\le0.4R$, with $c=0$ for $R<4$. For the exceptional lengths 5,4,4,3 there are just two branch edges and $R\ge7$, also sufficient. At most two shared highs can be internal on the links. If o has just two class incidences this follows from the contact star. If it has three it is an ordinary branch adjacent to one of the two high centres by CENTRES. Therefore $a\ge R-2$. We get
$$
 W\ge35.5R-81.5,\qquad Z\ge0.7R-2.
$$
At $R\ge4$ both are positive. Below four we have $c=0$, $v\le2$, which also suffices for nonnegativity. For (3) use $R\ge t-2$.

**Remaining shapes.** CLASS §3 gives four labels, at least twenty high incidences and at most one high branch point of degree at most four. At least eight highs are then at degree two, of which at least five are private. Also $c\le4$ by the tree degrees and $v=0$. Indeed the four-link cycle is alternating in the case of two distinct splits. With the opposite side unsplit the two length-seven cycles have no fifteens by $4U+t-2v_C\ge33$ and $t\le U-v_C$. The connecting splits themselves have no fifteens by CLASS. Both (3) and nonnegativity follow at once.

## 4. Summation and rank check

If a shared edge goes from o to another ordinary vertex then (3) on the two distinguished cycles gives
$$
                  \sum W\ge 35.5\cdot10-163=192,\qquad
                  \sum Z\ge 0.7\cdot10-4-0.5=2.5.
$$
In the other case
$$
                  \sum W\ge 35.5\cdot7-163=85.5,\qquad
                  \sum Z\ge 0.7\cdot7-4-0.5=0.4.
$$
The first bound of the second display would pay $68+25$ only with a further 7.5. There is a third class. It contributes at least 8 in the following way. A circle has $v\le(a+b+1)/2$ and gives at least 24.5. In a theta with just one private high and $c=2$ this high has degree two, so $W\ge32+53-50-15=20$ since $v\le1$. With at least two private highs the bound in §3 suffices, as it does for $c\le1$. For two high centres with $R\le2$ we have $c=0,v\le1$. At $R=3$ at least one internal high is private. For $R\ge4$ the bound in §3 suffices. The other shapes give far more. Thus in this second case $\sum W\ge93.5$.

C exceeds the sum of the c counts by at most the number of shared ordinary vertices. All fifteen counts are conservative even if repeated. Consequently (2) is at least $192-68-75$ or $93.5-68-25$, both positive.

For rank, use the original contribution of half per cubic ordinary vertex and one quarter per high incidence as in DEGREE_JOINT. This is a lower bound because $K\ge4h$ globally. The early operations use only their own such contributions. In F by (1) the available amount beyond the rank drop is
$$
        (C+X)/2+I/4-r=X/2+H-1-I/4\ge H-1-0.75C .
$$
In the ordinary case on the second edge this is at least $2.5+1-1-0.75\cdot3>0$ using the shared high in addition to the private ones. Otherwise it is at least $0.4+2-1-0.75>0$. Hence the overall rank remains positive even after the earlier operations and pruning. This validates the use of DEGREE_STAR and completes the payment.

The proof deals with every clean family of size at least three. Two-class families and contacts with earlier or destroyed cycles need further arguments. To combine this calculation with other prices one must first put them on the same multipliers and check the same signed reduction.
