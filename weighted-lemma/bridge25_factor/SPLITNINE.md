# A split with two units of cost on a one-three nine-cycle

Proposed proof, 25 December 2026. Use the assumptions and disjointness conclusion of bridge25_series/highmetric/ONEPENT.md. In particular every small cycle, meaning b(C)<64, has at most one three. Treat the small cycles simultaneously by the signed contractions in HEAVYCIRCLES, ONEPENT, and the rule here. We prove a general rule for splitting nine-cycles, including multiple visits, then apply it to the case with just the three as a port.

## A sufficient rule for splits

A one-three nine-cycle has the light vertex 0 and heavy vertices 1 through 8 in order. Each heavy row is seven or eight. Write i for the number of eights. We have i≤4 by b≤63, and at most one active turn of lower end three by a≥33. A passage ij includes the endpoint turns using the two exterior links. Let a_ij,b_ij be the minimum lower end and maximum upper end over its two possible arcs and put w_ij=2a_ij−b_ij.

Split the exits into two consecutive groups. Represent them by two vertices joined by an edge of signed weight two. The exit incidences receive odd half-integers y_i. Assume the following conditions.

* For any two exits in one group require y_i+y_j≥w_ij.
* For a pair across groups require y_i+y_j≥w_ij, with one exception. A matching of distinguished pairs across groups may require just y_i+y_j+2≥w_ij.
* For two distinguished pairs, joining the two ends within each group gives disjoint arcs in the original circle. Relative to the two distinguished passages their combined lower cost decreases by at least two, and their combined upper cost decreases by between zero and 56. Use the actual costs on these two disjoint arcs. Each distinguished b_ij lies between 38 and 42.

Then every cycle in the resulting graph has signed cost at least three. Other small circles may be contracted to single vertices with the usual pair estimates w_ij, and the graph elsewhere retains its original signed assignment. As usual, an exterior edge of a contracted region remains on a closed trail, since both groups were consecutive before the contraction. Thus this operation is contraction of connected sets followed by discarding loops internal to the region. The joining edge when retained can be represented by leaving one of the two intergroup links and removing the other. If any joining edges are bridges, discard them for the signed rank estimate, keeping their positive costs. The rank after the contractions is unchanged by these bridge deletions. For groups with one exit the same bookkeeping applies.

## Removing double visits

Project a cycle by forgetting joining edges. In this trail every split circle is visited at most twice. Two visits use four distinct exits and join the two exits in each group separately. Other regions are visited at most once. The following argument applies to any such closed trail with distinct exterior edges. Give a single visit its exact w_ij and give a double visit the sum of its four exterior y values. At a vertex outside contractions use its actual 2l−r. It suffices to prove the resulting cost at least three. If there is no double visit, each choice of single passages gives a simple cycle, never small by disjointness. Different choices cannot change gap, since after removing the two endpoint rows there are at most seven internal positions of total weight at most 56, below the smallest next-gap jump of 67. Thus with A the sum of the individual minimum lower ends and B the sum of the individual maximum upper ends,

    2k<A≤B<4k,         k dyadic, k≥32.

Here the same conclusion holds for a simple exterior cycle avoiding all small regions. The exact cost is 2A−B≥3.

Induct on the number of double visits. At a double visit split the trail into two shorter closed trails. The two new single turns there each connect opposite groups. If one is not distinguished, their total cost is at most the old four-incidence payment plus two. Any other double visits separated into singles can only decrease the payment by the within-group rule. The two inductive bounds suffice. We can thus assume at every double visit that the pairs created by cutting there are both distinguished.

If two such visits alternate, cut at both. Of the four pieces between the visits, join the first and third, reversing one, and join the second and fourth in the same way. Each new pairing connects the two departing or the two arriving ends, instead of a departing and an arriving end. Thus none of the new pairs is distinguished since those form a matching, and the total does not increase at either cut or any other separated visit. Again use induction.

In the remaining case the repeated symbols along the trail do not alternate. Cut at every double visit, recording an edge for each cut between the resulting two parts. This gives a tree with d+1 closed trails as nodes if there were d double visits. Indeed each cut separates the other double visits into two subproblems. The two new single turns at a cut belong to exactly one final node on either side. No two nodes meet except at their cuts, since any additional common visit would itself be a double. In particular every node has only single visits and has exact cost

    p_v=2A_v−B_v,       2k_v<A_v≤B_v<4k_v,       k_v≥32.

Compared with the sum of these costs the original trail costs at least Σ_v p_v−4d, since a cut creates two distinguished turns. We next prove Σ_v(p_v−3)≥d, as required.

## Paying one per tree edge

Write A_v=2k_v+d_v, B_v=4k_v−s_v, where d_v,s_v are positive integers. Thus p_v=2d_v+s_v, and if n_v denotes degree in the tree,

    38 n_v ≤ B_v < 4k_v.                                       (1)

