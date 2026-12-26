# How a 32-cycle can visit the first two bands

**Proposed proof, pending review.** Use the setting of DEGREE_PRICE. The auxiliary length $U$ used here assigns zero to highs, one to sevens and eights and two to fifteens. Each edge gets the average of its endpoints, so lengths stay positive. This auxiliary length is distinct from the leftover payments in DEGREE_PRICE. Write $t$ for the high count, $j$ for the number of eights plus fifteens, and put
$$
 B=7U+t+j,\qquad A=4U+t-\Delta.
$$
Here $B,A$ are the actual upper and lower sums. Each lower-three turn contributes one defect to $\Delta$, a fifteen contributes two or four defects, and all other turns zero. In particular $t\le U$.

The first three bands have respectively $U=2,4,\{7,8,9\}$. In the third band, $U=7$ requires $t\ge5+\Delta$, $U=8$ requires $t\ge1+\Delta$, and $U=9$ requires $t=j=0$. From the fourth band on one has $U\ge13$, and $U=13$ requires $t=13,\Delta=0$ and alternating highs and ordinary vertices. These follow by $A>P$, $B<2P$ at a power $P$, with the first two bands as in FREETRI and FREEBUNDLE.

Use the following choices in DEGREE_PRICE.

* Delete the edge between the sevens of each triangle.
* For a one-high pentagon $x,1,2,3,4$ delete $23$. For an unbalanced singleton $x,a,y,b,c,d$ delete $bc$.
* In an ordinary-ended theta break two arms by deleting edges arbitrarily. For the remaining classes with high poles use the middle ordinary-ordinary edge choices of DEGREE_PRICE, including the three-high singleton.

These choices preserve the payments already made. Write $J$ for the graph after these openings. Use the term 32-cycle for a simple cycle from the third band. All references to an earlier class include its full set of edges before its own opening.

## Triangle contacts

Every surviving 32-cycle with $t\le3$ avoids the ordinary vertices of every triangle. A meeting at a seven entails an edge by the degree bound, necessarily a high-seven edge. If only one such edge occurs, replacing it via the other seven of the triangle adds one to $U$ and preserves $t$. Here $U=8$ since $1\le t\le3$. The result has $U=9$ with a high, impossible. If both edges occur, bypassing the high gives a cycle with $U=8$ and one fewer high. Both seven turns still contribute defects, since both use the edge off the triangle. Thus $t-1\ge3$, impossible.

## Excursions off an entire 16 class

Let $F$ be a complete class in FREEBUNDLE, including singletons. Every two of its vertices lie together on a pair cycle of the class, of $U$-length four. Let $D$ be any 32-cycle in $J$ sharing an edge with $F$. For every exterior path of $D$ between successive distinct visits to $F$, write $z$ for its length and $e\le2$ for the shorter distance between its ends on such a pair cycle. The two closures have lengths $z+e,z+4-e$ in the graph after the triangle openings. Hence each length belongs to $\{4,7,8,9\}$ or is at least 13. Also $e$ is a positive multiple of one half.

For $z\le8$ the following table is exhaustive. In fact the second length is at most $23/2$. The $e=1,z=6$ possibility giving lengths seven and nine has already been omitted. The nine closure would have no highs, leaving the smaller arc of the four-cycle to supply at least five, impossible. For $e=3/2$ the two ends are of different types, one high and one ordinary, so a nine closure is impossible.

|$e$|possible $z$|
|---|---|
|$1/2$|$7/2$|
|$1$|none|
|$3/2$|$11/2$|
|$2$|$2,5,6,7$|

The entry $z=2$ would give another arm of $F$, impossible. The entry $z=7/2$ closes with a high-ordinary edge into a cycle of length four. If this is from the same class it contradicts the exterior path condition. If from a different class, the shared edge survives in $J$. Indeed by FREEEARLY such a contact occurs only between three-high cycles, and FREETHETA excludes it at an ordinary-ended theta. Every other three-high class is opened only on edges between two ordinary vertices. Thus the length-four closure would still be present in $J$, impossible.

It follows that all exterior paths cost at least five, whether or not $z\le8$. There is exactly one, since $D$ costs at most nine and cannot lie entirely in $F$ after opening. The intersection with $F$ is a single path of positive length at least one half, so $z\le17/2$. At $z=17/2$ the larger closure costs strictly between nine and thirteen, impossible. This justifies the table for the unique exterior path. The entry $z=7$ is impossible as well, since the two nine closures would leave no high on the chosen pair cycle.

