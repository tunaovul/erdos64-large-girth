# Joint mass bound through 21

For placement controls and an executable test at the strict capacity boundary use [the additional controls](../astra64_ref_mass25/controls.py) and the [review](../astra64_ref_mass25/REVIEW.md) §3. In particular the last theta comparisons in auditmass16.py are arithmetic checks only. The two single positions are on different arms. The test at mass 19 admits six doubles, rejects seven and admits the seventh when the cap is relaxed by one.

**Proof with finite checks, refereed by a fresh Astra run only (astra64_ref_mass25, 25 December 2026).** Let $G$ be simple subcubic, with vertex lengths one or two. Call length-two vertices doubles. Write $M$ for total mass, meaning the sum of the vertex lengths. On every cycle of mass $c$ with $h$ doubles assume
\[
                     k<c,\qquad 3c+h<4k
\]
for some dyadic $k\ge4$. Give each edge half the sum of its endpoint lengths. The edge metric agrees with mass on cycles.

Write $U$ for the union of cycles of mass 5, 9 or 10. Replace each of its components $L$ by a spanning tree to form $J$. Let $W$ be the union in $J$ of cycles of mass 17 to 21. Then
\[
                   4000(q(U)+q(W))\le 858M.                    \tag{1}
\]
Here $q$ is the dimension of the binary cycle space, with components counted separately. No condition on the number or locations of doubles is imposed.

We use the setup of bridge25_series/joint/V.md. Its weighted inputs are bridge25_series/double/RESULT.md and PRICES.md for $U$, and W16.md here for $W$. The computational dependencies for $U$ are metric.py, fast.py, structural.py, packs.py and the two orders each of struct and packs logs, all in bridge25_series/double. The dependencies of W16.md and the final price checks are local to this directory.

## 1. Regions and templates

Call each $L$ a region and each remaining vertex an ordinary region, including an ordinary double. Exterior edges run between regions. There are no chords of an $L$ outside $U$ by the first weighted input. Give an ordinary region 858 per unit of mass and an $L$ of mass $s$ and rank $a$ the budget $858s-4000a$. These budgets are nonnegative by the local check. We must fund $4000q(W)$.

Use the classes $X$ of short cycles (mass 17 to 21) in $J$ from W16.md. In each component of $W$ their ranks add, all classes have a common vertex, and any two meeting classes intersect in a tree of metric diameter at most four. Any two class edges lie on a short cycle of the class.

For a short cycle visiting an $L$, the visit is one path by the first weighted input. Its two exits give an eligible pair. All alternatives within $L$ differ in mass by at most four. Thus we may change the trees in each $L$ independently and retain the same short cycles on their exterior edges, since all alternatives still lift to simple cycles and none can change band. This works in both directions by starting with either tree choice. Projection to exterior edges is injective on even sets, since the region interiors are forests, so adjacency of short cycles by short binary sum is unchanged. In an $L$ the intersection with the support of one class is exactly the tree spanned by the exits it uses. Indeed each pair of used exterior edges is on a common short cycle of the class and there is just one visit. Thus the used exits form a clique of eligible pairs. Contracting the spanned tree shows that the class rank is also preserved.

Keep the original $J$ to decide all contacts. For measuring one class choose the trees again to minimize simultaneously its spanned tree in each $L$. After splitting all degree-two doubles **in this class** into consecutive units, this is a template in W16.md. Splitting preserves mass. The template bounds on total mass at ranks 1 to 5 are respectively $21,30,38,45,51$.

A two-exit piece in an $L$ gives a path on $m$ unit positions with gain $g$ equal to the maximum minus the minimum passage mass. A branching piece has at least three exits and by the small-component test belongs to a circle of mass 5, 9 or 10. The latter two have precisely three exits. In a branching piece the two end sites are either a single position or two consecutive positions (a split double). An internal exit is a degree-three position of the template and keeps its weight. The minimal spanned tree omits the largest open gap of the circle, measuring the mass of vertices strictly between consecutive exits. The gain is that gap minus the smallest open gap. Indeed the maximum spanned tree is obtained by omitting a smallest gap. Both trees extend to spanning trees of the region. Maximizing simultaneously proves that the sum of piece gains fits within the difference between the rank-specific mass bound and the current template mass.

