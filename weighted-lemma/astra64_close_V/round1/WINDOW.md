# A bound in one range

## PROVED — Statement

Let $k\ge4$ be a power of two and $G$ a subcubic graph with girth at least $g=k+1$ and all cycle orders allowed in the sense of V. Call cycles of length less than $4k/3$ short. Suppose one exists. Put $c$ equal to the largest length of a short cycle and $\delta=c-g$. In the union of all short cycles there is a path of length at least

$$
 \min\{(g-\delta)/2,\ (c-3\delta)/2\}=(c-3\delta)/2
$$

whose internal vertices have degree two in that union. The degree restriction on the path refers only to the union.

## PROVED — Classification at a longest short cycle

Fix a short cycle $C$ of length $c$. An ear has distinct ends on $C$ and is otherwise off $C$, including its edges. Say an ear is tight if both closures using the two arcs of $C$ are short, and loose if just one is short. Mark the ends of all tight ears. The following facts use that all non-short cycles have length at least $2k+1$, and that a cycle shorter than $4k$ has length less than $8k/3$.

* A tight ear of length $p$ with closing arcs of lengths $a,c-a$ satisfies $p\le\min(a,c-a)$ by maximality of $c$. Both arc lengths are therefore at least $g/2$.
* Call the closing arc of a loose ear that gives the short cycle a loose arc. Its length $a$ satisfies $2a\le 2c-2k-1$, hence $a\le\delta$. Its complementary arc gives a long cycle.
* Every vertex of degree three on $C$ in the short-cycle union is an end of a tight or loose ear. Indeed a short cycle using its third edge supplies an ear of length at most $c$. If both closures were long their total length would be at least $4k+2$, exceeding $3c$.

Here and below a nonempty even edge set of size below $2g$ is a single cycle, by decomposition into cycles.

## PROVED — The marked vertices

The marked vertices, if any, lie in two closed arcs $A,B$ of length at most $\delta$ each. Each tight ear has one end in each arc. The two intervening open gaps have lengths at least $(g-\delta)/2$, strictly greater than $\delta$.

To prove this, take any two distinct tight ears $P,Q$ with closing arcs $I,J$, choosing one of the two arcs arbitrarily for each. The two even sets with off-circle part $P\triangle Q$ and on-circle parts $I\triangle J$ and its complement have total size at most $3c$, so at least one is short (a single short cycle). They cannot both be short. Otherwise $|P\triangle Q|\le c/2$, since one circle part has length at least $c/2$. An ear has length at least $g-c/2$ by closing it on a shorter arc. Hence the off-circle part would be a single ear, as it has length less than $2(g-c/2)$, and this ear is tight. By parity of endpoints this is possible only if $P,Q$ share exactly one end. Their other ends then lie on an arc of length $c-g$ opposite that end, too close together to be the ends of a tight ear.

Consequently one even set has size at most $c$ and the other at least $2k+1$. Subtraction shows that either $|I\triangle J|\le\delta$ or $|I\triangle (C\setminus J)|\le\delta$. Fixing one arc and orienting all choices to be close to it gives pairwise differences at most $\delta$, since $3\delta<c$. View the chosen arcs in the same circular direction. Each pair overlaps and does not cover the circle (each arc and complement has length at least $g/2>\delta$). Thus their starts have circular distance at most $\delta$, as do their ends. Points pairwise within $\delta<c/3$ are confined to an arc of length at most $\delta$ by measuring in both directions from any one point. This gives the arcs $A,B$ of starts and ends. For clarity, unwrap at a point before the leftmost start, taking starts in $[0,\delta]$. All ends are then between $g/2$ and $\delta+c-g/2<c$. Their span is at most $\delta$ since the complementary span would have length at least $g-\delta>\delta$. The gap from last start to first end is at least $(g-\delta)/2$ by intersecting the corresponding two arcs, each of length at least $g/2$ with difference at most $\delta$. The same argument applies to the complements.

## PROVED — Disjoint loose arcs

Consider loose arcs maximal by inclusion among all loose arcs. We show that if two such arcs are vertex-disjoint, and each has at least one unmarked end, then a tight ear joins their ends across one of the two intervening gaps (not across a diagonal).

Label the ends $0,1,2,3$ in order so the arcs are $01,23$ of lengths $a,d$. The gaps $12,30$ have lengths $b,e$. Choose shortest ears $P,Q$ joining the respective pairs, resolving ties by a common infinitesimal additive perturbation making all simple paths between fixed endpoints distinct. They still give short closures with the given arcs and cannot be tight by the arc lengths. These paths can be taken as shortest paths in the graph with the edges of $C$ deleted, since vertices of $C$ there have degree at most one. Two such shortest paths intersect in a connected path if at all, by uniqueness of shortest subpaths. They cannot be disjoint, since replacing both arcs in $C$ would give a cycle of length at least $2(2k+1)-c>8k/3$ and at most $3c<4k$.

