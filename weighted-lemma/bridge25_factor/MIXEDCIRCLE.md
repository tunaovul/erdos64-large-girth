# One upper circle with arbitrary lower attachments

Proposed proof with finite checks, 25 December 2026. Use the hypotheses and notation of [MIXEDONE](MIXEDONE.md), in particular no units or highs. The graph F is the support of all cycles with upper sum below 64. The graph U is the support of the lower bands of masses 5, 9, 10. Each component of U is called a region. Open the regions to spanning trees and use the upper classes X of masses 17 through 21 in [W16](../bridge25_light/W16.md).

**Claim.** A component L of F meeting U with precisely one upper class X of rank one can be paid in full. This is simultaneous with the other components of [ALLRINGS](ALLRINGS.md), [FREEBLOCKS](FREEBLOCKS.md) and MIXEDONE. Hence in this slice, for any D, some component of F must have at least two upper classes.

The proof uses [double/RESULT](../bridge25_series/double/RESULT.md), [MASS16](../bridge25_light/MASS16.md) §1, [round3/PACKING](../astra64_close_V/round3/PACKING.md), MIXEDONE §§1–2, [STAR2](STAR2.md) and ALLRINGS §§1–3.

## 1. Circular words of regions and ordinary vertices

The class X consists of a single circle. The exterior edge set, meaning its edges outside U, is fixed under all choices of the region trees. Every region in L meets it, with two distinct terminal sites x,z by single visits. Thus L is a circular sequence of the following tiles, connected by single edges in their cyclic order.

* A region R with ordered terminals x,z. Every such R has mass at most 19. Its degree-two vertices other than the terminals are the potential exits from L.
* One ordinary vertex, of symbol 1,2,3,4 as in ALLRINGS, a potential exit. The symbols mean three, seven or eight, exceptional fifteen, ordinary fifteen respectively, referring for a fifteen to the turn around the circle.

A fifteen cannot occur in a lower region. The region template and terminal rules are those of double/RESULT. Write a(R) for the minimum mass between x,z including the ends and b(R) for the maximum of 4m−n over those paths, with path mass m and vertex count n. In an ordinary tile the pair (a,b) is respectively (1,3), (2,7), (3,15), (2,15). The b entry of every tile lower bounds its maximum upper cost and twice a bounds its minimum lower cost from above. All simultaneous choices give upper cycles in L. Therefore

    M = Σ a ≥ 17,      B = Σ b ≤ 63,      s = b−3a ≥ 0 on each tile.

To generate region tiles, take each of the 185 split representations of double/RESULT of mass at most 19. At degree-two vertices take two disjoint terminal sites of one or two consecutive units and merge pairs of units at these sites to doubles. Retain the two orders and identify exact graph isomorphisms preserving weights and ordered marks. Discard s>12 and violations of the cycle requirements of double/RESULT. Merge any set of disjoint pairs of remaining adjacent degree-two units away from the terminals, checking the same necessary upper bounds at each stage. The independent tests before these merges are justified by splitting. Splitting any nonterminal degree-two double preserves the terminal path masses and the cycle masses, and can only decrease the b values. This gives 1066 region entries, allowing duplications.

Generate all words of the stated M and B with at least one region and identify rotations by starting at a region of minimum index. The rank of L is one plus the sum of the region ranks. If L were all of H, then q(H)≥6 since n−D≥9 is even. Also

    Σ_v (15−r_v) = 30 q(H)−E < 30 q(H).

Using 12,7,0,0 for lower bounds in this sum by symbol, no word passes both tests. Thus L has at least two exits, by bridgelessness of H. An exit is a potential exit of degree three in H. The remaining potential exits are ports.

## 2. Pair demands for the signed contraction

Use the S assignment only, leaving S_int unchanged in L. For a potential exit i in R and terminal x of R compute (a(i,x),b(i,x)) by the path extrema above. For an ordinary tile use the same pair as for the tile but replace a by 2,3 for symbols 3,4 respectively. These numbers reflect the **exterior** turns at a fifteen.

