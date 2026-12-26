# Opening all arms without looking at the 32-cycles

**Proposed unconditional purchase within the heavy-row setting, pending review.** Use DEGREE_STAR and DEGREE_STAR16, the original hypotheses of DEGREE_PRICE and the ISLANDS tail and multipliers. In the earlier 16-classes on high poles with $k\ge2$ ordinary two-vertex arms, let $\epsilon$ indicate a further arm containing an internal high. Make the following additional openings independently of how many 32-cycles are present or how many highs they contain.

* With $k\ge3$, open **every arm**, including the extra arm if present.
* With $k=2,\epsilon=0$ do this whenever there is no opposite cut pair.

This includes the original purchases for these classes and pays 32 per deletion. One original arm deletion per class can therefore be added with **no price from any return**. Use the original purchases for the other earlier classes. Gains of other star operations may be used together with these prices under the simultaneous conditions of DEGREE_STAR. The alternative colour-and-merge gains are not used.

## Opposite pairs on two arms

Here $k=2,\epsilon=0$. Place the four ordinary positions numbered $0,1,2,3$ in order along the two arms directed from $x$ to $y$. For indices, $\oplus$ denotes bitwise XOR. Write $b_i$ for the eight indicator, $f_i$ for the arm lower-three indicator, and $b,F$ for their respective totals. At a cubic position let $g_i,h_i$ be the lower-three indicators for going from the exterior incidence toward the nearest high and the other ordinary vertex, respectively. Then $g_i+h_i=2-b_i-f_i$.

Use one star with the same spoke costs as in DEGREE_STAR16, zero and $s=3-2F-b$. For an exit $i$ put $r=i\oplus1$ and let $t_i$ be one if the **far** high is the designated larger end. Define the desired single-exit discount
$$
 D_i=\min\{6+\eta_i,\
     6+2(h_i+f_r)+b-b_r-t_i\max(0,s-1)\},
$$
using $\eta_i$ from DEGREE_STAR16. The second expression is the far-high $\Phi$ bound less the possible penalty there. Indeed go via $r$ for the lower end and the other way for the upper. At the near high the bound before any penalty is at least $21+2g_i+b$. Between exits on the same arm or on the same side the two $D$ values suffice by the surrogate comparisons in DEGREE_STAR16.

At an opposite pair $j=i\oplus3$ of exits, the actual bound is
$$
  V_{ij}=-3+2\max(g_i+f_{i\oplus2}+h_j,\ h_i+f_{i\oplus1}+g_j)+b.
$$
The two paths each contain three ordinary and one high vertex. The smaller lower sum is thirteen less the larger of the indicated defect totals. For the top use the path containing the eight, if any. Thus $V_{ij}$ is available. For each such pair take
$$
 Z_{ij}=\max(0,\lceil(D_i+D_j-V_{ij})/2\rceil).
$$
Reduce each linear discount by $Z_{ij}$ and discount $Z_{ij}$ on the binary XOR of their exit coordinates. When only one occurs we obtain exactly $D_i$ or $D_j$, while both occur together with sum at most $V_{ij}$. These XORs are nonzero by the hypothesis on opposite pairs. The passage and common-gap arguments apply unchanged. In particular, in every simple cycle using this centre, the exits of one opposite pair cannot appear together except in its own two-exit passage.

Let $O$ be the old contribution of the four ordinary positions. We gain at least
$$
       H=1+O-s+\sum_{\rm exits}D_i-\sum_{\rm pairs} Z_{ij}.
$$
Open both ordinary middle edges. At a cubic the loss is $g_i$ and at a port it is $4-f_i$. Denote the total by $L$ and put $M=16-\sum_{\rm ports}f_i$. With $m$ exits let $A$ be the number of cubic sevens, $B$ of eight ports and $Z$ of lower-three ports. The total price used is
$$
 4I+1.4923 A+2.4461 B+9Z +3.9384H
   +2L+0.0309(M-L)+0.01545(28+b-15(4-m)),
 \qquad I=5.642325 .