The common path has positive length by the degree bound. Removing its edges from both paths gives two disjoint ears joining one end of $P$ to one end of $Q$ each. Write $p,q$ for the original lengths.

**Gap pairing.** Suppose the two new ears join $1,2$ and $3,0$ with lengths $r,s$. Then $r+s+b+e\le p+q+b+e<4k$, so at least one gap closure is short, say $r+b$. Assume neither ear is tight. Then $b\le\delta$. We claim $s+c-e$ is short, since otherwise

$$
 r+s>(2k-c+b)+(2k-c+e).
$$

More directly, the length of the arc complementary to $e$ is $a+b+d$, so the long closures $r+c-b$ and $s+a+b+d$ give
$$
 r+s>4k-c-a-d>2c-a-d\ge p+q,
$$
a contradiction. Thus the arc of length $a+b+d$ is loose, contradicting maximality.

**Diagonal pairing.** Now take lengths $r,s$ for $02,13$. The two alternative paths joining across the gaps, $12,30$, through the common path have lengths $u,v$ with $u+v=p+q$. The cycle using the two disjoint diagonals and the gaps has length
$$
 L=r+s+b+e\le p+q+b+e<4k,\qquad L<8k/3.
$$
If both $u+b$ and $v+e$ are short, one of these ears must be tight since $b+e=c-a-d>2\delta$. Otherwise take $v+e$ long by relabelling. The bound
$$
 (v+e)+(s+b+d)≤ L+(q+d)
$$
holds by adding the four terminal segments and the common path (the $30$ path uses the segments at $3,0$ and $Q$ the segments at $3,2$, so the right side counts two extra copies of the segment at $2$). Its right side is less than $4k$, so $s+b+d$ is short. Similarly $(v+e)+(r+b+a)≤L+(p+a)$, so $r+b+a$ is short. Both diagonal ears must be tight, since either loose arc would properly contain one of $01,23$. This would mark all four endpoints, a contradiction.

## PROVED — Finding a gap

Only maximal loose arcs that contain points outside the marked arcs $A,B$ need be considered. Each such arc has an unmarked end, since its length is less than the separation of $A,B$. With no marks we consider all maximal loose arcs.

If there are no marks the maximal loose arcs meet pairwise by the preceding argument. They are confined to an arc of length at most $2\delta$. Indeed, after cutting outside a fixed arc and its $\delta$-neighborhood on both sides, all are intervals meeting pairwise, so have a common point. This leaves a gap of length at least $c-2\delta$ (if there are no loose arcs, use any path of length $c-1$ on the full circle, which suffices for both bounds).

With marks, if one open gap between $A,B$ meets no considered arc we have the desired path. Otherwise the considered arcs meet pairwise. For if two were disjoint, the tight ear across a gap between them would have its ends in $A,B$. So the two arcs run from those ends towards one another through just one open gap, say $U$. Neither can reach the other marked arc. Any considered arc meeting the other open gap $V$ must intersect both, since a disjoint pair is confined to a single gap and the marked arcs. To meet both from $V$ it must go through one whole marked arc and then through the nearer loose arc to reach the farther one. It cannot enter $U$ from both sides, as it is shorter than $V$. This contradicts maximality of the nearer loose arc.

As before the considered arcs lie in their connected union of length at most $2\delta$. This union contains a whole marked arc since it meets both open gaps. Removing the union and the remaining marked arc leaves at most two gaps of total length at least $c-3\delta$. The longer has the required length, with no vertices of degree three in its interior. This proves the assertion.

## PROVED — Sharpening the path bound to $(2k+1-c)/2$

Write $H_0=(2k+1-c)/2$. A gap of length $(g-\delta)/2$ suffices. We only need to improve the case where maximal loose arcs meet both gaps and their connected union $W$ covers $A$, with $B$ on the opposite side. Here $W$ refers only to the considered maximal arcs, and $A,B$ are the minimal arcs of starts and ends used above. In particular $|W|\le 2\delta$. We use the following fact.

If a short cycle has an unmarked exit from $C$, it has just one ear. Otherwise one ear is loose of length at least $2k+1-c+i$ where $i$ is the length of its loose arc. This bound and the girth bound $g-i$ give length at least $(2k+1-c+g)/2$. Three ears would exceed $c$ since the other two each have length at least $g-c/2$. Even two loose ears exceed $c$. With one loose and one tight, let $s$ be the total length on $C$. The tight endpoints are at distance at most $s+i$ on $C$, by walking along the circle parts and replacing the loose ear by its loose arc. Thus $s+i\ge g/2$. The length of the cycle is at least
$$
 2k+1-c+i + g-c/2+s \ge 2k+1+3g/2-3c/2 > c.
