# Paying all clean two-class families

Proposed, 26 December 2026. Use the heavy-ordinary setting and prices of [SINGLE](SINGLE.md). The early openings have been made. Clean means that no edge of the family lies on an original cycle of scale at most 32 outside the family. The two classes may have arbitrary rank. We prove the payment simultaneously for all clean pairs, with SINGLE and [MANYPRICE](MANYPRICE.md) and their stated inputs. This leaves contacts with classes destroyed during earlier openings.

## Setup

Use [CLASS](CLASS.md), [COMMON](COMMON.md) and [CENTRES](CENTRES.md). The two classes intersect in a tree. Any two of its edges lie together on a pair cycle of each class. Those cycles intersect in a path containing both edges. Its length in original mass is at most $13/2$ since their difference has length at least 65. Thus the tree is a star, possibly just one edge, since every edge costs at least $5/2$.

For a class with k labels let B denote its payment less $32(k-2)$. Initially charge high incidences within each class, even if duplicated. At each of two high centres with q class incidences use $v(q-4)$ besides the incidence price, where $v=9.35$, allowing negative amounts. Use $p=5.64$ per incidence. No such centre term is used in circles or thetas. In every direct fallback using twenty or more incidences, including the 5,4,4,3 shape and inequality (5), charge only the base incidences. In particular choose both centre adjustments zero even at centres with three local incidences. Correct duplicates later.

If the intersection is one edge e, open e and $k-2$ private links in each class. For $k\ge4$ with two high centres, e is on a private link. Indeed an ordinary branch uses all three incident edges and would force a longer contact. In the other four-label cases use COMMON. In a theta e belongs to the marked arm and we open also one of the other two. We need the sum of balances at least 32 after corrections.

All ordinary contributions use only private positions. The only new star replacement in this proof is on a group of pure arms avoiding the marked arm. This uses SINGLE §Pure arms. Distinct groups in this family share at most one high by the contact description. Against other chosen pieces the short-arc argument of SINGLE and MANY applies, since the closing cycle would use an edge of this class and also leave its **family**. No exterior edge of a grouped interior is in this family. Thus its genuine exit comparisons have scale at least 64, while a pole-to-pole passage need only use a fixed arm. The global order and its reverse may be used simultaneously.

## One edge, regular estimates

Let T be the minimum high count on a pair cycle through e in the class. We use
$$
                            B\ge 11.28T-17.32.                       \tag{1}
$$
First, a circle gives $11.28T$. Next, a theta has $2T+g$ incidences, $g\ge2$ as in [PAIRS](PAIRS.md) §3. For $g=2,3$ its free cycle supplies at least 3.40, by two cubic sevens or a port opening. For $g\ge4$ the high terms suffice. Further, when e is high to ordinary and the two minima sum to six, PAIRS §5 excludes $g=3$ and at $g=2$ supplies two or more cubic sevens and loss two or the port alternative. With the present prices this gives at least 7.32, so (1) improves to
$$
                            B\ge 11.28T-13.40.                       \tag{2}
$$

For $k\ge4$ with parallel arms of length four in U, write r for the number of internal highs on the marked arm, R for the number on all the $n=k-1$ free arms and m for their minimum per arm. Now $T=2+r+m$. We show
$$
                            B\ge 11.28T-16.06.                       \tag{3}
$$
If at least three free arms are pure, group all a such arms at the price in SINGLE (1). Each of the $l=n-a$ other free arms has an internal high by pairing with a pure arm. Open these l arms. The marked arm provides $11.28(1+r)$, and the further contribution is at least
$$
              4.72(a-1)+5.28-9.44l+18.7(k-4).
$$
Here $m=0$. This proves (3).