## Low numbers of highs

Suppose $t(D)\le3$. A $D$ of length nine avoids $F$ since any shared edge would give ordinary ends on the exterior path, forcing $e=2$ in the remaining table. The interior path of this nine lies in a pair cycle of $F$. Indeed this holds for a singleton or for a path using at most two arms. A path using three arms would contain both poles and an entire arm between them. The nine has no highs, ruling out high poles and also the ordinary-ended theta since every arm there contains a high by FREETHETA. On a containing pair cycle the two arcs have equal length $e=2$. Thus the interior path has length two and $z=9-2=7$, already excluded. For $U(D)=8$ consider the remaining entries.

* If $z=5$, both closures are sevens, each with at least five highs. Beyond the highs on the exterior path, including its two endpoints, each closure needs at least two more. The pair cycle would have at least four highs, impossible.
* If $z=11/2$ the seven closure uses the shorter arc of length $3/2$, with one high endpoint, one ordinary endpoint and only one interior ordinary vertex. It has at most one additional high in its interior by independence of highs. The exterior has at most three highs, so the seven closure is impossible.
* Thus $z=6$ and $D$ uses a path of length two within $F$. Its endpoints are antipodal on **every** pair cycle containing them. Replacing it by any of the other length-two paths gives another 32-cycle in the graph before the 16 openings.

For a bundle with at least three arms, these endpoints must be its two poles. Indeed any other pair of mutually antipodal vertices lies interior to different arms. Their distances to one pole are $s,2-s$ with $s=1/2,1$ or $3/2$. Taking the shorter segments to opposite poles and a third arm gives a path of length three or four between the same two endpoints. Length four closes to ten, impossible. Length three closes to nine but $s$ is then half-integral. If the poles are high this closure contains a high. If the poles are ordinary the two interior endpoints are high. Both are impossible. With endpoints equal to the poles, the intact arm is forced, so there is only one possible place of transit in $J$.

## One or no high

We claim that if $t(D)\le1$ then $D$ shares no ordinary vertex with any of the opened classes. Such a meeting entails a shared edge by subcubicity at the ordinary vertex. We have already settled triangles and the case $U=9$. For $U=8,t=1$ all ordinary turns in $D$ have lower end four, so in particular there is no fifteen. At a contact the endpoints are ordinary, since $D$ has only one high and the two ends are of the same type. Both have exterior edges in $D$.

In an ordinary-ended theta no exterior incidence is available at a pole, since all three of its edges already lie in the theta. Thus this contact is impossible even for $t(D)\le 3$.

For a singleton or a two-arm class let $C$ be its pair cycle. The other arc of $C$ gives a second eight-ordinary cycle $D'$ after substituting it for the path in $D$. If $D$ used the unique high of $C$ when $C$ has one, $D'$ has no high, impossible. If $D$ used no high of $C$, then its path in $C$ consists of three consecutive ordinary vertices, which in a pentagon always includes $23$, already removed. The same argument disposes of the no-high path in an unbalanced singleton, where the only such three consecutive ordinary vertices are $b,c,d$.

There remain two or three highs in $C$. With two, the two arcs in question must each contain one high. Indeed a no-high path leaves the unbalanced case just excluded. Then $D,D'$ have no defects, so each endpoint of the common path needs two different turns of lower end four, forcing both to be eights, impossible on $C$. With three, each arc contains at least one high since a path of length two between ordinary ends has just one other ordinary vertex, hence at most two highs. Now $D'$ has two highs and $C$ contains only sevens. Both endpoints take their unique exceptional turn in $D$, so $D'$ has at least two defects, impossible.

Consequently all surviving 32-cycles with zero or one high are disjoint from earlier ordinary vertices. They may still meet earlier classes at highs, and they may meet other 32-cycles.

## Uniqueness of the contact at a singleton

Suppose some 32-cycle $D$ in $J$ with $t(D)\le3$ shares an edge with a singleton $C$ of the second band. **Every** 32-cycle in $J$ sharing an edge with this singleton uses the very same path on $C$, even if it has many highs.