$$

Unwrap $W$ as an interval, with left and right ends $l,r$. Look rightward from $A$ toward the first end $y$ of $B$ encountered in that direction. Suppose $W$ stops short of $y$ on this rightward route (even if it meets $y$ from the other side). Then $r$ lies in this open gap and is unmarked. Take a maximal loose arc $I$ ending at $r$ with ear $P$, and a tight ear $Q$ from $x\in A$ to $y$. Let $J$ be the rightward arc from $x$ to $y$. We claim that
$$
 2|I\cap J|\le c+|Q|+|J|-(2k+1). \tag{1}
$$
Indeed, the symmetric difference of $I\cup P$ and $J\cup Q$ must have size at least $2k+1$. If smaller, it would be a single short cycle with exits at $r,y$ (by parity on the circle). By the preceding fact its only ear would give a loose arc from $r$ to $y$, extending the considered union to $y$ on this route. The circle part in that case is exactly the subarc from $r$ to $y$ in $J$, since the other endpoints of $I,J$ must coincide by parity. In detail the arc with these ends in the symmetric difference must be contained in a maximal loose arc, which is considered since it contains $r$. This is impossible. Subtracting twice the common length on the circle now proves (1).

If $x\in I$ then (1) and $|Q|\le |J|$ give $|J|-|I\cap J|\ge H_0$, precisely the length from $r$ to $y$. All these conclusions have a leftward version using $l$ and the other end $y'$ of $B$.

If $W$ reaches $B$ on the left, it cannot reach it on the right since the two gaps together have length at least $g-\delta>2\delta$. In this case every $x\in A$ lies in $I$ since it is more than $\delta$ from the left end of $W$ and the leftmost and rightmost maximal arcs intersect. Hence we are done. The case reaching $B$ on the right is symmetric.

It remains that $W$ is disjoint from $B$. Denote the leftward versions of $I,Q,x,J$ by $I',Q',x',J'$. Suppose both remaining gaps have length less than $H_0$. For every choice of tight ears, $x$ lies strictly left of $I$ and $x'$ strictly right of $I'$. Thus $x<x'$, since $I,I'$ overlap. If $y=y'$ the two choices can be the same, impossible. Write $b=|B|$, $d=x'-x$. We have
$$
 |J|+|J'|=c-b+d,\qquad |Q|+|Q'|\le c-b-d.
$$
To verify the second inequality, the two even sets with off-circle part $Q\triangle Q'$ have circle parts of sizes $b+d$ and $c-b-d$. The former is the smaller, since $b+d\le2\delta<c/2$, so it gives a short cycle by the marked-vertex proof. Its off-circle part consists of two paths, with endpoints $x,x',y,y'$. This follows from parity, the degree bound and connectedness of that cycle. Both paths must be tight ears by the preceding length argument excluding any loose ear in a short cycle with two ears. Hence both join $A$ to $B$. They cannot interchange partners since a tight ear from $x'$ to $y$ contradicts the required order for every choice of ears. If $Q,Q'$ are disjoint this proves the inequality. To ensure this, choose each shortest between its endpoints off $C$ with the earlier tie-breaking. These choices are still tight. An intersection would be a single common path of positive length, and removing it would change partners.

Adding (1) and its reflection, using $I\subset J$, $I'\subset J'$, gives
$$
 |W|\le |I|+|I'|\le 2c-b-(2k+1).
$$
The two remaining gaps then have total length at least $2k+1-c$, a contradiction. This proves the sharpened bound.

## PROVED — Consequence for girth at least 17

At the current scale delete one edge of the path. It is on a short cycle, hence is not a bridge. Each of the internal vertices of the path ceases to be on any short cycle, because every short cycle through one of them used the full path. Repeat with the current short-cycle union. The number of charged vertices per deleted edge is at least $\lceil (2k+1-c)/2\rceil-1\ge \lfloor k/3\rfloor$, by substituting $c\le\lfloor4k/3\rfloor$. At a fixed scale no vertex is charged twice. After all short cycles disappear the girth is at least $2k+1$.

Iterating from $k=16$ until acyclic therefore gives, for a connected graph with girth at least 17,
$$
 \frac{m-n+1}{n}\le\sum_{k=16,32,64,\ldots} \frac1{\lfloor k/3\rfloor}
 \le \frac15+\frac1{10}+\sum_{k=64,128,\ldots}\frac{3}{k-2}
 \le \frac3{10}+\frac3{31}<\frac25 .
$$
Here the floor estimate at $k=32$ is deliberately weakened. The final sum uses $k-2\ge31k/32$. This proves V at these girths, for every order and with no minimality or connectivity hypothesis beyond connectedness.
