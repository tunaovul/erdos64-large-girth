# Lemma 7.3 (the last technical step of a paper on weighted cycle lengths)

All other sections of the paper are written; this lemma is what remains. Prove it, or construct an instance satisfying all hypotheses where it fails (both outcomes are useful). Use the full time; if one idea fails, note why in work/ATTEMPTS.md and try the next.

**Target set.** T = {t_1, t_2, …} with t_1 = 4 and t_{j+1} = 2 t_j.

**Rows.** Each row has a weight r and three integer intervals ("turn intervals"), assigned bijectively to the three pairs of edges at a vertex of degree 3:

| weight r | 1 | 3 | 7 | 8 | 15 |
|---|---|---|---|---|---|
| two of the turns | [1,1] | [2,3] | [3,7] | [4,8] | [4,15] |
| third turn | [1,1] | [2,3] | [4,7] | [3,8] | [6,15] |

**Instance.** K is a finite simple graph, minimum degree ≥ 3; every edge set of size ≤ 3 whose removal disconnects K consists of the three edges at one vertex of degree 3. A root z has degree D ≥ 4. Vertices other than z of degree ≥ 4 ("highs") are pairwise nonadjacent and nonadjacent to z; they have weight 1 and every turn [1,1]. H = K − z is 2-connected, n = |V(H)|; the neighbours of z are the "ports" (degree 2 in H). Every non-high vertex carries a row. A cycle C of H passes each vertex by one turn; a(C), b(C) are the sums of lower and upper ends of its turn intervals; C is a *witness* if some t ∈ T has a(C) ≤ t ≤ b(C). Write b = total weight of H.

**Hypotheses (all may be used).**
(H1) H has no witness. (H2) max(n, 15D − 29) ≤ b ≤ 15D − 7 and D + 9 ≤ n ≤ 15D − 14 (n ≥ 24 when D = 4; n ≥ 17 for D = 5, 6, 7; n ≥ 18 for D = 8). (H3) Every nonempty simple graph with fewer than n vertices carrying rows (vacant edge slots allowed, highs of unit cost) and without a witness has total weight ≤ 15(d − 2), where d = Σ_v max(0, 3 − deg v). (H4) Raising the row of any non-high vertex to a heavier row creates a witness; in particular every vertex with row (7, third [4,7]) lies on a cycle C with b(C) = t − 1 for some t ∈ T; every weight-1 vertex lies on a cycle with b(C) ∈ {t − 2, t − 1}; weight 3: b(C) ∈ [t − 4, t − 1]; weight 8 with third turn [3,8]: b(C) ∈ [t − 7, t − 1]. (H5) At a lightest port v (weight r_v < 15, active interval [l_v, r_v] on its two surviving edges): H − v has no witness; for every heavier row's active interval I, R_v + I meets T, where R_v is the union of the turn-sum intervals of simple paths between the two neighbours of v in H − v (including the two endpoint turns towards v); if the two neighbours are nonadjacent, R_v itself meets T; if adjacent, r_v ∈ {1, 3, 7} and t − r_v − 1 ∈ R_v for some t ∈ T, realised by a path other than their edge.

**Lemma 7.3.** For at least one lightest port v there is a simple path between its two neighbours in H − v whose turn-sum interval contains an integer of [t − r_v, t − l_v] for some t ∈ T.

(The lemma contradicts (H1): restoring v to that path gives a witness. So equivalently: the hypotheses are inconsistent.)

