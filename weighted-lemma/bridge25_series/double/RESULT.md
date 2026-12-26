# Early components with lengths one and two, 25 December 2026

**Computed structural reduction, refereed by a fresh Astra run only (astra64_ref_mass25, 25 December 2026).** Work in any simple subcubic graph with integer vertex lengths one and two. Define the mass c of a path or cycle to include all its vertices. Let h count its double vertices. Require on every cycle

    k < c,    3c + h < 4k,    for some dyadic k ≥ 4.                  (1)

This applies to the high-free case with weights 3,7,8 and 15. Give a three length one and a seven or eight length two. Expand fifteens by the trees of threes in ../fifteen/RESULT.md. Every cycle of this new graph projects simply. Its lower sum downstairs is at most 2c and its upper sum at least 3c+h.

Write U for the union of cycles of mass at most ten. The possible masses are 5,9,10. The next band is 17 to 21. These calculations supply the small components and contact tests needed before bridge25_light/W16.md. They give no bound on the total price needed to cover all the classes.

## Generation

In a component of U retain the lengths of the branch vertices. Split a double vertex of degree two there into two consecutive vertices of length one. The resulting graph still satisfies (1). There are at most 185 isomorphism types of this split representation. This includes 46 with no double branch vertices. To recover actual ends of passages allow either a single position of degree two or a consecutive pair of positions of degree two and unit length. The latter site will represent just one vertex. Disjoint sites are required, with every other double site unmarked for the necessary tests. Every route between distinct sites either uses an unmarked pair completely or avoids it.

Start with the three circles. Before adding a new ear choose two disjoint sites, merge each of the chosen pairs back to a double vertex, and check the pricing-independent condition (1) on all old cycles. Add an ear with b internal unit positions between the sites, b≥0, excluding a duplicate edge. Check (1) for all new cycles by adding b to every old path mass m between these ends. Degree-two new double vertices can be left split. All these steps are necessary along any partial construction of the actual component, since splitting a double only decreases h. Deduplication uses exact isomorphism preserving the length labels. The faster check maintains for each old cycle the slack in (1) and counts the merges on it.

Here is why a search stopping at b≤max(10−min m,3) suffices. If not finished, some further short circle meets the graph already drawn and uses an exterior edge. It shares an edge by subcubicity and has a nonempty set of excursions. For one excursion the closing path gives min m+b≤10. For two or more at least four distinct end vertices are used by subcubicity. Thus one excursion has b≤3. No tested extension with min m+b>10 passes the cycle tests. A chord of a component outside U is also impossible by the maximum minimum mass below.

## Passage tests

For each pair x,y of disjoint possible sites on a component L, check compatibility with the slack on old cycles. Among all paths joining them write m for the minimum mass and g for the difference between maximum and minimum. The maximum m is 11. The maximum step between consecutive distinct masses is eight. Thus changing such a path cannot jump from the 17–21 band to a later band.

Take a cycle C of mass 17 to 21 using edges exterior to L. An excursion has b internal units of mass outside L and gives a cycle with every path in L between its ends. The minimum mass among these cycles is greater than ten by definition of U and at most 11+19=30. Therefore 17≤m+b≤21, and the step test gives g≤4. A pair is called eligible if such a b exists making every cycle allowed by (1), ignoring doubles outside and unmarked doubles inside. Only 13 of the 185 types have eligible pairs.

Every excursion has b≥6. There cannot be three on C since each costs at least eight including its two endpoints. For two excursions, take their four ends and test compatibility of all four marked sites. Add the two outside masses to every possible joint mass of two disjoint paths inside L joining these ends crosswise in either pairing. In an actual double visit at least one of those routings exists by C itself. All must give permitted cycles. Of 104 choices surviving the bound on the sum of the masses including the four sites, none passes. Hence the single-visit condition of bridge25_series/joint/V.md continues to hold. A separate test finds 258 pairs of eligible pairs on four compatible sites admitting disjoint paths for their own pairing. In each the two minima can be attained simultaneously. Unmarked pairs need no further test since the paths do not end on them.

For three used exit sites x,y,z let m(x,y) and g(x,y) refer to the path masses, including the ends. In the branch calculation of V, subtract

    m(x,y)+m(x,z)−m(y,z) = 1+δ

from the sum of two minimized cycles when joining across a common exit x. The quantity is at least one, since the left side is at least the mass of x. As in V, at a branch the comparison requires δ+g(x,y)+g(x,z)≤7. Only the pentagon has such an eligible fork. All eligible cliques of size at least three on compatible sites occur on circles. Triples have either three unit sites on a pentagon, three sites of the same length on a circle of mass nine, or at most one double site on a circle of mass ten. Every eligible pair satisfies m+g≥4. These conditions are necessary and no claim is made that they suffice to realize a configuration in H.

## Reproduction

    python3 -IB structural.py 1 >struct1.log
    python3 -IB structural.py -1 >struct-1.log

The two orders use fast.py and metric.py respectively. They reverse seed order, pair order within the generator and ear order, use iterative versus library paths, and test the dyadic gap directly versus checking the interval against each power. The counts 46, 13, 258 and 104 serve as positive checks, including actual feasible disjoint routings. The fork lists include the pentagon controls. The different counts of eligible site types in these logs are for candidate positions, before further choices of the remaining double sites. Only the stated necessary conditions are used.
