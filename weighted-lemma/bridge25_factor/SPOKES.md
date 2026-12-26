# Two upper classes meeting only in one lower region

Proposed proof with finite checks, 26 December 2026. Assume no units or highs. Use [DISJOINT](DISJOINT.md), [PAIRANY](PAIRANY.md), [PAIRRINGS](PAIRRINGS.md), [THIRDROUTE](THIRDROUTE.md) and their inputs. The graphs F and U are the upper-sum-below-64 support and its lower part of masses 5,9,10 respectively.

**Claim.** The last kind of component L in DISJOINT can also be paid. There are two upper classes X,Y with distinct sets of terminals in a common region R of U. They have no other contact. Here distinct means disjoint. Neither rank nor the number of private lower regions is restricted.

## 1. Contact data

A pair p of terminals x,z of X in R lies on a short upper cycle, by the two-edge property. Likewise write q for terminals u,v of Y. For two distinct sites of degree two in R use

    d(i,j) = minimum mass of a path in R,
    B(i,j) = maximum of 4m−n on such a path,

including both endpoints, where m counts mass and n counts vertices. For p let m=d(x,z), s=B(x,z)−3m. Use m',s' for q. The exterior portion of the cycle through p, with all of R omitted, has minimum mass a when allowing all short cycles through that pair and all choices of private region passages. Write b for the corresponding minimum for q. By single visits and independent choices as in MASS16,

    17−m ≤ a ≤ floor((63−s)/3)−m,

and similarly for b. In R take two vertex-disjoint paths connecting p to q, allowing either pairing in the minimization. At least one pairing is available by 2-connectivity. Write c for the minimum combined mass. Then

    a+b+c ≥ 33.                                                   (1)

Indeed the two minimized exterior paths are disjoint, so this follows by the cross closure of DISJOINT §3, also for a pentagon. The closure extends to a region tree and is the sum of generators of distinct classes. It is a simple cycle which cannot be short.

Define

    K = 8 max d(i,j) − max(B(x,u)+B(z,v), B(x,v)+B(z,u)),
    δ(p,q) = max(−12,ceil(K/2)),

where i ranges over p and j over q. The maximum of the two B sums is used for two separate upper passages. They need not be vertex-disjoint.

Use all the decorated two-terminal data of MIXEDCIRCLE with the first terminal pair p. Keep only masses 5,9,10,11 as in DISJOINT. Choose any other disjoint pair q of degree-two vertices, keeping s'≤12. This covers every actual placement since the first pair and graph are marked up to isomorphism and the second pair is then free. On these 774 choices, spokes_actual.py verifies all the following bounds.

| m | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| minimum allowed s | 9 | 3 | 9 | 3 | 0 |
| upper bound on δ | −1 | −1 | −1 | −4 | −6 |

All m,m' occur within this range. The largest d between any two degree-two vertices of any retained region is six.

## 2. Exterior incidences

For a private exit i outside R in X take a short cycle through its piece and one chosen terminal link at R. Let p be the resulting terminal pair. As in PAIRANY there are two directions, here going from i towards x,z and stopping **before** those terminals. Include i with its exterior turn. Write l,r for upper estimates of twice the minimum lower ends and S for a lower estimate on the sum of the two maximum upper ends. Use the ordinary and two-link endpoint calculations of PAIRANY §§2–3. One switch of the upper route in either direction is permitted using a short or marked cycle disjoint from R. The intersection must be the single replaced segment as in PAIRANY. Since the two classes are disjoint outside R, no additional avoidance set is needed.

Choose an integer t_X at least δ(p,q) for all possible contacts of X with Y. Put

    2T_i = 2 min(l,r) − S + t_X.

Use y=max(−11,ceil(T_i−1/2)), z=max(−11,ceil(T_i)), as in PAIRANY. In a circle use t_X equal to the maximum of δ(p,q) over the other side's choices q. In a noncircular class with exactly two terminals use the upper bound on δ from the table. With at least three terminals take t_X=−1. Use the same rules for Y. Exits in R take y=z=−5.

