# Paying for all surviving two-high contacts with earlier bands

**Proposed proof and small arithmetic check, pending review.** Use DEGREE_TRANSIT and its inputs. Terms from [ISOLATED](../bridge25_night/ISOLATED.md) may also be included as described below. All ordinary rows are heavy. Let $n_T$ count the earlier 16-classes having any edge on a two-high 32-cycle after the specified openings of DEGREE_CONTACT. These are precisely the classes represented in DEGREE_TRANSIT. We obtain
$$
                        S\ge 3+G_1+G_2+6n_T.                         \tag{1}
$$
This is more than enough for one additional opening per such class in DEGREE_PRICE. A single opening on its transit hits **every** surviving 32-cycle through that class in an edge. Consequently no additional payment is needed for any two-high 32-cycle through earlier ordinary vertices. The inequality does not count classes which meet a surviving 32-cycle only at highs.

## The selected regions

Use the selection in DEGREE_TRANSIT, retaining one member of each matched pair and every other representative with no ordinary overlap. The corresponding regions $B=F\cup D$ are disjoint in ordinary vertices. Replace each selected earlier class $F$ in DEGREE_JOINT by its full $B$, in the first collection, removing the old contribution of $F$. Leave the other earlier classes alone. In particular we do not alter the original $G_1,G_2$ labels in (1). We will use the difference between the new contribution and the old one. In HH there can be several arms, while LL has exactly two short arms and the longer return, as in DEGREE_TRANSIT.

The charges at an ordinary exit or a high location are specified as discounts $c_i$. At an ordinary exit subtract $c_i$ linearly from its edge. At a high incident to the region subtract $c_i$ on the XOR of incidences on the high side of the incidence-tree cut, exactly as in FREETHETA. There are no negative discounts on XORs. The allowance for a passage between two distinct terminals is $1-c_i-c_j$ including both terminals. A high can also be visited alone at cost one.

* For HH give discount zero to the two highs, 17 to each ordinary exit on a short arm, and $-1$ to each ordinary exit on the long arm.
* For LL the two ordinary poles have no exits. Give discount 17 at each short-arm high $x,y$, 12 to either short-arm interior ordinary exit, zero at the long-arm high $z$, and $-3,-1,-1,-1,-3$ to the five possible ordinary exits along the long arm in order.

## The lower and upper estimates

For each fixed pair of locations $i,j$ consider all simple paths between them in $B$, including the two terminals. Use just 4 and 7 as the lower and upper ends on all ordinary vertices and one at all highs. This is conservative since the region has no fifteens. Write
$$
            \Phi(i,j)=1-2\min A_{ij}+\max B_{ij}
$$
for these surrogate sums on the paths. The extrema need not be realized on the same path. The following tables give minima of $\Phi$ over the location types, using distinct terminals. In HH the order is the highs, short-arm ordinary vertices, long-arm ordinary vertices.

| |0|1|2|
|---|---:|---:|---:|
|0|25|34|1|
|1| |43|17|
|2| | |−2|

For LL use the order $x,y$, short-arm interior ordinary vertices, $z$, first and last long-arm interior ordinary vertices, the other three long-arm ordinary vertices.

| |0|1|2|3|4|
|---|---:|---:|---:|---:|---:|
|0|47|47|17|38|17|
|1| |41|17|38|11|
|2| | | |1|4|
|3| | | |−5|10|
|4| | | | |25|

These are finite path sums. For HH it suffices to take just two short arms, including the specified terminals, since further paths can only improve the estimates. For LL orient the arms so the first goes from pole $a$ via high $x$ and ordinary $c$ to pole $b$. The second uses $y,d$ in either order and the high $z$ has six possible positions relative to the five interior ordinary vertices on the return. The check [degree_transit_check.py](degree_transit_check.py) enumerates the paths in these thirteen tiny graphs by appending each unused neighbour. With either direction $c_i+c_j\le\Phi(i,j)$ in all entries. As a control increasing every 17 to 20 fails one HH and two LL entries. See [forward](degree_transit_1.log) and [reverse](degree_transit_-1.log).

    python3 -I degree_transit_check.py 1
    python3 -I degree_transit_check.py -1

In particular every passage between distinct highs has actual combined score at most $-16$, whether or not this is fully exploited in the assigned discounts. We next justify the use of separate extrema.

## Comparing the lifts