Write $x,y$ for the antipodal ends of the path of $D$ in $C$ and $P$ for the exterior of length six. The analogous exterior $Q$ for another cycle has length five or six for antipodal ends, and $11/2$ for ends at shorter distance $3/2$. The positions on $C$ lie at integer positions for highs and half-integer positions for ordinary vertices, modulo four, in a suitable orientation. Assume the end pairs differ.

First suppose $P,Q$ meet at an interior vertex. If the other pair is antipodal, a nearest pair of ends, one on each path, lies at distance $1/2$ or one. If the other pair is not antipodal, it has one end of type opposite to $x,y$, at distance $1/2$ from one of them. In all these cases a path between the two nearby ends can be found on $P,Q$ with interior off $C$ and length strictly less than twelve, by trimming a connection through a meeting point. It uses only surviving edges. The excursion calculation for $e=1/2$ or one still excludes this. In fact if the smaller closure costs below thirteen it must cost at most nine. Then the other costs at most twelve, so the only possibilities are the same forbidden $4,7$ pair with the shared edge surviving, or the forbidden $7,9$ pair. If the smaller costs at least thirteen the path needs length at least twelve.

Now suppose the interiors are disjoint. For a non-antipodal second pair, when one end is shared the other ends have distance $1/2$. Closing along this arc gives a cycle of length twelve, impossible. With no shared end the pairs interlace. Indeed, placing $x,y$ at $0,2$, the other pair up to reflection and a half-turn is $1/2,3$. Close the paths using arcs of lengths $1/2$ and one. The result has length thirteen, impossible since $P$ contains at most three highs and cannot alternate over length six.

Two distinct antipodal pairs interlace. If their shorter matching arcs have lengths $1/2$ each, closing $P,Q$ along them costs twelve or thirteen, again impossible. If those arcs have length one each, a length-five $Q$ again gives thirteen. A length-six $Q$ gives two closures of length fourteen, one for each matching by consecutive arcs. The four terminals must be all ordinary, since otherwise all four would be highs and a 16-cycle has at most three. Let $h_C$ be its high count. Across the two closures the total high count is at most $2\cdot3+2\cdot6+h_C\le21$, because a path of length six between ordinary ends has at most six highs and the arcs split the highs of $C$. At each of the four ordinary terminals the two closures and $C$ use its three different turns. Thus the two closures together have at least
$$
               8-\#\{\text{eights of }C\}-\Delta(C)\ \ge\ 6
$$
defects coming just from those terminals. Each length-fourteen cycle requires at least nine highs plus its defect count, contradicting $21<18+6$.

This proves uniqueness of the pair. Exactly one of its two paths in $C$ survives the opening, proving the assertion.

## Terminal restrictions at two highs

For a 32-cycle $D$ in $J$ with $t(D)=2$, the following list contains every possible 16 contact. At each contact the exterior still has length six.

1. A bundle with at least three arms has only the high-pole transit, hence no internal high on its retained arm. An ordinary-ended theta cannot occur.
2. In a singleton the two terminals may be the two highs on an opposite pair of positions. The retained path then contains no third high. Otherwise the terminals are ordinary. Let $h_1,h_2$ count the internal highs on the traversed and unused halves of $C$.
3. A one-high pentagon is impossible. Its two possible no-high passages of three consecutive ordinary vertices both use $23$. A passage using the high gives $h_1=1,h_2=0$, and the alternate eight-ordinary cycle has just one high. At each terminal the turn of $C$ and the turn of the alternate are both lower-four. Hence both terminals are eights, and $D$ uses a lower-three turn at each, impossible.
4. In an unbalanced cycle the $0,2$ case is removed by $bc$. In the $2,0$ case the alternate has no high, impossible. Thus the only two-high possibility at ordinary terminals has $h_1=h_2=1$, also including balanced singletons. The three cycles $C,D,D'$ with $D'$ the alternate each permit one defect. At the two terminals alone the three cycles use at least three defects since at most one terminal is an eight. Consequently exactly one terminal is an eight, each of the three cycles uses one defect at a terminal, and all other turns on those cycles are lower-four.
5. At a three-high singleton one has $h_1,h_2$ equal to one and two in some order. The order $2,1$ leaves a single high on $D'$, so both terminals, necessarily sevens, would be defective on $D$. Thus $h_1=1,h_2=2$.

The uniqueness at a singleton and these terminal restrictions do not yet bound the total rank contributed by the exterior paths.
