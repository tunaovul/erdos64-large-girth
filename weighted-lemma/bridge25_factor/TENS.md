# A simultaneous signed split for all isolated two-three tens

Proposed proof with finite checks, 25 December 2026. Use the setting of TWOTHREE except that the two-three ten-cycle is also admitted. Here we treat the isolated such cycles in the union of the cycles of upper sum below 64, called small cycles. Suppose all other components of that union also admit the signed reductions with the single-visit and reconnection tests of STARCOST. This is used in THREECOUNT.

In the ten-cycle label the vertices 0 through 9 in cyclic order. By rotation and reflection the threes are at 0 and t for 1≤t≤5. All other vertices are sevens or eights. At most one is an eight by b≤63. At most three have lower end three in the circle by a≥33. These latter active turns are called soft. Write g≥2 for the number of exits, i.e. the original trivalent vertices on the cycle. There is no chord. Indeed closing it along an arc of at most five edges gives a cycle with a≤24, necessarily small, contrary to isolation.

## Signed choices and comparison

Use either assignment of bridge25_series/highmetric/DENSITY.md, with S_int used independently from S. At a contracted vertex take incidences y_i of the specified parity, half-odd-integers for S and integers for S_int. In a split use consecutive groups 0 through 4 and 5 through 9 and a joining edge of integer cost J in {1,...,6}. Use J=0 for a single vertex. The after-contraction contribution to the signed score is

    1 + Σ_i (y_i−1/2) + J,

summing over exits. We use a positive joining edge only if both groups have exits. If all exits are on one side, the inequalities at J=0 are the same and the positive joining cost gives no improvement. One may always retain the original circle in a given assignment with zero gain.

Call j,j+5 distinguished for 0≤j≤t, when both vertices are exits. For each pair of exits write a_ij,b_ij for the minimum lower and maximum upper costs using either arc and the appropriate turns to the exterior. Put w_ij=2a_ij−b_ij. Use the ordinary inequality y_i+y_j≥w_ij within either group. Across groups permit y_i+y_j≥w_ij−J on distinguished pairs and require y_i+y_j≥w_ij+max(0,J−3) on the others.

These are the inequalities of STARCOST. The distinguished pairs form a matching and any two alternate on the circle. We check the new cut parameters of that proof. Each separated passage has b_ij≥34 by its six vertices. Its two arcs each have four interior vertices, with at most one three on each because j≤t. The difference between their upper costs is at most five. Thus, writing b for the whole upper sum, the maximum is at most (b+r_i+r_j+5)/2 with r the row weights at the two ends. For two such pairs the upper total of the two reconnections adds to b plus the sum of the four end weights. Taking the larger reconnection, the upper drop is therefore at most b/2+5<37.

For the lower costs, on a distinguished pair with no light end each route costs at least 17. Indeed its ends cost at least six together and its interior at least 2+3·4−3=11. With one light end the bound is at least 16, and with two it is at least 17 by four internal heavy positions. Thus with e light ends among the two pairs their sum is at least 34−e. The two possible reconnections together use the ten edges of the circle. Their edge counts are 2d and 2(5−d), where d is the distance of the two starts within the first group. Hence one choice uses at most four edges, at most six vertices and lower cost at most 24−2e. The drop is at least ten. Single choices or reconnections change the upper sum in a step below the gap jump of 67, since the whole circle has weight at most 63. This verifies all the new cut tests, including the case of simultaneous double visits.

## Finite calculation

For a heavy exit on a seven the two possible lower endpoints with the exterior link are 3,3 when the circle turn is hard and 3,4 when it is soft. On an eight they are 3,4 when hard and 4,4 when soft. At a three both are two. Denote their maximum by h_i and the amount subtracted from twice this maximum to get their sum by m_i (zero or one).

For two exits let l_1,l_2 be the sums of the internal lower ends on the two open arcs and r_1,r_2 the analogous upper sums. Upper-bound a_ij by the smaller of

    h_i+h_j+min(l_1,l_2),
    floor((2h_i+2h_j−m_i−m_j+l_1+l_2)/2).

The second uses the average of the two complementary routes. Use b_ij equal to the sum of the endpoint weights plus max(r_1,r_2). These give an upper bound on the required w_ij without inspecting any orientations of the soft turns.

The checker ten.cpp forms the pair requirements for every J. For each exit start twice its incidence at the smallest integer of the required parity at least the largest pair requirement incident to it. In any order replace each such variable by the largest twice-requirement minus the other endpoint's variable. All inequalities remain valid. They and the parity are checked explicitly each time. The checker tries first the greedy order of descending initial value, breaking ties by the enumeration direction. It can stop at the first valid full payment. If needed it tries additional orders and S_int as well. The two assignments may make different splits. The second assignment is used only at g≥4.

Let Δ and Δ_int be the resulting savings, omitting either reduction when its saving is nonpositive. Open this cycle at a longest consecutive run of ports measured by active lower costs and let L be half that run cost, zero with no ports. By the opening argument of ONENINE the required payment is

    162Δ + 24Δ_int + 184L + Σ d(v) ≥ 1472.

The charges d(v) are exactly those of DENSITY. There are five light separations, nine choices for the eight or its absence, 93 allowed soft sets, and 1013 masks of at least two exits. The calculation covers every combination in two orders.

| g | tests per order | minimum forward | minimum reverse |
|---|---:|---:|---:|
| 2 | 188325 | 2180 | 2180 |
| 3 | 502200 | 2831 | 2715 |
| 4 | 878850 | 1515 | 1515 |
| 5 | 1054620 | 1655 | 1493 |
| 6 | 878850 | 1472 | 1472 |
| 7 | 502200 | 1493 | 1493 |
| 8 | 188325 | 1494 | 1494 |
| 9 | 41850 | 1516 | 1516 |
| 10 | 4185 | 1518 | 1518 |

The two order minima may differ because the program stops after exhibiting any sufficient payment. Four placements in each order use a positive S_int saving, three at g=6 and one at g=10. Run with assertions enabled from this directory.

    clang++ -std=c++17 -O2 ten.cpp -o ten_check
    ./ten_check

The output is in ten.log. The check uses no stronger tail bound than DENSITY.
