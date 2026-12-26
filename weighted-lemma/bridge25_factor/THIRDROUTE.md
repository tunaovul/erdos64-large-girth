# A third upper class gives a low signed cost at every pair of exits

Proposed proof, 25 December 2026. Use the no-unit, no-high setting, and F, U and upper classes of [MIXEDONE](MIXEDONE.md). For one component L of F form a graph on its upper classes by joining two classes when they share an edge outside U. This graph is independent of the region trees by [MASS16](../bridge25_light/MASS16.md) §1.

**Claim.** If that graph is connected and has at least three vertices, contract L to one vertex in the signed comparison S and give every exterior incidence the value −13/2, i.e. y_i=−7. This is valid simultaneously with the preceding single-class and isolated contractions. For S_int one may use −7 throughout. These statements concern the incidence inequalities. A payment calculation is still needed.

Use [TWELVE](../bridge25_series/double/TWELVE.md) §1 to work with mass, retaining the expansion of the fifteens. Choose a spanning tree inside each region of U. The upper support W in L is connected by assumption for **every** such choice. Use [W16](../bridge25_light/W16.md) throughout. In particular the classes all contain a common vertex v, any two edges of one class lie on a short cycle, and short cycles meeting across distinct classes meet in one path of metric length at most four. Here short means mass 17 through 21 after the region openings. A simple cycle in this opened graph with an edge outside U is either short or has length at least 33. This follows from the windows and definition of U.

## 1. Extremal path tests

For two distinct exits i,j from L it suffices to find simple paths in L with minimum lower end a and maximum upper end b satisfying 2a−b≤−14. Only the family of paths exhibited needs to have attainable upper sums connecting its extrema in steps of at most 63. Indeed fix a simple exterior circuit and choose these families independently at all its visits. All its lifts use an edge outside F. The window cannot change by [FREEBLOCKS](FREEBLOCKS.md) §2. This is also sufficient at unchanged visits in the recombinations of [STAR2](STAR2.md).

At an exit lying in W take its point at the centre of its mass along the unique active internal turn. At a fifteen this can be the midpoint of an edge between the two internal units of that turn. All interior traversals of an expanded fifteen use either two or three units. A path between two exit points then has a corresponding simple original passage, using the appropriate exterior turns. If two such paths have metric lengths L_0,H_0, respectively, then

    2a−b ≤ 4L_0 − 3H_0 + 1.                                      (1)

In detail an endpoint with active mass w, exterior lower end l for the first passage and upper weight r contributes at most 2l−w/2−r beyond the metric terms. This is at most 1/2 for every row. At a fifteen with active mass three it uses l=4, and with active mass two it uses l≤6. For the interior terms the two paths are independent. Degree-two paths representing the exits can be suppressed for restoration. At a branching fifteen the two internal edges only copy coordinates of incident edges, as in FREEBLOCKS §1. All path and cycle statements can therefore be checked in the expanded metric, restoring on the original graph with the original upper sums.

Throughout we use the restoration criterion of FREEBLOCKS §2. The subgraph of two short cycles sharing one path is a theta, and its two short generators satisfy the criterion. For three selected cycles of distinct classes through v, the union of the first two has rank two. The third meets it in a union of two paths on the third cycle, both containing v, of combined length at most eight. Their union is a proper tree, so adding the third cycle increases rank by one. Each selected cycle has a private edge, and these three cycles form a basis of their union. This does not bound the ranks of the full classes. In §3 their possible patterns of edge coordinates are listed explicitly. In either case any independent family of coordinates contains a coordinate isolated on one of the three short generators.

## 2. Both exits on one short cycle

Suppose i,j are on the same short cycle C of length c. First suppose C meets a short cycle D of a different class. Write z for its length and d for the length of their common path P. We have

    d≤4,    c+z−2d≥33.

If i,j are both off P, let s be the distance along the exclusive C arm between them. One may use L_0=min(s,c−s) and H_0≥33−s, going the other way on C with P replaced by the exclusive D arm. Thus 4L_0−3H_0≤7c/2−99≤−25.5. If exactly one point is on P, two paths using the exclusive arm of D have total length c+2z−2d≥50. Take H_0≥25 and L_0≤c/2. If both are on P take L_0≤4 and H_0≥c−4. These bounds suffice by (1).

