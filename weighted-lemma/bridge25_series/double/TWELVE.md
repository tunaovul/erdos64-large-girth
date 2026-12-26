# Weighted cycles and at most twelve sevens and eights, 25 December 2026

**Proof with finite checks, refereed by a fresh Astra run only (astra64_ref_mass25, 25 December 2026).** In Lemma 7.3 assume no highs and no vertices of weight one. Let N be the number of threes, h the combined number of sevens and eights, and x the number of fifteens. Then

    h+2x ≤ 12

is impossible, for every D. The proof also yields necessary inequalities without any bound on these counts, including an inequality for unit vertices and highs in §6. The unrestricted 3/15 case has a separate proof in ../all15/RESULT.md.

The inputs to the calculation are RESULT.md and PRICES.md here, bridge25_light/W16.md, MASS16.md and WEIGHTEDTAIL.md, and the geometry in bridge25_light/TAIL.md, bridge25_series/joint/V.md and astra64_close_V/round1/WINDOW.md. Paths starting with bridge25 or astra64 are relative to context/Erdos64. We call the number of independent cycles the rank, using the cycle space over the binary field.

The [referee report](../../astra64_ref_mass25/REVIEW.md) verifies the repairs to the circle-distance test in PRICES.md and the rank-three comparison in §3. The revised cells.py checks the stronger rank-three assertion of §5 directly. The referee also supplied the additional controls for MASS16.md.

## 1. Metric and ranks

Give threes length one and sevens and eights length two. Replace each cubic fifteen by a three-vertex path of unit lengths, endpoints on the exceptional pair of links and middle on the third. At a port fifteen take such a path with just the two end links, shortening to two vertices on the f ports with active lower endpoint four. Use the word mass for the sum of vertex lengths. An edge has length half the sum of its endpoint lengths. Thus a cycle has length equal to its mass. Expansion preserves rank. The new graph is simple and subcubic. Put

    M=N+2h+3x−f,      E=b−15(D−2)>0.

On every cycle of mass c using j doubles (vertices of length two), projection gives a simple cycle with lower endpoint at most 2c and upper endpoint at least 3c+j. Because H has minimum weight three and the upper sum on a cycle is at least nine, (H1) yields

    k<c,    3c+j<4k     for some dyadic k≥4.                  (1)

No cycle in the first two bands, of mass 5,9,10, can use any vertex replacing a fifteen. That replacement alone increases the actual upper bound over 3c by at least six, impossible in either band.

Write U for the support of the first two bands, and open each component to a spanning tree to obtain J. In J let W be the support of the cycles of masses 17 to 21 and open its components to trees too. Put A=q(U), B=q(W), T equal to the remaining rank. The total rank is q=A+B+T. By the degree sum and (H2), with i counting eights,

    30q = 12N+8h−i+E > 12M−17h−36x+12f.                     (2)

By MASS16.md and WEIGHTEDTAIL.md,

    A+B ≤ floor(429M/2000),     T ≤ (739/4224)M + h/12.        (3)

Thus (2) requires

    (2/5−429/2000−739/4224)M < (17h+36x−12f)/30 + h/12.

The coefficient is 5569/528000. With h+2x≤12 this forces M<900, since the right side is at most 12(17/30+1/12). The case h=x=0 is already impossible. Also M≥17+h+2x−f by (H2).

## 2. Terminal improvements

For dyadic k≥32 let d(k)=floor((2k+2−floor(4k/3))/2). As in WEIGHTEDTAIL, a deletion in band k costs at least d(k) internal mass, possibly counting one extra unit at a cubic double which is available in this way only once across all bands. At the last deletion of any nonempty band count the entire remaining support of that band, which costs at least k+1 ordinary mass including both units of any doubles. Therefore

    T ≤ floor(h/12 + Σ_{32≤k<M dyadic} (1+(M−k−1)/d(k))).      (4)

There are also lower bounds 33,48,62 for M when T is at least 1,2,3 respectively. Indeed in the remaining graph take a support of rank exactly the required integer, deleting nonbridges then all bridges and isolated vertices. Two disjoint cycles already require mass 66. Otherwise in rank two the support is a theta. Its total edge length is at least 3·33/2 and its mass is at least that total less two for the two branch points. In rank three the suppressed kernel has four cubic vertices, no loop by bridgelessness and no parallel pair since such a pair would leave a disjoint cycle on the other two vertices. Thus it is a complete graph on four vertices. The four triangles give total edge length at least 66. Subtract at most four at the branch vertices.

If T>0 and M≤42 then B≤2, with B=0 when M<40. To see this, in J take a shortest cycle C whose edge vector is outside the space supported on W. This exists by rank and has mass at least 33. Any exterior ear with ends on C has length at least 17/2 in the edge metric. Otherwise both arcs between its ends are longer than the ear by girth 17. The two shorter cycles would sum to C, a contradiction.

The exterior to C is a forest since M−33≤9. Regard each attachment to C as a leaf, including the boundary edges but no edges of C. Leaves on C are distinct by subcubicity. A tree with l≥2 attachments costs at least

    17l/4 − l − (l−2) = 9l/4+2

mass off C. Indeed go around a planar embedding of the minimal tree on these l leaves, counting every edge twice in the l successive leaf-to-leaf walks, each of length at least 17/2. The l leaves and l−2 branch points account for at most l+(l−2) more edge length than the interior mass. The minimum cost of any such tree rounds up to seven, so at most one exists, and l≤3. The total rank of J is one plus the sum of l−1 over these trees. This proves both restrictions.

