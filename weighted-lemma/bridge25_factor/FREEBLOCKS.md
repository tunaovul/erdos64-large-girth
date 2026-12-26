# Contraction of a complete lower block or a single upper class

Proposed proof with finite certificates, 25 December 2026. In Lemma 7.3 assume no highs and no units. Let F be the support of all cycles of upper sum below 64. Use the following names on the original graph, projecting the expansion in [TWELVE](../bridge25_series/double/TWELVE.md) §1. The lower support U is the union of the cycles of mass 5,9,10. Open each component of U to a tree, and take the upper classes of the cycles of mass 17 to 21 as in [W16](../bridge25_light/W16.md).

**Local result.** Let L be a connected component of F, of rank r at least two. Suppose either L equals a component of U, or L misses U and consists of a single upper class. Then L can be contracted to a vertex in the signed comparison S, left unchanged in S_int, and opened to a tree for the tail comparison. The total payment is at least 1472r in the normalization of [DENSITY](../bridge25_series/highmetric/DENSITY.md). There is no restriction on rows, their multiplicities or special turns beyond the two exclusions above. This covers such components alongside the ones in [THREECOUNT](THREECOUNT.md), using the recombinations in [STARCOST](STARCOST.md). It leaves open other kinds of component, in particular isolated circles outside the previous analysis, multiple upper classes and contacts between bands.

## 1. Support and exits

Use the mass and split conventions in TWELVE §1. In particular a cycle with b below 64 is exactly a cycle of mass at most 21. In a lower component L we may start from the 185 split templates of [double/RESULT](../bridge25_series/double/RESULT.md), then merge disjoint consecutive pairs of degree-two unit positions to recover double sites. A lower cycle uses no fifteen. In an upper component L as above, start from one of the 260 W16 templates. Its degree-two double sites were split as in W16, and fifteens were expanded even before that operation. A cubic fifteen may be used in only one turn in L. In that case retain in the template only the two or three unit positions along that turn.

In either template, each unsplit double has degree three. The nonzero edge coordinates on the cycle space are unchanged as a set by the changes of representation. The additional edges along a path have the same coordinates as the edges of the path. At an expanded branching fifteen the two new edges copy the coordinates of two of the three incident edges. Rank is preserved.

An exit of L is a vertex of degree two in L and three in H. Write g for their number. We have g at least two by bridgelessness, provided L is proper. Indeed the entire rank is at least six by the hypotheses on H. Upper classes have rank at most five. A lower component of rank at least six is, even after all permitted merges, of rank six on 34 vertices with one double, as checked below. Equality with H would force ten cubic vertices and 24 ports. The upper sum would be at most 107, contradicting H2.

## 2. Restoring edges and extremal paths

In a template take the family of generating cycles of mass at most ten for U or 21 for an upper class. The following two assertions are checked on all 185 and 260 templates.

* The generating cycles span the cycle space.
* In every nonempty independent set of edge coordinate functionals, one generator contains exactly one of those edges.

In the check, a column is the bit vector of all the generator incidences of one edge. The span assertion is the test that column rank equals r. Thus independence of a selection can subsequently be tested on these vectors. Equal columns cannot be taken twice. The assertions pass to the original L by the observations of §1. Every generator has actual b at most 63.

Fix a pair of distinct exits and choose a spanning tree containing an entire simple path of maximum upper sum b between them. In any intermediate graph containing this tree, the missing edges are independent coordinates, as tested on the corresponding fundamental cycles. Therefore one may restore the edges one at a time so that each new edge has a detour along an already present part of a generating cycle. At each step the minimum upper sum on simple paths decreases by at most 63. To see this, replace the new edge on a minimizing path by its detour and erase closed subwalks. All weights are positive. Initially the minimum is the final maximum since the first graph is a tree. This yields a chain of attainable upper sums spanning both extrema, with steps of at most 63.