These incidences are valid as follows.

* For an exit on each exterior choose the cheaper direction on each side independently. Joining through R adds at most 4 max d to the doubled lower estimate. On the upper side use the two joins giving the larger sum of the B values in K. The larger upper cost is at least half this sum plus half the two exterior S values. The resulting bound on twice the lower minimum less the upper maximum is at most the sum of the two T values, since (t_X+t_Y)/2≥K/2.
* For two exits on one exterior use the same bound −22 as in PAIRANY §2. If their cycle C uses R, make its passage and a Y passage meet by choosing the tree of R as in DISJOINT §1. If C avoids R, make the two classes meet using any cycle of X through R. These choices are independent of choices at the two private exits. For two exits inside one other region the argument of THIRDROUTE §4 applies, with the other class avoiding that private region.
* Suppose one exit lies in R and one in X outside R. Direct connections from the exit in R to x or z give an extra doubled lower cost of at most 24. There is also a path to either such terminal through the exterior of Y. Join the two specified sites in R to the two terminals of Y by two disjoint paths in an available pairing, appending the exterior of Y. This gives an upper cost at least 3(11+4)=45 because b≥11 and the four sites are distinct. Thus the pair demand is at most min(l,r)−S/2−21. This is covered by T_i−5 because t_X≥−12. For two exits inside R the same calculation with either class gives at most −21 directly.

For the step bound on upper sums, fix the selected short exterior portions of X and Y. In a fixed tree of R their closures are short. The two exterior portions together with the tree give a graph of rank two, with the two short closures as independent generators. These satisfy the restoration criterion of FREEBLOCKS §2, since two independent binary columns differ on some generator and a single nonzero column occurs on some generator. This argument includes paths ending inside R. Every selected simple internal connection or pair of disjoint connections in R extends to some spanning tree. Tree exchanges vary the minimum by at most 63 as in MIXEDONE §2. Private two-link choices use the same reasoning, with a reference terminal path through the exit where needed. Upper switches on an exterior can be taken one at a time, returning to the original route along one generator, by PAIRANY §3. The separate same-class comparisons use the step bound of THIRDROUTE. This proves the incidence claim.

## 3. Openings and prices

Write r_X,r_Y for the upper ranks. With the trees of U chosen, the two classes meet only inside the tree of R or are linked by a path there. Their intersections with each region tree are the spanned subtrees of their terminals. Thus q(L) is the sum of the region ranks and the two upper ranks. In the actual openings choose the tree of R so two upper cycles meet in a nonempty path, by DISJOINT §1. Delete a common edge on it. This reduces the number of further required deletions to at most r_X−1 and r_Y−1. In each class, the additional private string discount of PAIRANY §4 may be taken on any short cycle avoiding R. Indeed it survives this first deletion and the other class has no edge on it. Private region and string discounts are therefore simultaneous.

Use the same baseline, increments, rank charges and boundaries as PAIRANY §4. Price R separately with its baseline less 2100 per region rank. On a circle of mass M with j doubles, at least max(0,3M+2j−31) are sevens, from the upper cap 31. Every exit in R has positive increment, and no run discount is needed there. Let F_R be this net price. Every other piece is charged in just one class. Each class subtracts 2100r−957 for its own rank r and also 2100 per rank of its private regions. Call its resulting value its margin. It is enough to show

    margin(X)+margin(Y)+F_R > 0.                                  (2)

## 4. Upper classes of rank at least two

The following uniform lower bounds on the margin hold.

* With at least three terminals in R the bound is 339.
* With two terminals the bound is 339 except when m≥5, s<6 and a≤12, when it is −712.

The program spoke_any.cpp is the PAIRANY cover calculation with the following changes. Use exactly its 393 frames, including the marked circles restored before pricing. The terminal link used for incidence calculations starts at A in R and ends at B outside R.

