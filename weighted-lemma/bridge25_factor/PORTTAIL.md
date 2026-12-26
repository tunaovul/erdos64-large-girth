# Port priority and the tail for arbitrary nonunit rows

Proof, 25 December 2026. Assume Lemma 7.3 without highs or unit rows. Use the first-band inequality of bridge25_series/highmetric/HALF.md and the signed rank bound of general_astra/RANK.md. Paths starting with bridge25 or general_astra are relative to context/Erdos64.

**Conclusion.** At least one cycle has prescribed dyadic scale k≤16, i.e. b(C)<64. No restriction on the numbers or active turns of 7,8,15 is needed. An explicit inequality for an initial opening of the earlier scales is given below.

## Actual turn metric

Write C_r and P_r for the counts of cubic vertices and ports of row r in H. For r=7,8,15 use superscripts + and − on port counts for the larger and smaller active lower ends. Thus P_7^+ is the number of ports with [4,7]. Put E=b−15(D−2)>0. For each cycle choose k dyadic with 2k<a(C)≤b(C)<4k, possible by H1 and b(C)≥9. Give every turn its actual lower end divided by two. The resulting metric is additive on edges, using these positive incidence lengths at a cubic vertex.

| row | incidence opposite the exceptional pair | other two incidences, each | assigned mass |
|---|---:|---:|---:|
| 3 | 1/2 | 1/2 | 1 |
| 7 | 1/2 | 1 | 2 |
| 8 | 5/4 | 3/4 | 2 |
| 15 | 1/2 | 3/2 | 3 |

At a port take the active lower end divided by two as its mass and split this equally between the two incidences. Write M for total assigned mass. Every edge gets the sum of its two incident lengths. A cycle has length m=a(C)/2 with k<m≤b(C)/3<4k/3 by the row table. This construction needs no expansion of the fifteens.

For any union of cycles of rank r with c nonempty connected components, let M' be the assigned mass of its vertices. A vertex of degree two in the union costs at most its mass. A trivalent vertex uses its mass plus 1/2, except that an eight uses its mass plus 3/4. In particular a cubic fifteen costs 7/2, including its two long incidences, and its excess over three is 1/2. Since there are 2(r−c) trivalent vertices, the total edge length is at most

    M' + 3(r−c)/2.                                             (1)

## Priority opening and the geometric sum

Suppose first that all cycles have k≥K, for a dyadic K≥4. Open each successive band k_i=2^i K to a spanning forest of its current cycle support. Write r_i for the rank lost and c_i for the number of nonempty components of that support. For the opening, repeatedly delete one edge on a remaining cycle in this fixed support, choosing an edge at an original P_7^+ port whenever such a cycle through one is available. Each deletion counts one rank, with no change in component count of the whole graph. A deletion on an original P_7^+ removes this port from all subsequent cycles, since its original degree is two. Record g_i such deletions and h_i=r_i−g_i other deletions. Each of the latter uses a cycle avoiding all original P_7^+ ports. They may be cycles of later bands in the same support.

Thus the h_i cycles chosen across all bands are independent in the graph H with all original P_7^+ ports removed. Indeed each chosen cycle contains its own deleted edge while all subsequent cycles avoid that edge. Let Q be the rank of that graph. Then Σh_i≤Q. At the start of band i the mass in the support is at most M−2Σ_{j<i}g_j since each lost port was distinct and carried mass two. By (1) and HALF,

    k_i r_i/2 ≤ M−2Σ_{j<i}g_j + 3(r_i−c_i)/2.                 (2)

This also holds for empty bands. Sum after multiplying by 2/k_i, including all empty bands after termination. Each earlier g_j costs 4g_j/k_j in the sum because Σ_{i>j}1/k_i=1/k_j. With q=q(H)=Σr_i,

    q ≤ 4M/K + Σ_i (3h_i−g_i−3c_i)/k_i
      ≤ 4M/K + 3Q/K.                                           (3)

For (2), in each current graph the cycles remaining from the previous opening all lie in this or later assigned windows. No deleted edge can create a cycle. Thus the hypotheses of HALF are reproduced at each step.

