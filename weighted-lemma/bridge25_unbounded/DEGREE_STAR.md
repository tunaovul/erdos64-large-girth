# A signed reduction with one extra vertex per region

**Proposed lemma, pending review.** This is an alternative to merging high vertices. The reduced graph keeps the original highs. An arbitrary number of regions may meet a high, and a region may have several disjoint pairs of high contacts with relatively expensive passages. The proof does not require a forest of regions. It does require at most one common high between any two regions.

## 1. A cycle lemma on a graph with stars

In a finite undirected multigraph distinguish some vertices as centres and some as highs. A centre $B$ has a set $T_B$ of high contacts. For each $h\in T_B$ there is one designated edge $Bh$, called a spoke. No other edges are called spokes. Distinct centres have at most one contact in common. Spoke edges have integer costs $s_{Bh}$. For every spoke of positive cost at $B$ choose a partner $u\in T_B$ lower than $h$ in one **global** strict total order of the highs. No partner is needed for zero or negative costs.

The ordinary weight of a cycle is the sum of edge costs plus any nonpositive integer multiples of binary linear functionals on edge sets, evaluated as zero or one. Costs on edges other than spokes may be arbitrary integers. For a simple cycle $C$ form its adjusted cost by taking the ordinary weight and subtracting the following bonus on each used positive spoke $Bh$:
$$
             2s_{Bh}-1
$$
if its partner $u$ is absent from the cycle and no other centre on the cycle has $u$ as a contact. Subtract zero otherwise.

Call a cycle resolved if both of these properties hold.

* Whenever a centre and one of its contacts are both on the cycle, the corresponding spoke is used.
* Every high off the cycle is a contact of at most one centre on the cycle.

**Lemma.** If each resolved simple cycle has adjusted cost at least three, every simple cycle has adjusted cost at least three.

There are two cuts. At a visited high $h$ with a visited centre $B$ whose spoke $Bh$ is unused, add this chord to each arc of $C$ between its ends, forming two simple cycles. At an absent $h$ with two visited centres $B,D$ having that contact, add the path $B,h,D$ to each arc between $B,D$. In both cases the children are smaller in lexicographic order on the number of nonspoke edges and the number of centres. Indeed if a child retains all nonspoke edges, the other old arc consists solely of spokes. In the first cut it cannot just be the chord itself, so contains another centre internally. In the second cut it cannot run through a single other common high by the intersection assumption. Again it contains a further centre. Thus induction is legitimate, including in multigraphs.

Existing bonuses cannot be lost. An old edge remains in one child and no new centre is introduced. The only newly visited high in the second cut was already a contact of two centres of the parent, so could not have been an absent partner earning a bonus. Also the sum of negative binary terms does not increase since the two edge sets add to the old set modulo two.

Take any cut using only nonpositive spokes first, if possible. Its increase in the sum of costs is at most zero, giving the conclusion. Otherwise take a lowest high $h$ allowing either cut, and perform one there. Each inserted positive spoke $Bh$ gains its bonus in at least one child. To see this, let $u$ be its partner. Since $u<h$, no cut was possible at $u$. If absent in the parent, $B$ was the only centre there with contact $u$, and no new centre appears. If present, $Bu$ and every other spoke from a visited centre to $u$ were used. Just one child contains $u$. In the other child the only centre that can still have $u$ as a contact is $B$. Indeed any other such centre retained without its old spoke to $u$ would have to be the second split centre $D$. This would give two common contacts $h,u$ to $B,D$, excluded by hypothesis.

Each positive spoke consequently costs at most $2s_{Bh}-(2s_{Bh}-1)=1$ in the sum, and there are at most two inserted spoke types. By induction the parent costs at least $6-2=4$. This proves the lemma. As usual, ordinary weight dominates adjusted cost and the nonpositive binary terms permit edge-disjoint cycle decomposition, so every nonzero even set has ordinary weight at least three.

## 2. Replacing a region

Use the heavy-row setting and the corrected [signed lemma](../bridge25_reviews/SIGNED_2026-12-25.md). Take connected regions in $H$, edge-disjoint, with their ordinary vertices disjoint, and at most one common high between any two. All their highs are retained as contacts. An edge outside the region incident with one of its ordinary positions is an exit, recorded at that position. For the applications each ordinary position in the region has at most one such incidence. No restriction is placed on the degrees of the retained highs.

Replace each region by a centre with its spokes and move all its ordinary exits to the centre. Keep every edge outside the regions, allowing loops. Nonspoke incidences keep their old half-integer charges except at a moved exit, which now gets $1/2-c_i$ for a specified integer discount $c_i$. One may give nonpositive terms to XORs of exit coordinates or of other retained coordinates when justified by the passage bounds. Spoke costs are absolute integer edge costs, including both ends.