Now suppose C misses all short cycles of other classes. Take a short cycle D of another class through v. Its intersection with the class X of C is a nontrivial path P. Indeed it shares at least one edge at v by subcubicity, and any two common vertices have a connecting path of length at most four in the class intersection tree. The shorter arc of D between them coincides with that path by girth. The exclusive arc of D has length at least 13.

Join the two ends of P to C by disjoint paths in X, using 2-connectivity. This connectivity follows from the two-edge property. Stop both paths on first reaching C and keep each only from its last vertex on P. Join those two vertices by the arc of D containing the exclusive arc. This gives a simple ear Q of C. Neither closure with C can be short. Indeed it would share the exclusive arc of length at least 13 with D, hence belong to D's class, contradicting the assumption on C. Thus Q has length at least 33−c/2. There is a simple passage between i,j using Q, via disjoint parts of C from the points to the two ends of Q. Use H_0≥33−c/2 and L_0≤c/2 in (1). For restoration change the D arc once to the complementary subpath of P. This is still simple by the trimming of the connecting paths, and changes the upper cost by at most 63. The resulting path belongs to X. Apply FREEBLOCKS §2 inside this one class, by the checked restoration property of its W16 template.

Consequently §2 applies whenever two exit points lie in one upper class, by its two-edge property.

## 3. Three short cycles through v

Suppose no short cycle contains both i,j. Choose short cycles C,D in distinct classes containing v and i, respectively v and j, then a short cycle E through v of a third class. Write c,d,e for their lengths. The pairwise common parts are paths of length at most four through v, with no additional intersections. Thus none of these paths can wrap around any one circle. Two patterns are possible.

* With a common edge the three-way common path Q has positive length q. The same lone cycle departs from the other two at both ends of Q by [HIERARCHY](HIERARCHY.md), first section, using the same metric rescaled by 16. Two cycles then share the longer path P, of length h=q+α+β with extensions α,β>0 at the two ends. The third meets each just on Q. The only coordinate types are the three singletons, the closer pair and the triple. An independent set missing the restoration criterion would have to include the triple and the closer pair together with the complementary singleton, which are dependent.
* With no common edge the three cycles have distinct turns at v and the pairwise intersections are the three spokes, with the remaining three arms making a triangle. The coordinates are the three singletons and three pairs. An independent set failing the criterion would have to contain all three pairs, which are dependent.

First let i,j be exclusive to C,D respectively among the three cycles. Via v one has L_0≤(c+d)/2, erasing any common pieces. We claim two further simple routes have average length at least (c+d)/2+12.

1. If C,D are the closer pair, take the two routes from opposite ends of their exclusive arms through P, replacing Q by the exclusive arc of E. Their average is (c+d)/2+e−2q. Here e−2q≥33−c≥12.
2. If C,E are the closer pair, leave i along either part of the exclusive C arm to an end of P, follow the entire exclusive E arm to the other end, use the extension there to Q, and take the corresponding part of the exclusive D arm to j. These two routes average (c+d)/2+e−h−q, with e−h−q≥e−2h≥33−c≥12. Interchanging C,D treats the other closer pair.
3. For the three-spoke pattern let u,w be the spoke lengths shared by E with C,D. The third exclusive arm has length e−u−w≥33−(c+d)/2≥12, by adding the two long pair inequalities. Take both opposite routes through that arm. More explicitly one leaves the C arm at the end on the C,D spoke, goes via v and the C,E spoke, follows the E arm and joins the D arm there. The other leaves the C arm on the C,E spoke, traverses the E arm, then reaches the D arm on the C,D spoke via v. Their average is (c+d)/2+e−u−w.

Thus 4L_0−3H_0≤(c+d)/2−36≤−15. By (1) this suffices.

