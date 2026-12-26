# COMPUTED — The 16 band costs strictly more than eight vertices per rank

Let G be simple subcubic with girth at least 17 and all cycle orders allowed in V. A short cycle has order 17 through 21. In each nonempty component U of their union,
$$|V(U)|\ge 8q(U)+1.$$
In particular opening every such component down to a spanning tree costs less than a rank unit per eight vertices of support, at arbitrary order. The only finite search below concerns one class of short cycles, even if U has many classes.

## PROVED — A relation on short cycles

Call distinct short cycles adjacent if their binary sum (symmetric difference) is short. Use classes given by connectedness under adjacency. A nonempty even edge set of size below 33 is short since it decomposes into cycles. We use two facts.

1. If A and C are adjacent to B and come from different triangles of the form {A,B,A+B}, {C,B,C+B}, then C is adjacent to A or A+B.
2. Any two edges in the support of one class lie on a short cycle of the class.

Indeed, put b=|B|. Both A and C have at most floor((42−b)/2) edges off B by adding their lengths to those of their partners. Thus the two nonzero sums A+C and A+B+C have total size at most b+4 floor((42−b)/2), below 66 unless b=18. At b=18 equality would require both A,C to have 12 off B and both to have nine on B. Their sum then has even size, so the two sizes cannot both be 33. This proves 1. For 2 take a shortest adjacency chain between the edges. In the first two members A,B the initial edge must belong to A outside B, so also to A+B. If a third member C exists, 1 shortens the chain (the same triangle is immediate). For two members A,B the final edge is in B outside A, so A+B suffices.

Two short cycles in different classes that meet share just one path, of length at most four. Indeed, meeting implies a shared edge by subcubicity. With two or more excursions of one cycle off the other, some excursion has length at most ten. Its two closures have length at most 30 and hence are short. They are adjacent to the other cycle. That excursion has length at least seven since the shorter closing arc has length at most ten. Either closure shares at least seven edges with the first cycle, making its sum with that cycle zero or short. This contradicts different classes. A single excursion gives one common path, and its length is at most four by the lower bound 33 for the sum. In general this bound is floor((a+b−33)/2) for cycles of orders a,b.

## PROVED — The class supports share a vertex

Take distinct classes X,Y within U, also denoting their supports by these letters. If they meet, their intersection is a tree of diameter at most four. Every common vertex is on a common edge. For any two common edges, choose a short cycle through the pair in each class, using 2. Their common path is in the intersection and has length at most four. A connected graph of diameter four or less and girth at least 17 is a tree by a breadth first search.

Meeting is transitive here. If X,Z meet Y but are disjoint, choose a cycle B in Y through one contact edge with each, and short cycles A,C in X,Z respectively through those contacts. The two common paths on B are disjoint, so substituting both outside arcs gives a cycle of length at least 33+33−21=45 and below 64. This contradicts V as in DIAMETER.md. Thus all supports pairwise intersect.

They also intersect in triples. Otherwise in Z take a short cycle through a contact edge with X and a contact edge with Y. On it choose a path P of length at most ten from x in X to y in Y with interior outside both, using the shorter connection between the two contact regions. Take a short cycle in X through x and an edge of X∩Y, and one in Y through y and that same edge. Their union is a theta with common path of length h, and x,y internal to the respective exclusive arms. There are four closures of P, choosing which way to leave x and which way to approach y, traversing the common path if needed. Each opposite pair of closures (differing in both choices) has total length at most 2·10+21+21=62. Hence at least one in each opposite pair is short. These two short closures differ in one choice, so their sum is one of the X,Y cycles. This puts P in X or Y, impossible since x,y do not belong to both.

For fixed X the trees X∩Y pairwise meet. From a point of one fixed tree they all lie in the radius-eight ball in G. Their union is a tree, since shortest paths within this union from that point have length at most eight and a cycle of length 17 could only arise from an edge between two vertices at depth eight. In fact every edge of each tree lies on a path of length at most four from its contact with the fixed tree, so at least one endpoint has depth at most seven. The subtree intersection property now gives a vertex v common to all classes (root the tree and take a deepest nearest vertex among the subtrees). For one class take any v. Since all intersections contain v and the radius-four ball there is a tree, adding any class to any nonempty collection gives an intersection which is a tree. In particular
$$ q(U)=\sum_X q(X). $$
Every vertex shared with X lies on a path of length at most four in X from v, and every class sharing it contains that very path.

## PROVED — Generating one class

Fix a longest cycle C in X **among short cycles of the class**, of length c. A tight ear is a path off C with both closures short. Each such closure belongs to X by adjacency. A tight ear of length p between points at clockwise distance d has
$$17-\min(d,c-d)\le p\le\min(d,c-d),\qquad 9\le d\le c-9.$$
Every short cycle meeting C and using edges off C has at most two excursions since each has length at least seven and some edge of C is used. With two excursions each has length at most 13, and each is tight. Indeed if an excursion of length p has a long closure with the longer arc, the shorter arc of length i gives p≥33−c+i and p≥17−i, so p≥15.

For any exit edge at C in X one can choose by 2 a short cycle through that edge and an edge of C more than four steps from the exit vertex. A single excursion on this cycle must also be tight, since the arc used by a nontight one has length at most four by subtracting the two closures. Thus every exit vertex is a tight endpoint.