Otherwise $R\ge n-2$ by [BUNDLE](BUNDLE.md). Use a uniformly chosen unopened free arm and open the others at maximum ordinary loss. SINGLE (2) applies on each free arm. Here the expected multiplier on loss is at least $1.96(2/3)$, still paying for up to two hard seven ports, or three with an adjacent pair. When $k=4,R=1$ all three free arms allow the additional 1.30 by that proof. Indeed each has at most one internal high with another such partner, a fifteen port supplies at least 7.84 against a demand of at most $3(1.70)+1.30$, and in the case of three hard seven ports use adjacency. With no ports or fifteens at least one unit of loss is available. Since $\sum_{\rm free}(r_i+j_i)\le2n+1$, before this extra payment
$$
\begin{aligned}
 B&\ge 11.28(R+r)-2.02k-10.8+1.70(2n-1+R),\\
 B-11.28T&\ge 1.38k-38.46+12.98R-11.28m .
\end{aligned}
$$
With $m\ge1$ use $R\ge(k-1)m$. For $m=0$ use $R\ge2$ or the extra 3.90 at $k=4,R=1$. This proves (3).

## One edge, other estimates

For every remaining class we establish one of the following bounds, with the indicated implication for the other class.

* A gives $B\ge44$.
* B1 gives $B\ge31$ and forces the other minimum to be at least three.
* B2 gives $B\ge39$ and forces the other minimum to be at least two.
* C gives $B\ge18$ and has a through-e cycle of U length seven with five highs or U length eight with at most two highs. In particular the other minimum is at least four.

The implications use the sum of a specified cycle with any through-e cycle of the other class. By COMMON the sum needs at least five, nine or thirteen highs at U lengths fifteen, fourteen or thirteen. At a high-ordinary half edge one high is lost and the U length decreases by one. At any other edge the U length decreases by at least two. A nine has no high, only sevens, and forces a partner of length eight with at least five highs. In particular any through-e seven forces the other minimum at least three. A seven with five highs forces at least five. An eight with at most two highs forces at least four.

The four-label shapes with at least twenty incidences give $20p-64>44$, including the exceptional lengths 5,4,4,3. A parallel bundle with a three-unit arm gives B1 by $R_{\rm total}\ge k+1$ and $B\ge11.28(2k+1)+18.7(k-4)-32(k-2)\ge37.52$. A seven through e exists by using the short arm.

Use the notation of SINGLE (4) for $w=b+2c>0$, now with R counting **all** internal highs. Leave the marked label and a uniformly chosen further label, opening the others at maximum loss. SINGLE (2) still applies to all free four-unit paths as above. Dropping at most 6.8 on the marked label gives
$$
 B\ge 1.38k+12.98R-18.39w-21,                                       \tag{4}
$$
with a further deduction of at most 6.8 for a three-unit path when $k\ge5$. At $k=4$ with such a path we used twenty incidences already.

For two or more nonsingleton components, use $R\ge4b+5c$. The bound becomes at least $1.38k+33.53b+28.12c-21$ without a short path. For two three-label components the bound on R improves by one, since equality of five on both would force the two middle labels to each have three highs, impossible for nonadjacent labels. With a three-unit path one has at least one extra internal high beyond $4b+5c$. Indeed either it has a high or all others must have three. Thus A holds throughout.

For one three-label component, $R\ge7$ by CENTRES. If $k=4$ there are at least twenty incidences. At $k\ge5$, $R\ge8$ gives A even with the short path. With a short path, its count and that on any other singleton sum to at least three, so this applies. For $R=7$ the bound gives at least 39. A label in the component lies on a seven, while from any singleton one can use a second singleton to get a cycle with at most four highs since the component consumes at least five. Thus B2 holds.

For just one matching edge, $R\ge6$ gives A with all lengths four. A three-unit path at $k\ge5$ gives $R\ge4+(a-1)+2\ge8$, also sufficient. For $R=5$ we get B1. A label on that edge lies on a seven, and any singleton has a second singleton with at most one internal high between them. For $R=4$ the bound gives C, by using the two matched labels together or two singletons.

## One edge, combining the estimates

For each duplicated high incidence subtract p. The two centre excess terms, if used, remain valid. Indeed if the high is a centre of both classes with $q_1,q_2$ incidences, the distinct incidences number $q_1+q_2-1$ and give excess at least $v(q_1+q_2-5)$. For a centre of just one use the same argument with at least one additional incidence.