Suppose a simple cycle uses our passage with the rest of the cycle outside $B$, except for the terminals. Hold the rest fixed. We are allowed to combine extrema from multiple such lifts whenever they all lie in the same dyadic gap. If all have scale at least 64, this follows directly. The available upper sums at two distinct scales $P<P'$ differ by more than $6P/5$, since they are below $2P$ at the smaller scale and above $8P'/5$ at the larger. A local path in $B$ uses at most ten ordinary vertices and three highs. In HH it can use portions of at most two short arms besides the long arm because passage between arms is only at the two poles. In LL there are just nine ordinary vertices. A path between distinct terminals uses at least one ordinary vertex by high independence. Hence the local upper variation is at most $10\cdot8+3-7=76$, less than $6\cdot64/5$.

Whenever a terminal belongs to $F$ but is not one of its two poles, all lifts have scale at least 64. Indeed every local path at such a terminal uses an edge of $F$. An exterior edge precludes a scale-8 or scale-16 lift, since no such cycle through this edge leaves $F$. Every original scale-32 cycle using an edge of $F$ traverses exactly a whole short arm between its poles by DEGREE_TRANSIT. This is incompatible with a terminal in the interior of a short arm.

For a passage between the poles of HH, one choice uses a short arm. Its closure cannot have scale 8 or 16 as before. At scale 32 its exterior would have length five or six in $U$. Closing that exterior with the long arm instead would give a simple cycle of length eleven or twelve, impossible. Thus the short-arm lift has scale at least 64. Replacing that arm by the long one only increases the upper sum, proving the assertion for all choices here.

The remaining pairs of terminals are on the long arm, possibly including one HH pole. If their $U$-distance along that arm is at most one, take the direct passage only. It uses at most two ordinary vertices and one high. With two ordinary terminals the score is at most three. With one high terminal it uses just one ordinary vertex and the score is at most two. These respect the charges directly.

Otherwise every path between these terminals has $U$-length at least $3/2$. Indeed the direct one has this property and the opposite route on the long arm plus one short arm has length eight minus the direct distance, with the direct distance at most $11/2$. Each path has at least one interior-to-the-long-arm ordinary vertex, counting ordinary terminals. No such vertex lies on an earlier cycle, by DEGREE_TRANSIT, so every lift has scale at least 32. To compare the direct and an alternate route, their union is a 32-cycle $C$ with two highs, of original metric mass 34. Its mass is 34 for any short arm. The original metric assigns masses $1,4,4,6$ at highs, sevens, eights and fifteens respectively. On any portion here it is at least four times $U$. If one lift were in the 32 band and the other higher, the latter would be the binary sum of $C$ and the former lift and have mass strictly below
$$
                           34+40-2\cdot6=62.
$$
This is impossible at scale 64 or higher. If both are at least 64 the upper variation argument applies. Thus the direct and alternate paths always give the same gap. This proves the comparisons.

As in ISOLATED, changing one lift at a time yields the required common gap. At the earlier pieces where actual intervals overlap, that overlap likewise forces the same gap. Thus local extrema for the score can be added when the portions meet just at a retained high, with one unit removed for each duplicated high.

## Incidence forest and joint contraction

We may simultaneously include the contractions of the isolated zero-high, one-high and unbalanced two-high cycles of ISOLATED, since original isolation excludes any ordinary meeting with the regions or earlier classes. Use the joint procedure there and in DEGREE_JOINT with the following checks.

The enlarged graph between first-collection pieces and their incident highs is still a forest. If there is a shortest incidence cycle involving a new piece, choose passages between consecutive highs. Distinct pieces are disjoint in ordinary vertices. Except for two pieces sharing at least three highs the choices are independent and yield simple cycles, as any extra common high would shorten the incidence cycle. The actual passage estimates between distinct highs are all at most $-5$. The common-gap argument, applied with the rest fixed for each change, gives an impossible combined score below three.

For the exception, if a new region shares three highs with another piece it is LL. In particular the other piece contains the two short-arm highs $x,y$ of this LL region. An earlier theta containing both would contradict FREEBUNDLE, since the LL singleton has a pair cycle through both. The only remaining possibility is another LL region. In that region there is an $x,y$ path of $U$-length at most four avoiding the third common high. If these are its short-arm highs use the shorter arc in its 16-cycle. Otherwise use the shorter arc in the 32-cycle consisting of its long arm and the short arm containing the other specified high. In the first LL region we can join $x,y$ along its own singleton by a path of length at most two avoiding the third high. Together these form a cycle of length at most six with a shared ordinary vertex in the first 16-cycle but also an exterior edge. This contradicts the triangle and 16-class exclusions of DEGREE_TRANSIT.

