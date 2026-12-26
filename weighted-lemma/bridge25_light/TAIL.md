# Improving the shortest-band path by one edge

**PROVED, refereed by a fresh Astra run only (astra64_ref_threes25, 25 December 2026).** This argument uses only the structural conclusions before the sharpening section of astra64_close_V/work/WINDOW.md. In particular it does not use an enumeration of band components.

## Statement

Let $k\ge32$ be dyadic. In a finite simple subcubic graph suppose every cycle order lies in one of the intervals $(t,4t/3)$ for dyadic $t\ge k$. Call the cycles in $(k,4k/3)$ short. If they exist, their union contains a path of length at least
\[
                 L=\left\lceil\frac{2k+3-\lfloor4k/3\rfloor}{2}\right\rceil
\]
whose internal vertices have degree two in that union.

Consequently, starting at girth at least 33, the cycle rank satisfies
\[
      q\le\left(\frac1{12}+\frac1{22}+\frac1{44}+\frac3{128}\right)n
           =\frac{739}{4224}n
           =\left(\frac7{40}-\frac1{21120}\right)n.                 \tag{1}
\]

## 1. The configuration on a longest short cycle

Suppose no such path exists. Write $\lambda=L-1$, $m=\lfloor4k/3\rfloor$. Then
\[
     2\lambda\le 2k+2-m,\qquad \lambda\le k/2 .
\]
Take a longest short cycle $C$ of length $c\le m$, and put $g=k+1$, $\delta=c-g$. All lengths here count edges. An ear joins two distinct vertices of $C$ and otherwise avoids $C$, including its edges. It is tight if both closures on $C$ are short and loose if only one is. Mark the ends of the tight ears. A loose arc is the arc of $C$ in the short closure of a loose ear.

We specify the facts from WINDOW.md used here.

* Every vertex of degree three on $C$ in the short-cycle union is an end of a tight or loose ear. A loose arc has length at most $\delta$. A tight ear has length at most the smaller closing arc by maximality of $c$. Thus each closing arc of a tight ear has integral length at least $k/2+1$.
* With no marks there is a path of the required type of length at least $c-2\delta$ if there is a loose arc, or $c-1$ otherwise. Both exceed $\lambda$.
* With marks, the two minimal arcs $A,B$ containing the starts and ends of the oriented tight ears described in WINDOW.md have lengths at most $\delta$. The separation of any two starts in $A$ plus that of their respective ends in $B$ is at most $\delta$. Indeed the sum is the size of the symmetric difference of the two oriented closing arcs.
* Consider the inclusion-maximal loose arcs meeting either of the open gaps between $A,B$. If both gaps are met, these arcs intersect pairwise and their union is one interval $W$ of length at most $2\delta$, containing a whole marked arc, say $A$. This is the conclusion of the finding-a-gap argument of WINDOW.md.

Two integer improvements will matter. First $|A|,|B|\le\delta-1$. For separation $\delta$ on one side, the two ends on the other side would agree. But all the oriented closing arc lengths are between $k/2+1$ and $c-k/2-1$, a range of width $\delta-1$. In particular the marked case itself requires $\delta\ge1$. Second, each gap has length at least
\[
             \left\lceil\frac{2(k/2+1)-\delta}{2}\right\rceil
                =\left\lceil\frac{2k+3-c}{2}\right\rceil\ge L .
\]
Indeed, as in the marked-vertices proof in WINDOW.md, the gap is the intersection of the two oriented closing arcs giving the extreme start and end, or the same intersection for their complements. Each has length at least $k/2+1$ and their symmetric difference has size at most $\delta$.

Therefore both gaps meet considered arcs. The interval $W$ does not reach $B$, since otherwise the remaining gap has length at least
\[
     c-2\delta-(\delta-1)=3k+4-2c>\lambda .
\]
For the last inequality use $2\lambda\le2k+2-m$ and $c\le m<4k/3$. Write $W=[0,w]$ in cyclic coordinates on $C$. Its endpoints are unmarked, since it contains $A$ and meets both open gaps. Put $b=|B|$. The two remaining gaps between $W$ and $B$ each have length at most $\lambda$, whence
\[
       w\ge c-b-2\lambda\ge k+2-2\lambda\ge m-k>\delta .           \tag{2}
\]
In particular $W$ is not one loose arc.

## 2. The extreme loose arcs meet in exactly one point

Take considered arcs $[0,v],[u,w]$ with $0<u\le v<w$. Put $j=v$, $i=w-u$, $o=v-u$, so $i+j=w+o$. Take shortest exterior ears $P',P$ for these two arcs, respectively, with lengths $p',p$. As in WINDOW.md take shortest paths with all circle edges deleted, breaking ties by a common infinitesimal perturbation. Shortening preserves the short closure and cannot make it tight since its arc has length at most $\delta<g/2$. By the degree bound no other vertex of $C$ is internal on such a path. Two such paths intersect in one path if at all, by uniqueness of shortest subpaths. The common path has positive length by subcubicity. We have
\[
       2k+1-c+i\le p\le c-i,\qquad p+i\ge g,                    \tag{3}
\]
and the corresponding bounds for $p',j$.