A suffices even against $11.28-17.32=-6.04$ or a nine with zero balance. B1 and B2 suffice by their implications against (1) and trivially against each other or C. C covers a regular partner since $18+4(11.28)-17.32>32+p$. Two C cases together are impossible by the indicated cycles. In fact two sevens with five highs would give at most ten highs before cancellation at U length at most thirteen. The other cases use the partner implications.

For two regular cases a nine suffices with its partner. At a contact of U length at least one with no nine the minima sum to at least nine. At a half edge the sum is at least six. At seven or more (1) suffices. At six use (2), (3) and one unit of loss on the high of e. Unless both use (3), this gives at least
$$
                     67.68-13.40-16.06-p+1>32 .
$$
With two large parallel bundles there is a further 5.6. If the common high is a pole the centre excess computation gives at least v extra, even when it is a pole of both. Otherwise the high uses three distinct incidences and SINGLE applies to their union. This completes the one-edge case.

## Longer contacts, choice of two labels

Let the contact star have centre z and $d\ge2$ edges. Choose two of these edges and in each class choose a pair cycle through both. Denote its high count by t. Each chosen cycle has U length eight. Indeed a nine cannot have a two-edge contact by COMMON. With a seven present the sum has U length at most thirteen. At length thirteen it would need at least thirteen highs after losing at least two on a U-one contact, impossible since each cycle has at most seven. A longer contact only decreases the allowed U length. Therefore the two t values sum to at least eleven. At contact length one in U use nine highs on the sum and two lost. Beyond one the sum needs thirteen and at least one is lost, since two ordinary-ordinary edges exceed the diameter bound.

Mark the two labels of the chosen cycle in each class. For $d=2$ or ordinary z, remove one chosen common edge and one edge on each unmarked private link. For high z and $d>2$, each shared edge starts a different private link in each class. Indeed z is a branch point there. Its next vertex cannot branch since that ordinary vertex would use every incidence, forcing another common edge off z. A high branch point has only adjacent ordinary branches on its side by CLASS, so the next edge is on a link. This applies also at a theta pole. Open $d-1$ shared edges leaving just one of the two chosen, then one private edge on each link not meeting these d directions in each class. Both rules hit all pair cycles by the two-tree description. In the second rule we save $d-2$ deletions beyond the one-edge bound.

We show for each class, before the indicated discounts for extra shared directions,
$$
                         B\ge 11.28t-37 .                            \tag{5}
$$
A circle or theta has this by high incidences alone. The four-label cases with at least twenty high incidences satisfy it since $t\le7$. Use the two-centre description in all remaining classes.

The marked labels i and j can be taken in distinct components of W, each either a singleton or an endpoint of a path. Both have length four and $t=2+r_i+r_j$. In fact a seven is forbidden on every pair cycle through the two specified edges. The following checks also explain the choice when it is not unique.

* If z is inside a private link, the label of this link may be paired with any other. Hence it has no W neighbour. Choose an end or a singleton for the second label.
* If z is an ordinary branch, the two specified edges cannot be the two private directions, since their pair length is seven. Thus one is the branch stem and one specifies a label i in the matched pair. A third common edge at z is impossible by the same seven test. The label i has no other W neighbour as such a neighbour would give a seven through the specified edges. Choose the second label in a different component, possible since $k\ge4$.
* If z is a high centre, both marked directions start with private ordinary positions as above. Thus neither is incident to the matching at z and each has degree at most one in W. They cannot be matched to one another by the seven test, and cannot be the two ends of a two-edge component, since those ends use opposite matchings.

Consequently all unmarked private interiors are available for direct prices except possibly on the $d-2$ further shared directions when z is high. For ordinary z this follows also for the branch stem case because the only shared ordinary positions lie on the chosen path or are branches, which receive no price. In the high case allow 6.8 per further shared direction in this class to discard its entire basic ordinary payment (2) of SINGLE. There is a further possible deduction of at most 3.90 **in total per class** for an extra payment noted below.

## Longer contacts, payment