Contract the enlarged forest as in DEGREE_JOINT. The actual bounds along a tree path between distinct original highs still give score at most $-5$, regardless of whether the assigned charges used the whole saving. Hence the other high-ended bundles do not acquire loops or duplicate endpoint pairs by the same one-arm or two-arm comparison as there. Each LL high-side XOR at $x$ or $y$ is nonzero. Such a high has just two incidences in $B$. An exterior incidence cannot go directly to another vertex of $B$, since closing by a path in $B$ would require scale at least 64 by the preceding comparison, while the lower end could not exceed $4\cdot10+3$. Start with one such exterior incidence, use connectivity of $H-x$ or $H-y$ to reach the rest of $B$ and stop on first entry. Close inside $B$. This activates the branch parity exactly as in FREETHETA. No such check is needed at the HH poles.

Use the second collection including CUTPRUNE deletions on the remaining bundles. No selected region uses a cut edge of any such pocket, since a cut edge has an incidence at an ordinary vertex of the corresponding bundle. Each region is therefore wholly on one side of each cut. All projection, bypass and XOR arguments in DEGREE_JOINT apply, also to the new high-side terms. Other new charges are linear on ordinary exits and survive with their nonvirtual coordinates. No cut in the induction increases the other terms on the two children in total. At an omitted supervertex the two recorded locations again agree at one high, so a region never needs a new passage there. At retained supervertices the tree route and comparison just proved apply. The pocket switches preserve these newly used locations. This gives the lower bound on all nonzero even sets.

The rank payment in DEGREE_JOINT extends. Each HH region uses $2t+2$ high incidences and has at least $t$ cubic ordinary vertices by H3 on each short arm. Its own rank is $t$. Thus in the degree count, half the ordinary cubic count plus one quarter the high incidences gives at least $t+1/2$. LL uses six high incidences and at least two cubic vertices, the poles, for its rank two. The final rank stays positive. For the payment of zero XORs in ISOLATED, a tree with any HH region already contains an ordinary exit on some short arm of that region. This supplies a distinct retained nonbridge incidence. In an LL region each of the three highs has just two incidences there, so the leaf-high argument of ISOLATED is unchanged. Thus its block counting and gains may be included simultaneously.

## Gains

For HH every cubic contributes minus one and every port contributes at least minus one, **except** for a port eight with lower end three, which contributes minus two. To account for this exception, let $e_B$ count these ports in the region and use the weaker lower bound $-2t-6-e_B$. The short arms together have at most one defect, as does the long arm, so $e_B\le2$. With $m\ge t$ short-arm exits, the gain from merging the highs, adding the old ordinary contributions and subtracting the new corrections is at least
$$
                 1-2t-6-e_B+17m-6 \ \ge\ 15t-13.
$$
For $t\ge3$ this exceeds the old $g\le3t-1$ by at least twelve. For $t=2$ we have $e_B\le1$ since any two arms give a cycle with two highs and at most one defect. Hence the gain is at least 18, while the old $g\le6$.

For LL the four old ordinary contributions on $F$, together with any discounts at ordinary exits inside its short arms, sum to at least zero. The two poles are cubic and contribute minus one each. By DEGREE_CONTACT the sole eight and the sole defect in the 16-cycle are at poles, so either other ordinary vertex is an exceptional seven. It pays one as a port or at least $12-1$ as a cubic. The five ordinary vertices internal to $P$ are nondefective by the same terminal argument. They contribute at least $-5$. Merging the highs gives two and the high-side XORs give 34. The adverse linear terms on the long arm cost at most nine. Thus the gain is at least $2+34-5-9=22$, against the old three in the unbalanced case or at most six in the balanced case.

Every selected region therefore adds at least twelve to the former bound. The selection has size at least $n_T/2$, proving (1) and preserving the simultaneous ISOLATED gains. In DEGREE_PRICE this supplies at least $36n_T$ against the cost $32n_T$ of the transit deletions. These are distinct from openings at any isolated cycle. No high incidence, cubic-seven payment or mass loss beyond the previous payments is needed for this comparison.
