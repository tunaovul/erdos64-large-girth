# All isolated small circles

Proposed proof with finite checks, 25 December 2026. Use Lemma 7.3 without units or highs. Let F denote the support of the cycles with upper sum below 64. Every rank-one component of F can be paid at its full rank cost 1472 under [DENSITY](../bridge25_series/highmetric/DENSITY.md). The choices work simultaneously on all such components with arbitrary row counts and active turns. They combine with the payments on disjoint components in [FREEBLOCKS](FREEBLOCKS.md) and [THREECOUNT](THREECOUNT.md). The main input is the split rule in [STAR2](STAR2.md).

Consequently, in this slice there must be a component of F involving either both lower and upper bands with edges outside the lower support, or more than one upper class. Indeed [FREEBLOCKS](FREEBLOCKS.md) treats every remaining component of rank at least two in the absence of those possibilities. The final comparison is as in THREECOUNT §6. The loss of at most 162 at rank one for S is covered by 116+70E and the S_int quotient has rank at least two. The earlier rules in S_int only contract regions with at least four exits, and this is maintained below.

## 1. Reduction to circular words

A component of F of rank one consists of just a circle. It has at least two exits, meaning degree-three vertices of H lying on it, by bridgelessness and the rank of H. Write m for the sum of the masses on the circle in TWELVE §1. Encode the rows by the following four symbols.

| symbol | row | mass | least upper | lower on circle | maximal difference of the two exterior lower ends |
|---:|---|---:|---:|---:|---:|
| 1 | three | 1 | 3 | 2 | 0 |
| 2 | seven or eight | 2 | 7 | 3 or 4 | 1 |
| 3 | fifteen, exceptional | 3 | 15 | 6 | 0 |
| 4 | fifteen, ordinary | 2 | 15 | 4 | 2 |

For each m in 5,9,10,17,18,19,20,21 let k be the largest dyadic at most m. Necessarily a≥2k+1 and b≤4k−1. Generate all circular words of total mass m with sum of least uppers at most 4k−1. Identify rotations and reflections, allowing both directions of every exterior turn throughout.

The 25 words with at most five vertices or at most two threes are P,p,H,I,J,T of THREECOUNT §1. Apply the previous isolated calculations cited there. Those local calculations use the absence of other small cycles on their own edges, which holds here because the circle is a component of F. Any exterior lift using one of its edges and not that circle has k at least 32. The same fact applies when other types of circle are treated simultaneously. For T use [TENS](TENS.md). The cuts of all these earlier cases fit STAR2.

Three more words, with three threes and three doubles at mass nine, are handled in §5. For all 1253 others the following single rule works.

## 2. Incidences and the circle opening

Use S only, leaving S_int unchanged. Partition the circle into two consecutive groups of positions and replace them by two vertices joined by an edge of nonnegative integral cost J. Use integer offsets y_i on the exterior incidences, giving actual signed value y_i+1/2. The new local signed sum less half the degree excess over two is

    1 + J + Σ_exits y_i.

If all exits belong to one group, just use that group and omit J. This only improves the payment. Conditions on single and double passages are those of STAR2, and a double passage uses two distinct exits of each group. An exterior lift using a contracted circle cannot be small since it uses an edge outside F. The two alternative arcs change the upper sum by at most 63, strictly less than a window jump. The disjoint reconnections at a double passage satisfy the same bound. Tree replacements on different components are independent.

By FREEBLOCKS §3 start at −1472−162(1+J) and add C_i−162y_i at an exit or P_i at a port. In symbol order the entries are

    C = (168, −156, −662, −662),     P = (563, 122, −480, −200).

In the actual band opening, cut one edge at a longest run of ports measured by total mass. This run is unavailable to later cycles. Add 184 per unit of its mass. For a soft seven or eight the combined entry with this discount is justified in FREEBLOCKS §3. Any guaranteed run of ports suffices for a lower bound. Nonnegative total proves the required payment.

## 3. Orientation-independent passage tests

Set f to the lesser of the number of symbols 2 and 2m−2k−1. Set e to the lesser of their number and 4k−1 minus the sum of least uppers. At most f of these positions are soft on the circle and at most e are eights. For each directed open arc use the interval from twice its mass minus min(f,number of doubles) to twice its mass for the sum of internal lower ends. Use the interval from its sum of least uppers to that sum plus min(e,number of doubles) for its internal upper sum. Here doubles are precisely symbol 2.

At an exit the possible pairs of exterior lower ends in decreasing order are as follows. For symbol 2 account for the soft and eight flags at each of the two ends of a passage and reject combinations above the limits f,e.

| row | hard on circle | soft on circle |
|---|---|---|
| three | 2,2 | |
| seven | 3,3 | 4,3 |
| eight | 4,3 | 4,4 |
| fifteen | 4,4 | 6,4 |

For a passage ij, let X_i,Y_i be these two ends in decreasing order and similarly at j. With a_1,a_2 the two upper estimates on the internal lower costs, the minimum full lower cost is at most

    min(X_i+X_j+min(a_1,a_2), floor((X_i+Y_i+X_j+Y_j+a_1+a_2)/2)).