Write $R'=R-r_i-r_j$, $\Delta=B-11.28t$, and let u be the number of single-edge components of W containing a mark. First suppose $c>0$ or $b>u$. Use the full estimate (4) of SINGLE, dropping at most 6.8 per marked label for ordinary payments and retaining the improvement of $1.70(d_i+d_j)$ since marked branches have no private demand. This gives
$$
         \Delta\ge 1.38k-50.36+12.98R'-18.39w+1.70(d_i+d_j).
$$
As before allow 6.8 less for a short path when present. The case with four labels and a short path and $w>0$ is already covered. Each of the u components contributes at least $12.98-18.39+1.70=-3.71$, since the other label has at least one internal high. An unmarked single-edge component gives at least 33.53. A three-label component gives at least 16.84 if marked, since the other two labels are neighbours with at least four highs in total. An unmarked one gives at least 28.12. With $b>u$ these bounds suffice even allowing two losses of 3.71. With $c\ge1$ and a marked three-label component there is at most one loss of 3.71. Without the short path this gives at least $-31.71$ already at $k=4$. If that loss and the short path both occur, the marked triple, marked single edge and short singleton force $k\ge3+2+1=6$, giving $8.28-50.36+16.84-3.71-6.8=-35.75$. Without the 3.71 loss, even the short-path bound gives $5.52-50.36+16.84-6.8=-34.80$. With no marked three-label component the 28.12 suffices. This proves (5).

It remains to treat $c=0,b=u$. All unmarked labels are nonadjacent in W. First take all lengths four. Using $\sum(r_l+j_l)\le2(k-2)+1$ just on unmarked labels, by the pair upper bound, gives
$$
  \Delta\ge 1.38k-41.86+12.98R'-18.39u+1.70u
          =1.38k-41.86+12.98(R'-u)-3.71u .                         \tag{6}
$$
Indeed start with $11.28R'-2.02k-33.36-14.99u$ and add $1.70(2(k-2)-1+R'-u)$. We have $R'\ge u$. Strict inequality suffices, and equality with $u=2$ would require each marked label to have three internal highs, violating $t\le7$. With $u=0$ the minimum is $-36.34$. For $u=1,R'=1,k\ge5$, at least two unmarked singletons have no high. Add 1.95 on each of two by the strengthened link price of SINGLE (2), using actual deletions with loss multiplier 1.96 since every unmarked link is opened. This covers the shortfall. This is the extra 3.90 that may be discarded if further shared directions prevent its use. At $k=4,u=1$ a high centre has degree three. Its negative excess allowance can be dropped, adding 9.35. Indeed even if it is a shared high the other class alone can use its own centre excess with no claim from this centre. This proves (5) in that case as well.

With a short path and $k\ge5$ apply (6) less 6.8 for that path, by using the pair bound on the other $k-3$ unmarked labels. The short path is unmarked and has count $r_0\le2$ with $r_l+r_0\ge3$ for every other label. Thus $R'\ge u+2$. For $u\le1$ use one other unmarked label with it. For $u=2$ the two neighbours of the marked labels together have at least three highs, since the marked total is at most five. If $r_0=0$ each neighbour has three. This proves (5). At $k=4$ with a short path only $w=0$ remains, and $R'\ge3$ already gives $\Delta\ge11.28R'-2.02k-33.36>-37$.

## Joint correction

The two balances in (5) total at least $11.28(11)-74=50.08$. For ordinary z subtract at most $3p$ on distinct shared high endpoints. This leaves at least 32. The centre excess allocations remain valid as for one shared edge. For high z subtract $dp$ at z. The two excess allocations together need at most $v(d-4)_+$ more than is available on the union, by the count of distinct incidences. This bound includes the case when a negative allowance has been dropped, since then only the other centre uses excess. At $d=2$ this suffices. At $d\ge3$ use the saved deletions and pay for all the discarded terms. The final margin is at least
$$
  50.08-32-5.64d-9.35(d-4)_+ + (32-13.6)(d-2)-7.80>0 .
$$
This finishes all longer contacts. The entire proof uses one price system and permits arbitrary D and arbitrary numbers of high incidences.