1. For a two-terminal R reserve a chain of m unmarked degree-two unit positions. Enumerate every such chain, using the terminal of lower index to orient it. Subtract the lower bound on s in the table from every containing short-cycle capacity. Also test six in place of this bound for m≥5 and s≥6. This can only give more room than the actual capacity. The minimum exterior mass a is the minimum mass outside this chain on a short cycle containing its terminal link. Indeed all private branching regions have already been restored, and the remaining two-terminal pieces are represented by their minimum path masses.
2. For three or more terminals, R is a marked circle. Reserve it in full, allowing every one of its exterior links as the initial terminal link. Its weight and rank are charged separately in F_R. The split weights on its circle in the frame are lower bounds for its upper contributions. No extra upper use on this circle is needed.
3. In each case price only positions off the reserved set. For paths along a cycle through the initial link, subtract all its reserved positions from the A direction. The B direction begins at B, with no prefix if B itself lies in the exit piece. Upper switches must avoid the reserved set. Use the incidence formula in §2. The table values suffice irrespective of which cycle at the link is used. The cover, capacity boxes, endpoint minimum and active run calculation are otherwise those of PAIRANY §5. The additional string may be used only on a short cycle missing the reserved set entirely.

Both orders give the following counts after the immediate capacity tests.

| rank | frames | trials | with R marked | lower target |
|---:|---:|---:|---:|---:|
| 2 | 141 | 3025 | 357 | 1036 |
| 3 | 143 | 3307 | 121 | 1304 |
| 4 | 102 | 2707 | 0 | 1235 |
| 5 | 7 | 126 | 0 | 100 |

## 5. Upper circles and the pairing test

For a circle the exterior is an ordered word of ordinary vertices and private two-link regions as in MIXEDCIRCLE. Use exactly the words of mass a with sum of their upper bounds at most 63−3m−s. The initial incidence estimates omit R. Each exterior prefix contributes four times its minimum mass and its upper lower bound. At a two-link endpoint use the same directional data as in PAIRRINGS. At an ordinary double use both lower ends four, upper seven and the cheaper baseline of an eight. These relaxations suffice. The other ordinary prices and the private region recurrence are unchanged. Subtract 1143 for the circle, without an outer string discount. The program spoke_ring.cpp computes the minimum margin for each (a,m,s,t_X) used.

To test (2), form the 330 distinct summaries of §1, allowing both orders of the classes. For the circle column use δ(p,q) as its t_X or t_Y. With two circles this is exact. With a circle and a branching class choose a pair on the branching side maximizing δ and take the minimum exterior mass b for that pair. Inequality (1) then holds, and the branching margin is at least 339. With two noncircular classes choose any pair on each side. The bounds for two-terminal classes in §4 can always be used on a branching class as well because they are at most 339.

Enumerate every a,b satisfying the two exterior bounds and (1). These 393 rows need 130 distinct word queries and 2,330,999 words. The minima of the left side of (2) are 468 with two circles, 302 with one circle and 1 with neither. This proves the claim.

## 6. Reproduction

Use pair_frames and mixed_tiles inputs already generated in this directory.

    clang++ -std=c++17 -O3 spoke_ring.cpp -o spoke_ring_check
    clang++ -std=c++17 -O3 spoke_any.cpp -o spoke_any_check
    for i in 1 -1
    do
        python3 -IB spokes_actual.py "$i" > "spokes_actual$i.log"
        cat "mixed_tiles$i.txt" "spoke_query$i.txt" | ./spoke_ring_check > "spoke_ring$i.log"
        ./spoke_any_check "pair_frames$i.txt" < "mixed_tiles$i.txt" > "spoke_any$i.log"
    done
    python3 -IB spoke_control.py > spoke_control.log

The positive controls use a pure nine and a pentagon as the shared region. The cycle masses are 9,17,20,20,21,33,36 and 5,17,18,18,19,33,34 respectively. The direct passage tests check 528 and 435 unordered pairs including the exits inside R.

Together with the earlier covered components this would exclude every no-unit, no-high instance. The contradiction is exactly the final comparison of PAIRRINGS and THIRDPRICE, with strictly positive combined margin on each new component and the same spanning boundary.