It remains possible that one point also lies in E. Both cannot since §2 would apply. Say i is on E. In the common-edge pattern C,E must be the closer pair and i lies on one extension at distance f from Q. Use L_0≤f+d/2. Go away from Q on this extension, follow the exclusive C arm, and take the other extension back to Q. From there use the longer arc of D to j. This gives H_0≥c−q−f+d/2, hence

    4L_0−3H_0 ≤ 7f+d/2−3(c−q)
                ≤ 7(h−q)+10.5−3(12+2h−q) ≤ −21.5.

In the three-spoke pattern let f be the distance from i to v. Use L_0≤f+d/2. Starting away from v, take the exclusive C or E arm and at its other end follow the two remaining spokes via v to reach the opposite end of the exclusive D arm. Follow that arm to j. These paths average (c+d+e)/2−f. Since c+e≥33+2f,

    4L_0−3H_0 ≤ 7f+d/2−3(c+e)/2 ≤ 4f+10.5−49.5 ≤ −23.

This finishes all pairs lying on W, including when different choices of region trees are made for different pairs.

## 4. Exits inside lower regions

Any region R can be used by an upper cycle, by definition of L. Each region has mass at most 19 by the [terminal cutoff](MIXEDONE.md). For a single exit in R, fix a pair of terminals used together by one upper cycle and choose a path in R connecting them through this exit, by 2-connectivity. Include the path in a spanning tree. The short cycle is preserved by MASS16 §1. Thus for exits in distinct regions, or one inside R and the other ordinary, we may use §§2–3. Our connectivity hypothesis holds regardless of the trees chosen.

Suppose both exits are inside R. For any two used terminals x,z joined by one upper cycle, its exterior path outside R is available. By 2-connectivity there are two disjoint paths from the set {i,j} to {x,z}. We do not prescribe the matching. Either matching suffices whenever it is realized. Appending them gives a simple passage. A short internal i,j path has mass at most 11 by double/RESULT. We will obtain an exterior x,z path of **internal** mass at least 22, except when R is a pentagon.

If R is a pentagon, an internal i,j path has mass at most three. An upper cycle has at least 14 units of mass outside it after minimizing its passage in the pentagon. These suffice directly. Restoration uses the subgraph of R and the exterior terminal path by MIXEDONE §2.

For a nonpentagonal R all exterior edges at R used by upper cycles belong to just one class X. Indeed two classes using the same exterior edge there would contradict the exclusion of a nonpentagonal branch or interior region by MASS16 §2. If their terminals are disjoint, one can arrange two of their passages to meet in a region tree. To see this join their two terminal pairs crosswise by disjoint paths in R by 2-connectivity. Connect the paths by a shortest link between them and extend to a spanning tree. The two own-pair paths then use this link. In that choice the two classes meet only inside R, so the common vertex for all classes lies in R. A shared exterior edge anywhere between any two classes would then require a common route out of R at a shared exit, again impossible. This contradicts the connectivity hypothesis.

Fix region trees and a short cycle D through v in another class. Its intersection with X is a single path P as in §2, disjoint from R. Indeed D avoids R since no other class has exterior edges there. Contract the part of X inside R to a vertex z_0. This graph is 2-connected since every two exterior edges still share a simple projected short cycle by single visits. Take disjoint paths from the two ends of P to z_0, sharing only z_0. Truncate each from its last vertex on P. After uncontracting they end at distinct terminals x,z of R. As in §2 join their P ends by the D arc containing its full exclusive arc of length at least 13. This gives a simple exterior path between x,z.

Close it by a path inside R of mass at most 11 and extend that path to a region tree. No such closure is short, since it shares the full exclusive arc with D, forcing it into that other class and hence forcing a visit by another class to R. Thus the exterior path has internal mass at least 33−11=22. Its upper contribution is at least 66, whereas twice the short internal lower sum is at most 44. This proves the desired bound. For restoration change the D arc back to the direct P segment, now in X, then use MIXEDONE §2 on X with its region attachments. All the paths in this last comparison need only lie in the subgraph of that class and its regions.

Each pair therefore has a sufficient family of simple passages, with the required step bound. This proves the incidence claim.