An exterior simple circuit in the signed comparison using a contracted region lifts to an original cycle using an edge outside F. This includes a loop returning to the same region via two distinct exits. Thus its dyadic window has 2k<a≤b<4k for k at least 32. A jump to the next window in b requires a step of at least 67 since b≥3a/2. For a fixed exterior circuit and fixed other passages, all choices at L therefore stay in the same window. Apply this separately at each such L. In the presence of split circles use the same reasoning on each lifted circuit required by STARCOST, fixing the disjoint passages when a cut is rejoined. The extremal inequality needed at a single contracted L is thus

    y_i+y_j+1 ≥ 2 min a_ij − max b_ij                            (1)

for every pair of exits. Here y_i is an integer, with signed incidence y_i+1/2. Paths include their two endpoints and the lower costs at these endpoints are for the exterior turns.

## 3. Payment table

Start each L at −162−1472r. Each branch of L contributes d+162s in DENSITY. A degree-two vertex in L pays its port value if it is a port, or its adjusted cubic value otherwise. These lower bounds include the change to the new signed contribution 1+Σ y_i at the quotient vertex.

| site | branch | exit | port |
|---|---:|---:|---:|
| three | 168 | 168−162y | 563 |
| seven or eight | −156 | −156−162y | 122 |
| fifteen with ordinary turn | −662 | −662−162y | −200 |
| fifteen with exceptional turn | −662 | −662−162y | −480 |

If the opening avoids a port in all subsequent cycles we can increase the port entry by 184 times its TWELVE mass. For a soft seven or eight this counts two even though the DENSITY allowance is only 3/2. The combined lower bound 122+368=490 is valid since the actual combined charges are 584 and 538. At all other ports the mass allowances agree. If this calculation reaches zero, the stated local payment is proved. The subsequent tail uses only masses still available to cycles, as in THREECOUNT §5.

## 4. Lower components

For each lower template test every disjoint family of merges preserving

    3m+j ≤ 4k−1

on every cycle, where m is the mass and j the number of doubles. Each merge spends one unit on each affected cycle. The endpoints are consecutive positions of degree two and cycles traverse both or neither. No loop or multiple edge can result, since such a result in this family would violate the cycle mass or the upper test.

In the resulting graph compute for every pair of degree-two sites

    p_ij = min_paths 4m − max_paths (4m−n),

where m and n are the mass and number of vertices on a path. This suffices on the right side of (1) since a≤2m and b≥3m+j=4m−n. Set y_i initially to the maximum over j of floor(p_ij/2), then visit positions in nonincreasing initial y_i and lower to the maximum of p_ij−1−y_j. Both tie orders by vertex number are tried. Every inequality is checked directly.

Apply §3 first with all degree-two sites as ports, then change the two cheapest sites to exits and every other one for which the change is negative. This lower-bounds the payment with at least two exits. Take the better of the two orders. The first table below gives the least margin after the rank cost. No subsequent mass discount is used.

| rank | forms with merges | margin |
|---:|---:|---:|
| 2 | 298 | 245 |
| 3 | 1045 | 1437 |
| 4 | 2097 | 3197 |
| 5 | 276 | 4393 |
| 6 | 1 | 11888 |

## 5. Upper templates and decorations

Compute p_ij and y_i as in §4 on the template before merging. Also allow the initial assignment alone. Use trivalent single and double values from §3 and give each degree-two position the baseline of a three port. A decoration replaces disjoint sets of positions. The following list includes every possibility. Here t is the minimum of the template y's on the set of positions of the decoration, used only for exits. The third column gives the addition to 4m−n on each affected short cycle.

| replacement | sites | addition | y at an exit |
|---|---|---:|---:|
| three exit | one degree-two unit | 0 | t |
| seven or eight | two consecutive degree-two units | 1 | t+3 |
| ordinary fifteen | two consecutive degree-two units | 9 | t−1 |
| exceptional fifteen | three consecutive degree-two units | 6 | t−2 |
| branching fifteen | a trivalent unit and two degree-two unit neighbours | 6 or 9 | none |

Each nonbranching row after the first allows either a port or an exit. The last row charges six for a cycle traversing all three sites and nine for a cycle traversing only two. These are necessary lower bounds on actual upper additions. An ordinary fifteen exit has a turn of lower end four within L and its other possible turns have lower ends at most six. An exceptional fifteen exit has exterior turns of lower end four.