Each edge requires one unit paid by an endpoint out of p_v−3. A vertex with p_v≥3+n_v can cover all its incident edges. For edges whose endpoints are both below this bound, call those endpoints low. At a low vertex

    d_v ≤ 1+n_v/2,        s_v ≤ n_v.

Here and below n_v counts all tree edges incident there, even those already covered.

For any subset of neighbours of v recombine precisely those neighbour nodes with v by taking the two disjoint original arcs specified at their common cut. This is a simple circuit with all remaining turns single, except for those fixed disjoint pairs of arcs. Indeed the nodes are otherwise disjoint and the reconnection at each cut undoes the original separation, joining two components into one circuit. The lifts at all single visits vary independently, so the resulting endpoints must still avoid every target. Relative to A_v,B_v each neighbour w adds respectively

    A_w−l_w,         B_w−g_w,         l_w≥2,    0≤g_w≤56.

The notation l_w,g_w refers to that particular cut. The argument does not require the two extrema on each single passage to be attained on the same lift.

First let v be low with scale k=k_v and consider its low neighbours w of smaller scale. Each such neighbour adds at least 68 to B and adds at most that neighbour's increment of B to A. Indeed for h=k_w≥32,

    B_w−g_w ≥ 4h−4h/38−56 ≥ 68,
    A_w−l_w ≤ 2h+2h/38−1 ≤ 4h−4h/38−56.

The latter increment of A is at most k+k/38−1 since h≤k/2. If the combined increments of B reached s_v, take a first subset in any order that reaches this threshold. Before the last step the increments of A total less than s_v≤4k/38. Hence the resulting A is less than

    2k+1+2k/38 + 4k/38 + k+k/38−1 < 4k

while B≥4k. This is impossible. Thus if there are m such neighbours, p_v−3≥s_v−1≥68m.

There is at most one low neighbour at scale k. Two of them recombined with v give A≤3(2k+1+2k/38)<8k and B≥3(4k−4k/38)−112>8k for k≥32. Also two adjacent vertices at that scale cannot both have p=3. For then the recombination has A≤4k+2−2=4k while B≥8k−2−56>4k.

Charge each edge between unequal low scales to the larger endpoint. The bound by 68m covers these and leaves room for one more edge whenever m>0. The edges at equal low scales form a matching, and each has an endpoint with p_v≥4. This pays all edges and proves the split rule.

## The three is the only port

Here g=8 exits are present. Split into 1 through 4 and 5 through 8. The distinguished pairs are j,j+4 for j=1,2,3,4. Their shorter arcs have four edges, all positions heavy. For a distinguished passage we have 17≤a_ij≤20. Indeed the shorter arc has two endpoint turns of lower end at least three and three internal heavy vertices of total lower end at least eleven. The longer arc also has at least this much. The longer arc has five heavies and the three, so 38≤b_ij≤42. The shorter one has upper cost at most 39, and if its cost is larger than that of the longer one then it is still at most 42. Within each group two distinct positions have distance at most three along heavy vertices. Their two within-group passages together have lower cost at most 32 and upper cost between 28 and 64. This verifies the reconnection hypotheses.

Let w'_j=max(−4,w_{j,j+4}). Give the distinguished pair a sum of exterior incidences w'_j−2, equally split into odd half-integers up to the smallest possible difference. Give the smaller one to the first group. Since w'_j≥−4, these values are at least −7/2 on the first side and −5/2 on the second. Within a group the demand is at most 32−45=−13. The same is true for any other pair at distance at most three, since the longer arc contains at least seven vertices. Every remaining nondistinguished pair has shorter distance four via the interior light vertex and longer arc on six heavy vertices. Its demand is at most 36−42=−6, covered by the stated bounds.

We claim Σ_j w'_j≤−4. In the shorter all-heavy arc the endpoint turn at a cubic seven which is hard on the circle must be soft on this passage. Every eight and every soft seven at an endpoint can increase that endpoint lower cost from three to four. All interior lower ends are at most four. The longer arc has upper cost 38 plus one for each eight there. Hence with e_j the number of endpoint eights, f_j the number of endpoint soft sevens and o_j the number of eights strictly outside the shorter arc,

    w'_j ≤ −2 + e_j + 2f_j − min(o_j,2).

Here using the longer arc only as a lower bound on b_ij suffices. Across all four pairs Σe_j=i, Σf_j≤1. Every position except 4,5 lies strictly outside at least one shorter arc. Thus Σmin(o_j,2)≥max(0,i−2), since i≤4. Addition proves the claim.

The original contribution to S is −7 from eight cubic heavies and the port three. The new contribution is

    Σ_j(w'_j−2) + 2 − (8−2)/2 ≤ −13.

So the saving Δ is at least six. Open at the port, removing mass one. Together with the vertex charges the payment in DENSITY is at least

    162·6 + 184 + 401 + 8·6 = 1605 > 1472.

The possible global loss 162 at rank one is paid once from 116+70E, as in ONEPENT. This calculation uses no improvement to the other signed assignment.