Here is a sufficient local test in the case of disjoint pairs of possibly expensive high-to-high passages. Orient every such pair by the same global order, assigning a positive cost only at its larger endpoint. Other spokes have cost at most zero. At an ordinary exit $i$ take local cost $s_i=-c_i$. For a passage between two different locations $i,j$, the required upper bound for the combined score of the routing options is
$$
      1+s_i+s_j-\sum_{\substack{\ell=i,j\\ s_\ell>0\ \text{spoke}\\
                       \text{partner of }\ell\text{ not the other terminal}}}
                (2s_\ell-1),
$$
including both terminals, with any applicable local negative XOR corrections also added. Here and below a passage bound using separate extrema means that the lifts with the fixed exterior are in one common dyadic gap, or satisfy a stated overlap argument. The score is twice the smallest lower sum less the largest upper sum. A single high visit using no spoke needs just its own unit.

Indeed on a resolved cycle each centre occurs at most once. Any high of its region on the cycle has to be a used spoke contact there. Any high of the region off the cycle is available to that centre alone. Consequently independent choices of all local routes give simple lifts, even if a route uses highs not among its terminals. A high where two regions concatenate is counted twice in the local bounds, so remove one unit there. Equivalently each local endpoint starts with half a unit, as seen by adding the assigned edge costs along a chain of passages. At a used positive spoke whose partner is not the other terminal, the partner is absent and available exclusively. Thus the local test gives precisely the adjusted-cost comparison. Varying one local route at a time, a common-gap or overlap argument yields cost at least three by H1. Section 1 now applies.

For example, if all distinct high pairs except a matching permit actual score at most $-7$, and the exceptional pairs permit six, take costs $0,5$ on each exceptional pair and zero at the other highs. A positive spoke with a different partner in the passage then has effective cost $5-9=-4$. Two such costs give the exact bound $1-4-4=-7$. If the exceptional comparison gives five, costs $0,4$ suffice with effective positive-end cost $-3$. The ordinary exits must still pass their own tests at these effective costs. One can use a different cost per pair.

## 3. Parity, rank and gain

An old even set projects to an even set by retaining all exterior coordinates and giving each spoke the old parity of incidences directed into the region at its original high. The centre equation follows on summing the region's ordinary equations. In particular incidence XORs using these parities are preserved. A high with at least one exterior incidence has a nonzero spoke, by combining that incidence with any interior incidence on a cycle using connectivity off the high. Every exit remains nonzero by projection. Zero functionals with negative coefficient must be omitted from total gains, while ignoring a positive cost on a bridge only strengthens the resulting estimate.

Replacing a region of rank $r$ decreases the rank by $r$. Indeed a connected region with $H_B$ highs and $n_B$ ordinary vertices has $H_B+n_B-1+r$ edges. It is replaced by $H_B$ edges, and $n_B-1$ vertices are lost. The reduced graph remains connected. Verify positive remaining rank separately when applying the lemma.

Write $O_B$ for the original signed contributions of the ordinary vertices of the region, using the actual scores at ports. The gain credited in the lower bound for $S$ is
$$
             H_B-1+O_B+\sum_i c_i-\sum_{h\in T_B}s_{Bh},
$$
plus the absolute values of any additional nonzero negative terms. This formula assumes nonzero coordinates for negatively priced spokes. For its derivation, the sum of the original ordinary incidence weights equals $O_B$ plus half the number of ordinary cubic positions. The old internal high incidences contribute half a unit each. Subtract half the number of moved exits before applying their discounts. By the degree formula the remaining half-unit total is $H_B-1+r$. The rank change removes $r$ from the gain, proving the expression. If the final rank is positive, the resulting signed inequality is $S\ge3$ plus the sum of these gains.

## 4. Using cut pairs

One may in addition use the special cut-pair operation of CUTPRUNE on separate balanced six-cycles. Require their ordinary sets disjoint from every other region. Do the initial cut-pair replacements with the virtual edges still present, then the stars, then remove the cut-pair virtual edges. Equivalently the centre lemma applies in the graph with these virtual edges removed. The two bypasses of CUTPRUNE still project since every star region is connected and wholly on one side of each pocket cut. The two cut edges themselves are retained. Distinct highs are retained. The bypass construction of CUTPRUNE §2 can also be run before star projection, and then projected. Thus nonvirtual nonbridges survive as before.

The pocket-side bypass closed by the old virtual edge uses only the contacts at the same two physical highs on the outside. No spoke and no moved exit of an exterior star occurs there. The bypass avoiding the pocket similarly avoids any spoke or exit of a star in its interior. These are the two vanishing tests of DEGREE_JOINT for preserving nonzero XORs local to one star, and apply at each deletion. In a resolved cycle use the direct lifts of the cut-pair edges first. The pocket switches only omit highs at which both incidences were attached to the cut-pair six-cycle itself. No new high is needed for a pocket switch. Hence no new collision with the star routes is introduced. The pocket separation still holds after any independent route choices inside those stars. This justifies the CUTPRUNE scores in the resolved-cycle check.

This argument deals only with the special cut-pair operation. It does not require using the older random two-colour rule for ordinary uncut bundles.
