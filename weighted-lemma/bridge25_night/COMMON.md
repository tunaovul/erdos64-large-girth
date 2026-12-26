# Opening an edge shared by a family of 32-classes

Proposed extension, 25 December 2026. The setting and prices are those of [CLASS](CLASS.md), after the same openings at 8 and 16. Let a family mean a connected component of the positive-contact relation on the remaining 32-classes. A family is clean here if none of its edges belongs to an original cycle of scale at most 32 outside the family. All statements on the structure of contacts refer to the graph after the openings. In particular they do not require a clean family.

## A common edge

**Every family has an edge in all its classes.** We use the common-point and central tree structure of DEGREE_CLASS. The exclusion of three angles below is the integral estimate from [HIGH32](../astra64_close_V/round4/HIGH32.md). We give details since the present application concerns whole classes.

For at least two classes, take their common point $v$. If it is inside an edge we are done. Otherwise write $S_i$ for the set of edges at $v$ in class $i$. These sets intersect in pairs, because any two classes in the family have positive contact and their intersection is a tree containing $v$. Suppose there is no common edge. Take a minimal subfamily with empty intersection. For each member i there is an edge $a_i$ in all the other sets of the subfamily, missing from $S_i$. Choose three members and index them 1,2,3. Their three such edges are distinct. In class i take a pair cycle $C_i$ using the other two of these edges, possible by the two-point property applied just inside these edges.

Two of the cycles now share a single path from $v$ beginning with their one common chosen edge. Indeed the path property follows from DEGREE_CLASS and a cycle has just two incidences at $v$. The three paths are otherwise disjoint. Each cycle, after removing the two common paths on it, is an arc joining their far endpoints. These three arcs form a simple cycle. In the original mass metric let $c_i$ denote the three short lengths, $s_{ij}$ the three overlap lengths and $L$ the length of the sum cycle. Each $c_i$ is an integer from 33 through 39. Each two-cycle difference has length at least 65, since it is simple and the cycles belong to distinct classes. Therefore $2s_{ij}\le13$ and $L<120$ implies $L\le79$. We get
$$
      79\ge L=|C_i+C_l|+|C_j+C_l|-c_l-2s_{ij}\ge130-39-2s_{ij}.
$$
Thus every $s_{ij}$ is at least six and every $c_i\ge38$.

Such a $C_i$ must contain eight ordinary vertices, no fifteen and six or seven highs. Indeed let $U$ be the auxiliary length of DEGREE_CONTACT and t the high count. The mass is $4U+t-2f$ where f counts fifteens. At $U=7$ this is at most 35 and at nine there are only sevens. At eight we have $t+f\le7$ by the upper length bound. A fifteen therefore prevents mass 38. Each common path has edges of masses 2.5 and 4 only. Its length must be 6.5, with one edge of each type. Every $c_i$ is now 39 by the lower bound 65 on pair differences. Hence it has seven highs and only one ordinary-ordinary edge, whereas the two disjoint common paths on it require two. This proves the common-edge assertion.

## One opening saved for each additional class

Let a family consist of $s\ge2$ classes of sizes $k_i$ in labels. Choose a common edge e and one pair cycle $C_i$ containing it per class. Open e and delete one edge of each of the $k_i-2$ other labels, on the private portion beyond the central tree in DEGREE_CLASS. Precisely, only labels outside the chosen pair need such a deletion. All the pair cycles have been hit. These are all the short cycles. For the last assertion, an even subset of labels has a unique completion in the two trees. Every normalized link for three or more labels originally has length greater than $3/8$ of the scale by DEGREE_CLASS. Already four such disjoint link interiors exceed the short window. Trimming the links at the central tree changes none of the label selections.

This uses at most
$$
                       1+\sum_i(k_i-2)                               \tag{1}
$$
deletions. In particular the deletion bound is below the rank sum by $s-1$.

## Prices and the possible contacts of a low-high-count cycle

The sum $C_i+C_j$ is a simple cycle of U length at most fifteen. Indeed both lengths are at most eight unless one is a nine. In the latter case the common edge has U length one, and two nines would give a high-free cycle of U length at most sixteen, impossible since the sum has scale at least 64. At U length at most fifteen the sum needs at least five highs, with nine required at fourteen and thirteen at thirteen. These observations use $4U+t\ge65$.

Consequently in a clean family, just the distinct high incidences in the two chosen circles pay at least $10\cdot81/16=50.625$. This counts only incidences on the sum, without using any loss, surplus or degree excess. The incidences are unspent since the family is clean. In particular a family consisting entirely of singleton circles, with **arbitrary** contacts between them, pays strictly more than $32+3/4$ against the single deletion required by (1). This is simultaneous with the isolated classes of CLASS. In a clean family with more labels the same test wins whenever the number of distinct high incidences exceeds
$$
                      (16/81)\big(32(1+\sum_i(k_i-2))+3/4\big).
$$
Additional disjoint ordinary credits can only help.

Here are stronger restrictions on which pair cycles can meet. Let $C,C'$ be any two from distinct classes sharing an edge, and suppose C uses at most two highs.

* If C has no high it has U length nine. The contact is exactly one ordinary-ordinary edge. A longer contact would have length at least two in U since C is all sevens. Then the sum would have length at most thirteen and cannot have thirteen highs. The other cycle uses at least five highs.
* Otherwise C has length eight. If $C'$ is a nine use the preceding case with the roles swapped to get a contradiction. Nor can $C'$ be a seven, as the sum would have U length at most fourteen, and the total high count of the two inputs is at most nine. Equality requires seven highs on the seven, but then the contact uses a high, losing at least one from the count of nine. Thus $C'$ has length eight.
* A contact of length at least one in U now requires the sum to have nine or more highs. Equality at nine requires two and seven highs on the two inputs, with no high on the contact and no defect on the sum. This contact is a single ordinary-ordinary edge and both vertices are sevens by the upper bound on $C'$. At both vertices the exceptional turn is spent on the sum, so C takes two lower-three turns. This contradicts $a(C)>32$.
* Hence the contact in this case is one high-ordinary edge of U length one half. The other cycle must have at least $6-t(C)$ highs, by counting five on the sum. In particular distinct classes cannot have intersecting edges of two cycles with at most two highs each.

These conclusions place no bound on D and do not settle contacts involving higher-rank classes with few unspent incidences or those involving the early windows.