$$
All ordinary turns and both designations of the larger high have the following lower bounds. The entries for gains and prices are separately minimized.

| $m$ | opposite pairs | gain | price for two deletions |
|---:|---:|---:|---:|
|2|0|10|85.0924|
|2|1|5|65.4004|
|3|1|9|76.97075|
|4|2|8|68.8491|

The small [exact check](degree_uncut_check.py) chooses no or one eight, no or one defect, a nonempty exit pattern per arm by H3, and all allowed turn choices at the exits. The listed exit comparisons and price threshold are checked on all 922 inputs, without imposing further compatibility. The high-to-high comparison uses the separate passage proof. Run

    python3 -I degree_uncut_check.py 1
    python3 -I degree_uncut_check.py -1

The [forward](degree_uncut_1.log) and [reverse](degree_uncut_-1.log) orders agree. Removing two price units produces four failures.

## Three or more arms

Use DEGREE_STAR16 on the first $k$ arms for a gain at least $2k+2m-2$. Opening all their middle edges loses at least $8k-3m-2$. Thus even without any price on an extra arm, the available amount over $32k$ is at least
$$
  2kI+1.4923(m-1)+3.9384(2k+2m-2)
       +2(8k-3m-2)+0.10815m-0.1236(2k-m)-32k .
$$
This is increasing in $k$ and $m-k$ and at $k=m=3$ is 6.1762. If the extra arm exists, all the ordinary positions are sevens. Improve this amount by $1.4923+2$ from the first $k$ arms. The extra arm has at least 3.5 high incidences and 1.5 cubic sevens with the half-counts of DEGREE_PRICE, hence gives at least $3.5I+1.5\cdot1.4923$. One extra deletion at an internal high of that arm gives at least one more unit by the high-incidence mass loss. Even if the arm has a shared edge, choose the other edge at its internal high. The total additional price including the earlier margin now exceeds 32. Do not charge this high loss to a second deletion or operation.

For the other classes the first-collection rules and CUTPRUNE are those used in ISLANDS. A remaining $k=2,\epsilon=1$ with no cut pair can use the unrefined DEGREE_STAR16 bound, which already dominates the old uncut gain. Rank and projection follow from DEGREE_STAR16.

## What the openings hit

For $k=2,\epsilon=0$ the residual edges of this class are just two-edge paths through one high each. Their nontrivial subpaths have length at most one in $U$. No 32-cycle can use any of them because the exterior table of DEGREE_CONTACT admits only distances $3/2$ or two, after removing the earlier alternatives there.

For $k\ge3$ first perform all ordinary middle-edge deletions. On the extra arm, if present, delete an edge incident to its internal high, chosen as above. Every remaining component of this class has $U$ diameter at most $3/2$ if the edge at the internal high is the only one removed on the arm and the other arm ends are retained. In checking the case of diameter $3/2$ one must also look at the complete original class. In fact any exterior contact of distance $3/2$ in that class joins a pole to an ordinary position at distance $1/2$ from the opposite pole. To see this, a nonpolar pair inside different arms at distance $3/2$ must have distances $1/2,1$ from a common pole. Going by a third arm in each direction gives lengths $7/2$ and $9/2$, impossible on adding the exterior $11/2$. Two interiors in the same arm are separated by at most one. An antipodal pair of nonpoles is likewise impossible. Such positions are on distinct arms at distances $s,2-s$ from one pole. Going by a third arm gives lengths $2+2s,6-2s$. When $s=1/2,3/2$ one closure has length ten or eleven, and at $s=1$ a closure has length nine or ten with highs. Thus an antipodal pair has to be the two poles.

The pole-to-opposite-position path of length $3/2$ needs the middle edge of an ordinary two-vertex arm, or both edges at the internal high on the extra arm. The other way around uses a whole different arm. The openings break all such routes, and they break all routes between the poles. This proves that no remaining cycle of scale 32 uses this class. The contact argument only uses the original DEGREE_CONTACT exterior exclusions before these additional openings.