## 3. Small W

For M≤35 the rank B is at most three. A positive B of one, two or three needs at least 17,24,33 units of mass in W respectively. Moreover if B=2 in more than one class it needs at least 28, and if B=3 in more than one class it needs at least 35.

Here are details using the weighted classes of W16. The 260 templates have minima 17,24,33,41,50 in ranks one to five, by cells.py. Start with a class of largest rank. Disjoint classes add their whole mass. For two meeting classes the intersection tree has diameter at most four. A rank-one class added second loses at most six, since such an intersection is a path. A further rank-one class loses at most ten, since all common paths in that circle lie in the radius-four ball of the common vertex, an arc of length at most eight with possible endpoint correction at most two. This is also valid when classes in different components are considered. For two rank-two classes the loss at their intersection is at most eight. A rank-two class is a theta with all three cycles short, since the class contains adjacent distinct cycles. All its arms have length at least (17+17−21)/2. Thus a diameter-four subtree contains at most one branch vertex. A three-leaf tree of diameter four has edge length at most six by summing the three distances. Its mass exceeds that length by at most 3−1/2, hence is at most eight by integrality. If a class of rank three occurs alongside any other class, choose one short cycle of the other class. Its intersection with the first class is empty or a path, allowing a single vertex. Indeed the tree path between any two common vertices has length at most four and agrees by girth with the shorter circle arc of length at most 10.5. The common mass is at most six, so the union has mass at least 33+17−6=44. These bounds give the assertions, including the lower bound 40 for two rank-two classes.

## 4. Counting first components

For each split type of U in RESULT.md, retain a tuple (rank, mass, maximum possible number of doubles, guaranteed mass unavailable to W). The last number is the mass when there is no eligible pair, zero otherwise. For the third number count its double branch points and then a matching on consecutive degree-two vertices. Merging a pair turns it into one double, preserving mass and using one unit of slack in (1) on every small cycle containing it. Use the maximum number of merges consistent with all such small-cycle tests. These are necessary conditions even if some assignments cannot occur. The two programs in block.py enumerate by the first selected edge and by a decision at a vertex, respectively.

For fixed A choose a multiset of these tuples with total rank A. For each tuple allow any number of actual doubles from zero to its maximum. Require a total of at most h doubles, total mass at most M−3x+f and at most N single vertices (mass minus twice the doubles). These restrictions follow since U uses no replacement of a fifteen. The total guaranteed unavailable mass plus the lower bound on the mass of W must be at most M.

Use (2)–(4) and §2 with h+2x from 1 through 12. Before assigning A and B, the only survivors have T=0 with M≤35 or T=1 with M≤42. This is checked in both orders. Use §§2–3 to bound B, and then check the multisets just described. The 23 surviving tuples with multisets have T=0. They are all of two kinds.

* B=2, M≤29 and at least two circles of mass nine with four doubles each.
* B=3, M≤34. There is at least one circle of mass nine with four doubles.

## 5. The final positions on mass-nine circles

A mass-nine circle with four doubles has just five positions. No pair of adjacent positions is eligible. The difference of the two arc masses at such a pair is at least 9−2−2=5. Thus every passage uses at least three positions, and a clique of eligible exits has size at most two. The single visit and two-edge properties in RESULT.md and W16 show that any class using this region takes only a two-exit path. If two classes use it, they meet inside this region because there are just five positions. Their common tree is confined to this region by the exterior comparison in PRICES.md. Hence two classes can share at most one such region.

On a region used by only one class choose its tree to minimize the path mass. This path costs at most floor((9+2+2)/2)=6, so at least three mass units are absent from W. An unused region also loses at least three. The choices are simultaneous by the single-visit correspondence in MASS16, preserving the list of classes and their ranks.

At B=2 a single class therefore has mass at most 29−6=23, and two classes have total union mass at most 29−3=26. These are below 24 and 28. At B=3 the bound M≤34 forces just one class by §3, and its mass is at most 34−3=31, below 33. This is the desired exclusion.

## 6. A general necessary condition and checks

Allow u unit vertices including highs of total degree excess X over three. Define M,h,x,N,f on the graph after deleting these u vertices, keeping f from the original ports. For any fifteen with fewer surviving links use its original expansion and leave unused slots vacant. Let p be the number of unit ports, e the number of edges internal to the unit vertices and c the number of components left. The original rank drops by 2u+X−p−e+1−c when the units are removed. Applying the upper estimates to what remains gives

    (2/5−429/2000−739/4224)M + E/30 + p+e+c−1
                  ≤ (17h+36x−12f+46u+15X)/30 + h/12.

Use the separate floors and the terminal bound (4) for a stronger test. This inequality is not an exclusion for arbitrary u.

To reproduce from this directory after the component and weighted template generations, with assertions enabled, run

    for i in 1 -1
    do
        python3 -IB block.py "$i" > "b$i.log"
    done
    for i in 1 -1
    do
        python3 -IB cells.py "$i" > "cells$i.log"
    done

Supply both block logs before the cells runs when starting from scratch. The 185 component tests, including the eligible and ineligible cases, have the same tuple set in both orders. The two cell runs enumerate by M and by original order, use opposite multiset orders and agree on all 23 cases including their structures. Both terminal branches of §5 are reached. For example at M=28, h=11, x=0 the three mass-nine circles with 3,4,4 doubles pass the preliminary tests. The final exclusion needs the geometric test. The independent controls for the weighted class estimates are in the indicated input files.