Suppose $o>0$. If the ears are disjoint, using them with the arcs of lengths $c-w,o$ gives a simple cycle. Its length is at least $4k+2-c$ by (3) and at most $3c$. This lies strictly between $8k/3$ and $4k$, impossible.

Otherwise, after removing the common path there are two disjoint ears. If they pair $0,w$ and $u,v$, the first one has length at least $2k+1-w$. Indeed 0 is unmarked and the two arcs have lengths greater than $\delta$ by (2) and $w\le2\delta<c-\delta$. The second ear has length at least $g-o$ by girth. Their sum exceeds $2c-w-o\ge p+p'$, impossible.

The remaining pairing is $0,u$ and $v,w$. Each of these ears has an unmarked end. The arc complementary to its own small arc of length $u$ or $w-v$ cannot give a short closure, since a loose arc has length at most $\delta$ and a tight ear has marked ends. Thus their lengths sum to at least
\[
                   2(2k+1-c)+w-o .
\]
The arcs of lengths $c-w,o$ again close them to one simple cycle of length at least $4k+2-c$ and at most $3c$. This completes the proof that $o=0$.

Write $z=u=v$. Removing the common initial path of the ears from $z$ leaves one exterior ear $R$ from 0 to $w$. As in the first pairing above,
\[
                     2k+1-w\le |R|\le 2c-w-2 .                   \tag{4}
\]

## 3. A tight ear across the larger remaining gap

By reflection take the gap on the right of $W$ to be at least as long as the other. Write $y=w+r$ for the first point of $B$ in that direction. Then
\[
     \lambda\ge r\ge (c-w-b)/2\ge (3k+4-2c)/2,\qquad
     c-y\ge 2k+2-c-\lambda\ge (3k+4-2c)/2 .                     \tag{5}
\]

There is no tight ear from $z$ to $y$. If there were, take such an ear shortest as before. Its length is at most $i+r$. Compare its short closure along $[z,y]$ with the short closure of $P$ along $[z,w]$. They share $i$ circle edges and at least one further edge at $z$. Thus their symmetric difference has length at most
\[
            c+2(i+r)-2i-2=c+2r-2\le 2k.
\]
It is a simple cycle, since the two exterior ears have just a common initial segment from $z$. It must be short. Its circle arc from $w$ to $y$ would then be loose since $w$ is unmarked. This arc would be contained in a considered maximal arc, impossible because $W$ does not reach $B$.

Now take a shortest tight ear $Q$ from some $x\in A$ to $y$ with length $s$. We have $0<x<w$ and $x\ne z$. We claim $Q$ is disjoint from $P,P'$. For instance, an intersection with $P$ would leave, after removing the common path, two disjoint ears. One joins $y$ to either $z$ or $w$. It cannot be tight by the preceding argument and the unmarked endpoint $w$. Neither closure can use a loose arc, since such an arc from $W$ to $B$ meets an open gap and would be contained in the considered union $W$. Hence this new ear has length at least $2k+1-\lfloor c/2\rfloor$. The other ear has both ends in $W$ and length at least $g-w$ by girth. Together these exceed $s+p$, since
\[
  3k+2-\lfloor c/2\rfloor-w
            > \lfloor c/2\rfloor+c-i\ge s+p.
\]
Indeed $3k+2-2c-j>0$ by $j\le\delta$ and $3c<4k$. The proof for $P'$ is identical. Thus $Q$ also misses $R$.

## 4. Contradictory alternating closures

Suppose first $x>z$. The ends of $P,Q$ alternate. One simple cycle using them has length
\[
                         p+s+(x-z)+r.
\]
It exceeds $c$. Indeed (3) gives $p\ge(3k+2-c)/2$, while $s\ge k+1-c/2$ by girth, and (5) gives
\[
                         p+s+r\ge4k+4-2c>c.
\]
It therefore has length at least $2k+1$. As $p\le c-i=c-w+z$, it follows that
\[
                         s+x+r\ge2k+1-c+w .
\]
The ends of $R,Q$ also alternate. They give a simple cycle of length $|R|+s+x+r$, at least $4k+2-c$ by (4). On the other hand $s\le c-y+x$ by tightness and maximality, so this length is at most $3c-2-2(w-x)<4k$. This is forbidden.

If $x<z$, use $P',Q$ with the two arcs of lengths $z-x,c-y$. This gives length $p'+s+z-x+c-y>c$ by the same bounds and (5). Since $p'\le c-z$, it follows that $s-x+c-y\ge2k+1-c$. The cycle using $R,Q$ with the arcs of lengths $w-x,c-y$ has length at least $4k+2-c$. Since $s\le y-x$, its length is at most $3c-2-2x<4k$. Again this is forbidden, completing the path proof.

## 5. Rank calculation

Delete one edge of the path. It lies on a current short cycle so the rank falls by one. The internal vertices all cease to belong to the current short-cycle union since every such cycle through one uses the full path. Thus at each scale at least $L-1$ vertices per deletion can be charged without repetition. Repeat at that scale and then pass to $2k$, as in WINDOW.md. Connectedness is not required.

Starting with $k=32,64,128$ the values of $L-1$ are $12,22,44$. At every subsequent scale $L-1\ge k/3$. The sum of $3/k$ for dyadic $k\ge256$ is $3/128$. Summing the rank losses until the graph is acyclic gives (1).