For each short cycle $C$ write $m_*(C)$ for its mass with all visits independently minimized. This may be smaller than its mass in the template. In particular $m_*(C)\ge17$. Any choice of alternative passages in one cycle, including simultaneous increases to the respective maxima, still satisfies the upper bound $3c+h\le63$. Section 4 specifies a necessary capacity test, including the extra units for the doubles.

## 2. Comparing classes

The common path inequality in PRICES.md has the following useful form. For two cycles $C,D$ in different classes sharing a path on exterior edges with ordinary interior regions and metric length $d$,
\[
                    m_*(C)+m_*(D)\ge33+2d.                      \tag{2}
\]
The endpoints here are the actual vertices, including the actual exit of an end region. Indeed use the maximal common path as in PRICES.md. On a branch in $L$ the weight subtracted in the recombination is at least the weight of the common exit, and on an ordinary branch it is its weight. Each entire interior region costs twice its weight. The maximal path estimate therefore implies (2) on every portion of the indicated form. The same reasoning rules out any nonordinary interior region, and limits nonordinary branches to pentagons. These are pentagons of unit lengths.

If two classes meet in a nonpentagonal $L$, they share no exterior edge there by that comparison, so their whole intersection stays in $L$ by connectedness. The common vertex for the component lies in $L$, hence all classes there meet only in $L$. Use one reduced price per class in that $L$ and full prices everywhere else, with the table of PRICES.md and V.md. The local packing test of PRICES.md permits these payments.

In any other component the shared vertices are ordinary or in pentagons. A pentagon is contested only by its positive-price users, since each positive piece occupies at least three of its five vertices and thus these users necessarily meet. A branching piece is also a positive piece. The budget of one pentagon can pay 290 once. Take the region of a common vertex as the centre. A central pentagon pays zero throughout. At an ordinary centre assign its entire budget to a claimant minimizing $m_*$ of a class cycle through it.

For each other contested ordinary or positive pentagon region use the common path from the centre, trimming off both end regions as in V.md. More explicitly, keep the portion from the last vertex of the centre to the first vertex in the contested region. For many claimants this portion is the same in every class. For ordinary vertices this follows by uniqueness of paths of length at most four from the common vertex. For a contested pentagon its region in $J$ is a path of length four, so two such routes of length at most four to first entry could differ only by giving a cycle of length at most twelve. The same bound prevents leaving and returning to a central pentagon. Each pair of claimants has such a common route by the diameter bound on intersections. It lies on class short cycles in both classes. Indeed a path in a class of metric length at most four belongs to a short cycle by applying the two-edge property at its ends and girth. The shorter connection of its endpoints on that cycle has length at most $10.5$ and must coincide with the path. The interior regions after trimming must be ordinary by (2) and PRICES.md.

Let $P$ denote this trimmed path. The comparison at $P$ awards the payment to a claimant with smallest $m_*$ over short cycles of that class containing $P$. Ties are resolved arbitrarily. Use this comparison for a contested ordinary unit or a positive pentagon.

**Noncentral ordinary doubles.** An uncontested one pays 1716 to the only user. For a contested one give 858 by the comparison at $P$. Give 429 for each of the two possible continuations by one edge away from the centre, comparing the minima for the extended path among classes using it. A missing continuation pays nothing. Every class using the continuation does contain a short cycle through this extended path. Apply the two-edge property as before, now with length at most $4+2=6$, and use $6+10.5<17$. This rule pays at most 1716.

Only the shared ordinary vertices and pentagons need these rules. With one class and no sharing the ordinary losses below can still be imposed at a template vertex for a lower bound.

## 3. Loss tests inside one template

In the template a path between the centre and another region survives every tree change since its interior regions are ordinary. Splitting a double inside this path replaces it by two consecutive unit positions without changing the length between the original ends. If either actual end is a split double, use its position nearest the path as the template end, shortening the length by $1/2$ for that end. Endpoints of a central pentagon or central split double may be any position of the corresponding piece. Test the union over these positions. At an ordinary unsplit centre use its one template position.

For template positions $i,j$ at metric distance $d\le4$, put $u(i,j)$ equal to the smallest template mass of a short cycle containing both. Any such cycle contains that path by girth as before. Its mass bounds its own $m_*$ from above. Thus a losing comparison gives
\[
                        u(i,j)\ge17+\max(1,\lfloor d\rfloor) .    \tag{3}
\]
For $d>0$ this is (2) and integrality. For $d=0$ use that the two chosen cycles at an ordinary centre share an edge by subcubicity. The same test is valid at a contested pentagon using the entry exit as $j$.