For two distinct tight ears and arbitrary closing arcs I,J the two sums with off-circle part the symmetric difference of the ears and circle parts I+J and its complement are nonzero and have total size at most 3c. One is short. They cannot both be short, since then the off-circle part has size at most ten. It would have to be a single ear (each off-circle excursion costs at least seven), tight by the two closures. Parity then forces one common endpoint of the original ears, with the other two within three steps of each other by the d bounds. Those cannot be tight endpoints of a single ear. The short sum belongs to X by adjacency, as it is a sum of two short closures. Subtracting lengths gives a circle part of size at most c−17 for this sum. Orient the closing arcs to be close to one fixed arc. They are pairwise close, since 3(c−17)<c. As in WINDOW.md their clockwise starts and ends lie in two arcs each of length at most c−17. Explicitly chosen arcs of lengths at least nine with complements at least nine and differences at most four overlap and do not cover the circle in pairs. Their starts and ends are each pairwise within c−17 and can be unwrapped into two intervals. With the leftmost start at 0, starts x are in [0,c−17], ends y=x+d. Then for any pair the smaller difference has size D=|x−x'|+|y−y'|≤c−17. The open gaps between the start and end intervals have lengths at least 9−(c−17)≥5.

If there is an exit, choose one edge in such a gap. Every edge off C in X is on a short cycle through this chosen edge. A nontight single excursion cannot occur since its arc of length at most four between marked endpoints cannot use that gap. Two tight excursions would have to traverse both gaps by parity (there are two endpoints in each interval), costing at least 14+10>21. Hence X is exactly C and the tight ears. Without exits X=C.

Two ears meet only in a common initial or final segment at a shared endpoint, if at all. A disconnected intersection would require at least 17 edges for a cycle between two pieces plus at least four more edge occurrences, since each of the two ears shares at least one edge at each meeting piece by the degree bound. The total length is at most 20. With four distinct endpoints and a common segment, one can join the two starts and the two ends along their paths to this segment, including the segment in both connections if necessary. The total length is at most 20 while each connection has length at least 13 by girth. Both endpoints cannot be shared by distinct ears, by connected intersection. A shared endpoint forces a positive common length h. For all pairs we therefore test
$$17\le p+p'-2h+D\le c,\qquad 33\le p+p'-2h+c-D\le42.$$
The second upper bound follows also from the sum of the two closures. When the start or end is shared, p+p'+D≤c by the bounds on p, so h≤2. The overlap lengths of three ears sharing an endpoint have two equal smaller values and one larger, by binary branching. This completely describes all identifications. Each new ear adds one rank since the common prefixes and suffixes have length at most two each, less in total than its length, and all interior meetings were described above.

## PROVED — Fractional charge rule

Give every vertex outside the radius-four ball of v in X full credit to X. In the ball count in units of 1/48. For a path of length d≤5 in X, any class containing this path has a short cycle through it. For d≥2 apply 2 to the outermost edges. The shorter connection of its extreme vertices on that cycle has length at most ten, hence agrees with the path by girth. The d=1 case is immediate. Consequently a length-five path is exclusive to one class, as is a path of length d on a class cycle of length ≤11+2d. Indeed 11+2d+21−2d<33.

For a vertex w at depth 1 through 4, start with the common path from w to v. If certified exclusive, assign 48. Otherwise extend the path one edge at a time, halving for each binary choice and counting missing continuations as zero. At any certified exclusive path stop and return 48 before halving. Extend first at the w end for 2,1,0,0 steps for depths 1,2,3,4 respectively, then at the v end until total length five. At v itself start with the three choices of an edge zv into v, averaging over three including vacancies. Then extend once at z followed by extensions at v. In these rules exclusive certification before length five uses only C, the two closures of each tight ear, and short sums of two listed cycles known to be in X. Their membership follows by adjacency. The recursion is a fraction of continuations, so the total credit of any vertex is at most 48. Indeed all classes containing it start with the same path and use the same choice order. Each full continuation has at most one class claiming it by exclusivity of a prefix in that order.

One refinement is used at depth four when the credit would be 24. Give 28 if the starting path is on a certified class cycle of length 20, and 20 otherwise. Two classes each showing a 20-cycle through this path would sum to at most 32, impossible. The other possible credit at this depth is 48, which rules out any sharing. Thus the rule is valid.

## COMPUTED — Local tests

From the workspace root run

    python3 -I work/round2/ears.py 1
    python3 -I work/round2/ears.py -1

Logs c1,c2. The script with checkclass.inc and cost.inc builds the ears just described, reversing the orders of circumferences, placements, lengths and intersections. For each fixed end the shared length with the earlier union is the maximum over earlier ears there. Every intermediate graph is a subgraph and hence has allowed cycles. The forward test takes binary sums of a cycle basis, testing the new coordinate at each stage. A forbidden size below 50 other than in 33–42 cannot be a disconnected even set, since two short cycles total at most 42 and one short and one long total at least 50. At larger forbidden sizes connectivity is tested. The reverse test directly enumerates simple cycles. No order beyond 85 occurs in the accepted graphs. The controls are the 8,9,9 theta and the rejected 7,9,9 theta. For each surviving class every choice of v is tested. The minima in units of 1/48 are

|rank|minimum|needed for 8 per rank|
|---:|---:|---:|
|2|932|768|
|3|1222|1152|
|4|1538|1536|
|5|1930|1920|

There is no larger rank. At rank one even discarding the whole ball leaves at least eight vertices and v receives positive credit. Summing proves the stated strict inequality, with integer rounding per component.