## Signed estimate in the graph avoiding positive seven ports

Use the incident contributions in general_astra/RANK.md. For a subgraph formed of the union of all cycles, discard isolated vertices and split into components. In each component use the original cubic half-incidences at trivalent vertices. At a degree-two vertex use its actual score 2l−r for the surviving lower end l and row r, split as half-odd-integers. This is valid also for a former cubic vertex. All edges receive integer weights, and every cycle has weight at least 2a−b≥3. Define the signed score S of a component by summing weights and subtracting one half per trivalent vertex. For rank r'≥2 the signed rank bound gives S≥4. For rank one the component is a single cycle, giving S≥3 directly. These assertions use bridgeless connected components, since each of their edges lies on a cycle.

Apply this construction after removing P_7^+ and discarding all remaining edges outside cycles. For a component with X=2r'−2 trivalent vertices, count original vertices present there with a prime. Then

    3 ≤ S ≤ 2C'_3 + C'_7 + P'_3 − X.

Indeed a trivalent vertex contributes 1,−1,−1,−9 for rows 3,7,8,15 respectively. Degree-two contributions are at most 1,1,0,−3 in the same order. Every remaining original port seven contributes −1. Thus 2r'+1≤2C'_3+C'_7+P'_3. If there are t nonempty such components we obtain

    2Q + t ≤ 2C_3+C_7+P_3.                                     (4)

No rank was lost in pruning off edges outside cycles. The empty case is allowed.

## Combining the two inequalities

For K=32, (3) and (4) give

    1200q ≤ 150M + (225/4)(2C_3+C_7+P_3−t).                    (5)

Now apply the signed estimate to H itself, of rank q≥2. Write s_v for the signed score at v. Then Σs_v≥4. Let δ=225/4 and β=150. By q=1+ΣC_r/2 and b=15D−30+E,

    1200q = Σ_v B_v + δE + 1200−30δ + βΣs_v
          ≥ Σ_v B_v + δE + 225/2,

where B_v is 600−δr−βs_v at a cubic vertex and δ(15−r)−βs_v at a port. Compare with the individual contributions F_v on the right side of (5) before subtracting δt. To keep all entries integral the table uses units of 75/4.

| vertex | B_v | F_v | B_v−F_v |
|---|---:|---:|---:|
| C_3 | 15 | 14 | 1 |
| C_7 | 19 | 19 | 0 |
| C_8 | 16 | 16 | 0 |
| C_15 | 59 | 24 | 35 |
| P_3 | 28 | 11 | 17 |
| P_7^+ | 16 | 16 | 0 |
| P_7^− | 32 | 12 | 20 |
| P_8^+ | 21 | 16 | 5 |
| P_8^− | 37 | 12 | 25 |
| P_15^+ | 24 | 24 | 0 |
| P_15^− | 56 | 16 | 40 |

The nonnegative differences contradict (5).

## Exact residual test after an initial opening

More generally let an arbitrary initial sequence of nonbridge deletions remove rank R leaving only cycles with k≥32. Let L be the original assigned mass now absent from every cycle, and Q' the rank of the remaining graph after removal of the original P_7^+ ports. Let Y=2C_3+C_7+P_3−2Q', nonnegative by (4). Then the same calculation requires

    64R ≥ 8L + 3Y + 3E + 6 + C_3 + 35C_15 + 17P_3
            + 20P_7^− + 5P_8^+ + 25P_8^− + 40P_15^−.             (6)

To sharpen this, add 8(Σs_v−4) on the right. The coefficient 64 is 1200 divided by 75/4. The same derivation works with every additional valid saving in Σs_v, including contracted signed estimates if their hypotheses are checked separately. The exact sum in (3) also permits adding

    Σ_i (2g_i+6c_i)/2^i

to the right of (6), and 6Σ_i(1−2^(−i))h_i for delayed nonport deletions. These are nonnegative. In particular (6) specifies the size of a sufficient improvement in the early-rank estimate without imposing any bound on the number of heavy rows.

Review status, 25 December 2026. This argument is refereed by a fresh Astra run only. See the [scope and corrections](../bridge25_reviews/METRIC_2026-12-25.md).