The maximum upper cost is at least the exact upper weights of the two endpoints plus the larger of the two internal upper lower bounds. Thus obtain p_ij, an upper bound on w_ij−1 in STAR2, maximizing over the allowed endpoint flags. The single constraints are

    y_i+y_j+J [different groups] ≥ p_ij.

For the quadruple tests use the four exits in circular order i,j,k,u with i,j in one group, k,u in the other. For the separated pairs (i,k),(j,u) the two reconnections along disjoint arcs are (i,j),(k,u) and (j,k),(u,i), always traversed in the listed directions. For the separated pairs (i,u),(j,k) use only the first reconnection. Compute a lower bound l on the lower drop by the following operations.

* For each separated pair take the smaller of the two lower estimates on internal lower sums. Add both results.
* Subtract the minimum over available reconnections of the sum of their upper estimates on internal lower sums.
* Subtract the sum of the four last-column entries in §1 for possible changes of exterior turn.

For an upper bound g on the upper drop, sum the two larger internal upper estimates of the separated pairs, taking the maximum over the two arcs of each pair. Subtract the maximum over available reconnections of their internal upper lower bounds. The endpoint upper weights cancel exactly. Thus these bounds apply including at soft exits and ordinary fifteens.

Use S,T,R for sums of p on the two crossing pairings and the within-group pairing, respectively, and z for the sum of the four offsets. For the pairing of sum S, the requirements when S>z+3 are

    T ≤ z or R ≤ z−20,
    c = S−z−3 satisfies STAR2 (1) at its l,g.

Reverse S,T and use the appropriate different l,g for the other test. For searching, these are just lower bounds on z. The largest allowed positive c, with zero when none is allowed, equals

    max(0,min(20,2l−2,max(65−g,2l−40))) for g≤64, and 0 otherwise.

The final check reevaluates the inequalities directly at the exhibited offsets.

## 4. Certificates on partial exit sets

The program allrings.cpp uses two disjoint masks of fixed exits and fixed ports, initially both empty. All other positions are optional. It imposes the single and quadruple tests for every position except fixed ports. At each optional site it adds the lesser of the port and exit payments, and for the opening gain it uses only runs of fixed ports. Thus a certificate covers every completion of these masks. A mask leaving fewer than two possible exits may be discarded.

Candidate splits and offsets are chosen greedily. Every offset is at least −8, so quadruple lower bounds at most −32 may be skipped during search. In a successful certificate all pair and quadruple inequalities are checked, including the skipped ones. If no certificate is found at a partial mask, choose one optional site and recurse with each of the two possible statuses. The assertions require that every word be covered. The two runs reverse the word generation and placement orders. Margins are minimum payments beyond 1472 at accepted masks.

| mass | words in §4 | certificates forward | reverse | margin forward | reverse |
|---:|---:|---:|---:|---:|---:|
| 9 | 5 | 5 | 5 | 13 | 13 |
| 10 | 2 | 2 | 2 | 815 | 815 |
| 17 | 603 | 719 | 733 | 2 | 2 |
| 18 | 364 | 393 | 392 | 9 | 2 |
| 19 | 243 | 243 | 243 | 14 | 34 |
| 20 | 35 | 35 | 35 | 86 | 86 |
| 21 | 1 | 1 | 1 | 103 | 103 |

## 5. Six vertices

The words of mass nine and order six are 111222,112122,121212 up to symmetry. The smaller group tests here allow direct enumeration. The script ring_six.py takes the six possible oriented states at each symbol 2 from §3, with at most one soft and at most one eight. This leaves 40 choices on each word. Exterior turns at a port are fictitious and harmless. For each choice use every one of the 57 exit subsets of size at least two. Compute the exact costs on each arc. Use the same single and quadruple rules, now with exact drops, and allow both signed assignments independently as in TENS. The integer assignment is used only with at least four exits.

More explicitly let d be zero for S and one for S_int. Take incidence y_i+(1−d)/2 with y integral. The new local sum less half the degree excess is

    1 + J + Σ_exits y_i − d · (#exits)/2.

In the original circle the port scores are the active 2a−b. The exit score in S is one on a three and minus one otherwise. For S_int add half at each exit except at an eight where half is subtracted. With Δ and Δ_int the improvements, either zero if the corresponding contraction is omitted, the test is

    Σ d(v) + 92 · (maximum lower sum on a run of ports)
        + 162 Δ + 24 Δ_int ≥ 1472.

The d(v) here are the direct DENSITY entries. All comparisons use integers by doubling the signed savings. The program tries first a single-vertex contraction and then splits when needed, checking every inequality of the assignments it uses. All 6840 placements pass in both orders. The least margins for the three words in the order displayed are 22,2,22.

## 6. Reproduction

From this directory, with assertions enabled, run

    clang++ -std=c++17 -O2 allrings.cpp -o allrings_check
    for i in 1 -1
    do
        ./allrings_check "$i" > "allrings$i.log"
        python3 -IB ring_six.py "$i" > "ring_six$i.log"
    done

Together with the previous 25 isolated words this accounts for all 1281 circular words. This proves the isolated-circle assertion. No completeness of a greedy search is needed, only the displayed coverage by checked feasible assignments.