Use (3) to mark potential losses on pentagons and ordinary degree-two positions. A pentagon piece touching any such mark may lose its whole payment. The following refinements are used only at ordinary positions.

### A branch in the class

Let $j$ be an ordinary position with degree three in the template. Write $w_j$ for its weight. Suppose first $i\ne j$. In the comparison at $P$ a winner cycle for another class extends $P$ by some next edge at $j$. All three incidences are present in the losing class, so the same extension exists there. Call its next template vertex $x$. The losing class has a short cycle containing this extension by the two-edge argument. Every short cycle in its template containing $i,j,x$ contains the extended path by girth. Write $u(i,j,x)$ for their minimum mass.

The loss of the comparison at $P$ then implies
\[
                     2u(i,j,x)\ge35+2d+[w_j=2].                 \tag{4}
\]
Indeed the extended path adds at least $(w_j+1)/2$ in the actual common path. In (2) the winner's minimum at $P$ is no greater than the losing class minimum at $P$, which is at most $u(i,j,x)$. The same inequality (4) holds for the loss of the 429 comparison on the specified extension, now using the two minima for the extension itself. The new last vertex can be an exit of a region. Only the terminal edge into it was added, and $j$ is ordinary. The interior regions thus remain ordinary throughout. In particular the extension comparison needs no constancy of a tree inside the new final region.

For an ordinary unit require (3) and (4) for some $x$ away from $i$. For an ordinary double of degree three, allow the loss of its **entire** payment if (4) holds for some $x$, even when (3) fails. This covers a loss on any part of its payment.

If $i=j$ is the ordinary centre of degree three in the template, a winning cycle of a competitor uses two of its incident edges. With their other template ends $x,y$, the loser must satisfy (3) and
\[
                u(j,j)+u(x,j,y)\ge37+2[w_j=2].                \tag{5}
\]
Here the common portion has two edges of total length at least $w_j+1$. The competing winner was chosen by the minimum through $j$ alone. In (2) bound the winner by $u(j,j)$ and the losing cycle by $u(x,j,y)$. If the shared path of either comparison would have length greater than four it cannot occur, and testing its numerical inequality only increases the allowed losses.

### A split ordinary double

A central split double can always be given zero unless the shortest template cycle through it has mass 17. In that case the centre comparison cannot be lost by (3), and we give 1716.

For a noncentral split double mark its two template positions using (3). Also record a possible contest at a position $j$ if for some centre position $i$
\[
              1\le d\le4,\qquad u(i,j)\ge14+2d .                 \tag{6}
\]
In a real contest take the nearer position as $j$. The true trimmed path is longer by at least $1/2$. Another claimant's minimizing cycle has $m_*\le20$ since it includes the same double. Formula (2) gives (6).

If neither a mark nor a possible contest occurs, pay 1716. If a possible contest occurs but no mark, pay 1287. If exactly one position is marked, pay 429. With two marks pay zero. To justify these amounts, loss at $P$ requires a mark at the nearer position. Loss on the one continuation present in this class requires marks at both positions. Indeed every short class cycle using the nearer position also traverses the whole double and uses that same continuation, by degree two. If the comparison on the extension is lost, the true shared path extends at least $1.5$ farther than the true path to the double, the latter already at least $1/2$ longer than the path to its nearer template position. This forces (3) at both positions by (2), and both are within distance four of the centre by the intersection bound. These observations account for all ordinary double positions in the class.

## 4. Template verification

The program mass16.py implements these loss tests and the full and reduced prices. It enumerates disjoint decorations of each template with the following restrictions.