For potential exits i,j in different tiles take the two arcs of tiles. On each sum the tile pairs, using the endpoint-to-terminal pairs at both ends. For potential exits i,j in the same R, the first pair consists of the same extrema over internal paths from i to j. For the second, use the extrema of the totals on two disjoint paths from i,j to x,z in either pairing, plus the sums of the tile pairs all the way round the rest of the circle. Such paths exist in all the region tests. Given both pairs write

    p_ij = 4 min(a_1,a_2) − max(b_1,b_2) − 1.

These apply to actual exterior lifts by MIXEDONE §2. For every simple passage its intersection with each region is a forest contained in some region tree. A tree exchange changes the minimum upper value by at most 63, and after fixing all trees there is just the one upper circle plus trees hanging off it. Thus all choices for a single passage are in one common window when used in a simple exterior lift. The lower and upper extrema can be taken independently.

Use integer offsets y_i and a nonnegative integer joining cost J between two consecutive groups of tiles. Take J=0 for direct contraction to one vertex. Impose

    y_i+y_j + J [different groups] ≥ p_ij.                      (1)

An actual incidence is y_i+1/2, with the improvement below. Omit any empty group and omit J when all exits belong to one group. As in ALLRINGS a double passage always has two exits from each group.

At a double (symbol 2) of degree two in L call the internal turn hard when it has lower end four. Put δ_i=2 for a hard seven, δ_i=1 for either eight, and zero otherwise. A hard seven at an exit forces both exterior lower ends to be three. At an eight the upper is one higher than used in p. Thus p_ij+1−δ_i−δ_j still bounds the true demand 2 min lower minus max upper from above. Use y_i+1/2−δ_i in the signed assignment when pricing with this improvement. Every four-endpoint sum of two demands is decreased by the same sum of δ's as the incidence total. The tests in the next section apply unchanged.

## 3. Splitting

For four exits i,j,t,u in circular order, with i,j in the first group and t,u in the second, put

    S=p_it+p_ju,   T=p_iu+p_jt,   R=p_ij+p_tu,   Z=y_i+y_j+y_t+y_u.

If any endpoint is in a region, require max(S,T)≤Z+3, using any order inside its tile. Such a visit can always be split by the basic induction of STAR2 §1. No recombination is needed there.

For four ordinary endpoints apply the full STAR2 rule. For S>Z+3 require either T≤Z or R≤Z−20, and require the test (1) of STAR2 for c=S−Z−3. Test T symmetrically when T>Z+3. The threshold calculation is in ALLRINGS §3 and in qmin and rule in mixed_circle.cpp.

For the drop estimates take an open arc of tiles between ordinary endpoints, with sums m,b of their a,b entries. The internal lower minimum and upper maximum on this arc are respectively in

    [max(0,2m−(2M−33)), 2m],     [b,b+63−B].

Indeed every choice can be closed with complement of lower cost at most 2(M−m) and also with complement of upper cost at least B−b. All these cycles have lower cost at least 33 and upper cost at most 63. Use these intervals in place of the individual arc bounds in ALLRINGS §3, including the same exterior lower differences 0,1,0,2. In detail for the separated pairing of S use either of the two disjoint arc pairs (ij,tu) and (jt,ui), directed in the listed order. For T use just the first. For l take the sum of the two smaller lower bounds on the lower minima for the separated pairs, subtract the least total upper bound on the lower minima for an available reconnection and subtract all four exterior lower differences. For g take the sum of the two larger upper bounds on upper maxima for the separated pairs and subtract the greatest total lower bound on the upper maxima for an available reconnection.

Every reconnection uses disjoint tiles, and each of these choices of paired paths together is contained in an upper circle of L. In particular their entire upper contribution is at most 63, including the endpoints whose uppers are independent of the turns. The step bound of STAR2 is valid. All other single passages vary independently as in §2. This proves the split rule also with simultaneous replacements of the other types in the claim.

## 4. Payments and run discounts

Use exactly the entries of MIXEDONE §1, taking the less favourable cubic and port entries for a double. In symbol order these are

    C = (306,−156,−662,−662),       P = (632,122,−480,−200).

Start with −1472q(L)−162(1+J). Add C on every trivalent vertex of L including both terminals of each region. Add C−162y_i at an exit and P at a port. Begin by using the unadjusted y assignment. Additional payments using the δ_i version are specified below. Nonnegative total suffices.