For (1), at each actual exit choose the position attaining t. Any template path between two chosen positions in distinct decorations projects to a simple path. Each interior decoration has at most three external edges, so cannot be visited twice. An endpoint decoration lies on a degree-two path and has only two external edges, so it cannot be revisited either. For an interior projection the doubled lower end is at most the template contribution 4m and the upper end is at least 4m−n. At an endpoint, even if only one unit of its group was used, a seven or eight adds at most four to the doubled lower cost and at least one to the upper cost. An ordinary fifteen adds at most eight to the doubled lower and at least nine to the upper. An exceptional fifteen adds at most four to the doubled lower and at least six to the upper. Use these bounds on the two separate extremizing template paths. The fourth column accounts for the differences, which proves (1).

For each available replacement record its profit, meaning the sum of its baseline entries minus its new §3 payment. Record its vector of resource use, consisting of the preceding additions on each short cycle, one at each occupied position, and minus one in a last coordinate for an exit. The capacities are 63−(4m−n) on each short cycle, one at each position and −g_0 in the last coordinate for an assumed lower bound g≥g_0. Options violating any individual cycle capacity are omitted. For each template the program finds nonnegative resource prices by linear programming. It then rounds to integers on scale 10^6, verifies exactly that every option costs at least its profit, and uses the capacity dot product as an upper bound on all profits combined. The resulting integer lower bound on payment is rounded upward. The solver only searches for certificates.

For g_0=2 the passing templates have the following margins after the rank cost.

| rank | templates | margin |
|---:|---:|---:|
| 2 | 31 | 146 |
| 3 | 110 | 3978 |
| 4 | 102 | 8953 |
| 5 | 7 | 23062 |

For the five remaining templates the checks with successive lower bounds on g give the following table. Indices count from zero in w1.txt.

| index | g≥2 | g≥3 | g≥4 | g≥5 |
|---:|---:|---:|---:|---:|
| 1 | −1010 | −167 | 677 | 1542 |
| 3 | −494 | 83 | 1003 | 2021 |
| 4 | −1237 | −808 | −334 | 331 |
| 5 | −695 | −266 | 164 | 593 |
| 6 | −408 | 639 | 1837 | 3317 |

## 6. Actual openings for the five thetas

Each is a theta with total template mass at least 24, every cycle of mass at most 18. The minimum number of internal positions on an arm minus the number of unit branches is at least five. All three tests are verified in the program. In the original theta let M count every three by one, every seven or eight by two and every fifteen by three except a port with ordinary turn, counted by two. This is at least the template mass. Any subtree connecting the exits can be extended to a spanning tree and all ports outside the connecting subtree are unavailable to subsequent cycles.

* At g=2 use a cycle through the two exits. Its M count is at most 18+4 since only cubic fifteens may cost one more than their traversed mass, and there are only four cubic vertices in L. The lighter arc including the ends costs at most 11+3=14, saving at least ten.
* If an arm has no exits, omit its interior. This loses at least five port mass, since at most one internal position at each unit branch can belong to a branching fifteen and all other arm positions count toward the port mass. This suffices for g=3 or 4.
* At g=3 with one exit on each arm, connect the exits to one common branch along their own arms. The two choices cost at most M+9 together since the exits are counted twice. The lighter one saves at least (M−9)/2, in particular at least five.
* At g=4 with all arms occupied there are at most six cubic vertices, so the ports have mass at least 24−18=6. If two different arms have ports, cut each of them in a port run. Otherwise all port mass is on one arm and in at most three runs. Cut at the largest such run and anywhere on another arm. The resulting graph is a spanning tree and the selected runs, of combined mass at least two, are lost.

The respective guaranteed savings 184 times 10,5,2 suffice in the table.

## 7. Reproduction

From this directory run

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    for i in 1 -1
    do
        python3 -IB freeblocks.py "$i" > "freeblocks$i.log"
    done

The program uses the two orders of the reviewed fast.py and the two independent W16 lists. The local modules candidates.py and restore.py supply the path, merge and binary rank routines. Neither exploratory main program in those modules is invoked. The two runs agree including all five exceptional margins. This completes the local result.