* A two-exit piece uses two to eleven consecutive positions of degree two, giving its mass $m$. Use all ordinary types in V.md, and the additional types of PRICES.md. All short cycles touching such a piece contain it in full. Ordinary split doubles are included separately at two positions.
* A branching piece on a circle of mass $s$ is a path with end sites of lengths one or two, and with internal exit sites precisely at the degree-three template positions. All sites are single actual vertices. Ends of length two use two unit positions in the template. For the pentagon all sites are unit. For $s=9$ there are three sites of equal lengths and for $s=10$ three with at most one double. The two possible passage masses for sites of weights $a,b$ sum to $s+a+b$. Check each pair against the eligible types, allow the omitted open gap to be any largest one, and require every short cycle touching this piece to use a single subpath between two sites. Switching to the other passage must leave mass at least 17.
* The total gain of the pieces must fit the class mass bound in §1.
* For a template cycle of mass $c$ with $h$ visible doubles (the unsplit branches), start with capacity $63-3c-h$. A split ordinary double uses one unit on each cycle containing it. For a two-exit piece use $3g$ plus a guaranteed minimum number of doubles in the maximal passage. This minimum is one for $(6,1),(10,1)$ and for the marked-end version of $(6,0)$, and two for $(11,1)$, by the site lists in bridge25_series/double/RESULT.md and its logs. In particular it is the **exit** that is marked for the cheaper $(6,0)$, and the double at that end still occurs in the maximum passage. Count zero for the remaining types. These prices are choices for actual pieces. Allowing the cheaper $(6,0)$ at arbitrary template positions subject to this additional unit of capacity is a relaxation of the decoration test only. For a branching passage, let $d'$ be the mass change to its alternative and $j$ its current number of visible doubles. Require $\max(0,3d'-j)$, which even allows all those current doubles to disappear on switching. These nonnegative requirements sum to at most the capacity, since changes on one cycle can all be made independently. No unit for a visible double is required twice.

For each ordinary-centre or central-piece case, reserve the centre piece if there is one, give the losses of §3, and minimize the remaining payment. For a nonpentagonal contact reserve one reduced piece at zero and compute its required payment. In each recursion take the first remaining template position in a fixed order, and either treat it as ordinary or use a piece beginning at that first position in the order on its vertex set. Include every feasible choice, except that a split-double option costing at least what the two ordinary positions cost may be omitted. This can only free capacity. The checks reverse the search orders and template presentations. The combined audit compares the payments on both labelled template lists, tests all required reduced prices and checks the rank-one control. Use

    for o in 1 -1
    do
        python3 -IB mass16.py "$o" > "mass$o.log"
    done
    python3 -IB auditmass16.py > auditmass16.log

The minima per class without reduced components are

|rank|ordinary centre|central piece|
|---|---:|---:|
|1|4314|4024|
|2|8175|8314|
|3|12326|12894|
|4|20326|21045|
|5|30054|34912|

The maxima needed before paying one reduced piece are

|$(m,g)$|$u=17$|$u=18$|
|---|---:|---:|
|(5,1)|1124|0|
|(6,0)|2260|1124|
|(6,1)|1124|0|
|(9,2)|2272|0|
|(10,1)|2562|846|
|(10,2)|2562|0|
|(10,3)|846|0|
|(11,1)|3420|1704|

No other reduced amount is needed, including at every branching piece. The rank-one controls are two $(3,1)$ pieces, two $(5,1)$ pieces and one ordinary unit on the circle of mass 17. They receive 4314 together or 4024 with a free central pentagon. By PRICES.md all the local payments fit. Summing over classes proves (1).

## 5. Finite mass consequence

After the opening of $U$, open $W$ to a spanning forest and apply WEIGHTEDTAIL.md. Write $B$ for the number of original doubles of degree three. The following bound holds, also for disconnected graphs:
\[
        q(G)\le \left(\frac{429}{2000}+\frac{739}{4224}\right)M
                     +\frac B{12}.
\]
For finite $M$, a sharper upper bound is
\[
 \left\lfloor\frac{429M}{2000}\right\rfloor+
 \max_{\sum B_k\le B}\sum_{32\le k<M,\ k\ {\rm dyadic}}
         \left(1+\left\lfloor\frac{M-k-1+B_k}{\lambda_k}\right\rfloor\right),
 \qquad \lambda_k=\left\lfloor\frac{2k+2-\lfloor4k/3\rfloor}{2}\right\rfloor .
\]
Here the $B_k$ are nonnegative integers. Indeed at the final deletion of any nonempty scale all remaining support of that scale disappears, releasing at least $k+1$ previously uncharged units of mass. Each earlier deletion can use one lifetime bonus from a degree-three double as described in WEIGHTEDTAIL.md. Empty scales only enlarge the bound when included.