Use the following discounts of 184 per unit of mass for the actual opening to a spanning tree of L. In each region choose a longest port run in a thread of degree-two vertices between trivalent vertices of L. Cut in the run and extend to a spanning tree of that region, as in MIXEDONE. The run cannot be used on any later cycle. The minimum payment over optional port choices can be computed by fixing a cap on the longest run, minimizing under that cap and adding 184 times the cap, then minimizing over all caps. On scanning a thread let f(j) be the least payment on its prefix with final run of mass at most j, for 0≤j≤cap. For a new site of mass m take the lesser of f(cap) plus the exit payment and f(j−m) plus the port payment, omitting disallowed choices. Begin each new thread with the preceding f(cap) at every j.

In addition one may use a longest run of tiles known to have no exits, including ordinary ports. Cut the outer circle through this run, using the connecting paths in the region trees. The entire run is unavailable on later cycles. Add 184 times the sum of the tile minimum masses on it. In each such region the terminal path remaining after the first discount is disjoint from the first discounted run, so these two credits can be taken together. At lost soft seven or eight ports the combined mass and port entry is valid by MIXEDONE §1.

### Extra payment on doubles

Use this only when all regions are circles. Apply the δ_i modification of §2. Consider separately all ordinary tiles and each region. In an ordinary group the number of eights is at most 63−B, and the number of soft doubles on the circle is at most 2M−33. These follow by taking upper-maximizing and lower-minimizing region passages respectively. For a region of mass m with h doubles in its own band k the bounds are 4k−1−3m−h and 2m−2k−1 respectively. Denote the bounds in each group by e_0,s_0.

For any e,s≥0 add a temporary payment e on each eight, and s on each soft double. Subtract e e_0+s s_0 from the group payment. At a double exit the available increase including this temporary payment is at least

    min(370, 46+s, 162+e).

Indeed a hard seven adds 46 in its direct cubic payment and 324 by δ_i. A soft seven adds 46 and the temporary s. Either eight adds 162 and the temporary e. At a double port or terminal add at least min(46,e), valid at a lost port as well. Apply these changes in the run minimization above, then take the best bound for each group over e in {0,46,208} and s in {0,116,324}. Temporary payments after the subtraction cannot increase the true total.

## 5. Verification

The program first uses a single vertex with offsets the maxima of ceil(p_ij/2) and tries lowering offsets while respecting (1). When needed it tries consecutive splits, increasing integer offsets until all constraints hold. At a split the successful certificates are checked again against all pairs and quadruples. Remaining words see a branching search on masks of fixed exits and ports as in ALLRINGS. All unassigned potential exits must satisfy the incidence constraints and receive the less favourable status in the payment minimization. In this search the outer run credit uses only tiles all of whose potential exits have been fixed as ports. Masks allowing fewer than two exits can be discarded by §1.

Reproduce here with assertions enabled. The code uses mixed_shapes.py, mixed_tiles.py and mixed_circle.cpp, reading the 185 types via double/fast.py. The text files are generated inputs for the C++ checker.

    clang++ -std=c++17 -O3 mixed_circle.cpp -o mixed_circle_check
    for i in 1 -1
    do
        python3 -IB mixed_tiles.py "$i" > "mixed_tiles$i.log"
        ./mixed_circle_check < "mixed_tiles$i.txt" > "mixed_circle$i.log"
    done

Both orders of the region entries give the same counts. The splits column counts words reaching the trial of splits, the masks column counts words requiring the subsequent mask search.

| M | words | splits | masks | failures |
|---:|---:|---:|---:|---:|
| 17 | 662154 | 1473 | 869 | 0 |
| 18 | 377869 | 2249 | 412 | 0 |
| 19 | 125391 | 1922 | 0 | 0 |
| 20 | 10335 | 73 | 0 | 0 |
| 21 | 10 | 0 | 0 | 0 |
| total | 1175759 | 5717 | 1281 | 0 |

The rank-one boundary of the simultaneous signed contraction is as in ALLRINGS. This proves the claim.
