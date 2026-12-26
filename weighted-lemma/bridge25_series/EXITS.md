# One tenth for all cycles of order at most ten, 25 December 2026

**PROVED using finite local checks, refereed by a fresh Astra run only (astra64_ref_threes25, 25 December 2026).** Suppose a simple subcubic graph H of order n has minimum degree two, all cycle orders in the open dyadic windows (P,4P/3) for P≥4, all degree-two vertices at mutual distance at least three, and none on a pentagon. Let U be the union of all cycles of order 5, 9 or 10. Then

    q(U) ≤ n/10,

where q is edges minus vertices plus components. These assumptions apply to the uniform-three instance by bridge25_ports/RESULT.md and bridge25_global/PENTAGON.md. The argument adapts the exit procedure from the close_cover run. The key change is to use entire connected components of U and to reserve one extra charge only on a forest of direct links.

## Turn data

Use the 46 components from astra64_close_V/round1/FINITE.md. A component L of order s and rank a has s−2a+2 vertices of degree two in L, called positions. Such a vertex is either a port (degree two in H) or an exit with one unused edge. Call vertices outside U ordinary. Contract the components to nodes, removing the edges of U. A simple cycle visiting a node in this quotient, including a loop or a parallel pair, lifts by independent path choices at all its nodes. Each lift uses an edge outside U, so has order at least 17.

For each pair of distinct positions let m be the fewest vertices on a simple path between them in L, including both ends, and m+g the most. Consecutive options differ by at most eight. Switching one option at a time therefore cannot cross any gap between windows starting at 16 or higher. If a quotient cycle has o ordinary vertices, the extremes u=o+Σm and v=u+Σg are in one such window, so

    u−3Σg = 4u−3v ≥ 5.                                      (1)

Write w=3g−m. Assign a radius r=2 to every position except as follows. In orders 9 and 10 assign r=1 throughout. At order 11 exactly one pair has negative w, with (m,g)=(5,1). Assign r=1 at one end only of this pair, chosen arbitrarily. A pair is related if w≥7 for order 5, w≥5 for orders 9 and 10, and w≥10 otherwise. Write t=1+r₁+r₂ at a pair. The following checks hold.

* Every triple of positions contains a related pair. Always m+t≤15.
* On a related pair w−t≥2. When this value is at most four, (m,g,t) is (2,3,5) or (4,3,3).
* On any pair w−t≥−9. When it is at most −7 the options are (6,0,3), (9,2,5), (10,2,5).
* Call a node good if its order is outside {9,10,17,18,19}. On good nodes all w are nonnegative, apart from the one pair at order 11.

## Discarding exits

Link two different exits by any path outside U (apart from the ends) using at most 1+r₁+r₂ ordinary vertices. Include unused direct edges. Discard exits one at a time. An exit with no link to any remaining exit is type A. An exit with no related remaining exit on its node may instead be discarded as type B. At most two B exits occur per node by the triple test.

If the process stalls, follow a link, turn to a related exit on arrival, follow another link and continue. In the quotient the first repeated vertex gives a simple cycle. There is no immediate edge reversal, since turns use distinct exits and links are simple. For a repeat at a node only its closing turn is uncontrolled, and o≤Σt. For a repeat at an ordinary vertex all turns are related and o≤Σt+4. Indeed the two partial links have two additional radius terms of at most two each and one additional constant, and the repeated vertex is counted only once. This cycle visits a node since every link has simple interior.

The ordinary repeat contradicts (1), as 4u−3v=o−Σw≤4−2h for h visited nodes. For a node repeat (1) implies Σ(w−t)≤−5, hence h≤3. One visit gives u≤15. With two or three visits all controlled turns have w−t≤4 and the exceptional turn has w−t≤−7. Therefore u≤7(h−1)+15≤29. The only possible window is 17 through 21, requiring Σg≤4. Thus there is just one controlled turn and the other turn is (6,0,3), giving u≤7+9=16. This proves that every exit is discarded.

## Counting ordinary vertices

For each A exit follow the unused edge and grow a tree to depth r+1, stopping at any node. Every such termination is at a B exit. Indeed no two A exits can be linked, since the earlier one would have the later available. A return to the starting exit is impossible by its single unused edge and girth at least five. In the ordinary part there are no repeated vertices, since the first ordinary vertex has exploration radius at most two and two distinct routes to a common vertex would create a cycle of length at most four. Different trees share no ordinary vertex. A meeting would give a link with at most (r₁+1)+(r₂+1)−1 ordinary vertices. A terminating B exit is used only once by its unique outward edge and the same disjointness.

Give one credit to each ordinary vertex. Supply three credits per B exit at good nodes, four at all other nodes. A non-direct A exit with r=2 receives at least four credits. If the first ordinary vertex is a port, its forward child is either a B paying at least three or a cubic vertex with two children each paying at least one. Otherwise two forward branches each pay at least two, counting the child and at least one successor, or a B. For r=1 the guarantee is two, increased to three if the first ordinary vertex cannot be a port. In particular it cannot be a port if the starting exit is adjacent to a port in L.

Require four credits per A exit of radius two at good nodes and only three at other nodes. At radius one require two, or three on a 9-cycle with three ports. In the latter case the ports are spaced exactly three apart and every exit is adjacent to one. Direct links meet all these demands except possibly a unit shortfall for an A at a good node linked directly to a B at a good node.

The total number of direct edges between good nodes is at most the number of good nodes plus the number of order-11 nodes. Indeed ignore the direct edge, if any, at the chosen radius-one position of each order-11 node. The remaining direct graph on good nodes is a forest. On a cycle there every turn would have w≥0 with o=0, contradicting (1). This argument includes loops and parallel pairs. Charge one extra credit per good node and another per order-11 node.

## Sum

A node has at most floor(s/3) ports by their disjoint three-vertex neighbourhoods inside L. In orders 5,11,15 the respective bounds 0,2,3 follow from the pentagon prohibition and distance check. Put A₀=s−2a+2 minus this port bound minus two. After deducting B credits and the direct allowances the net ordinary demand per good node is at least 4A₀−7, less three more at order 11 (one radius change and the second direct allowance). At orders 17,18,19 the lower bound is 3A₀−8. At order 10 it is 2A₀−8. At order 9 at most two ports give at least five A exits, hence demand at least two. Three ports give demand at least 3·4−8=4.

The table in exits.log verifies in all cases that s plus the net lower bound is at least 10a. The pentagon is tight with five ordinary vertices. Summing over L proves the assertion. The case U empty is immediate.

## Reproduction and consequence

Run `python3 -IB exits.py` here in the lab environment. The two orders of clusters.py generate the components and use separate path routines. The triple check is repeated via complement cliques, and the pentagon test via induced five-sets (girth at least five). The two outputs agree on the 46 graphs and 133 distinct turn types. The controls include an adjacent pentagon turn, an antipodal decagon turn, and the sharp pentagon accounting. No integer program is used.

Delete the non-tree edges in each L, at cost q(U). If the 17–21 support costs at most n/8 as in the proposed SIXTEEN.md, the remaining target is a total of at most 7n/40 for all bands starting at 32. For example 13 charged vertices per rank at 32 suffice with the existing tail from 64. The rank identity q(H)=2n/5+E/30 in an all-three instance would then contradict E>0. This last step is conditional.
