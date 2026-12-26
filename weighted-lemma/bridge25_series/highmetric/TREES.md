# Two trees joined by paths, 25 December 2026

Metric rank lemma. It applies at all scales. No enumeration is used.

## Proposition

Let a finite subcubic graph of positive edge lengths consist of two disjoint trees and t≥2 pairwise internally disjoint paths joining the trees. The interiors of the joining paths miss both trees. Call the paths links, with labels 1 through t. A tree may consist of one vertex. Assume that for some real k>0 every simple cycle of length less than 4k lies in

    (k,4k/3) or (2k,8k/3).

Every cycle formed from two links and their connecting paths in the trees is required to be short, meaning in the first interval. Then **every simple cycle uses two or four links**, with four giving the second interval. The sum L of edge lengths satisfies

    L > kt/2 = k(q+1)/2,

where q is the cycle rank. If the shortest cycle has length g and every non-short cycle has length at least h, one may replace k in the weak form by min(g,h/2).

For unit edge lengths and integral k, the order of this connected graph is at least (k−3/2)q/2 + k/2 + 5/4. This follows from taking g≥k+1, h≥2k+1 and subtracting q−1.

## Binary coordinates

Discard hanging trees. The binary cycle space is parametrized by the even subsets of the labels. Each choice is realized by pairing the labels chosen arbitrarily and adding the two-link cycles for the pairs. The completion inside the trees is unique since forests have no cycles. A tree edge is present exactly when it cuts off an odd number of chosen labels. Write F(S) for the length of this even subgraph. All the claims about a subset of labels may be checked after pruning down to just those links and their spanning subtrees.

## Four labels

For four labels consider the three partitions into pairs. For each partition add the lengths of the two corresponding short cycles. This sum lies strictly between 2k and 8k/3. It equals F plus twice the common length of those cycles, where F is the length for the four labels. A tree edge can contribute to a common length only when it splits the four labels 2 against 2. All such edges within one tree give the same split, since two edge cuts of a tree are nested up to complementation. Each contributes to the two partitions different from its own.

Write x,y for the total lengths of 2-against-2 edges in the two trees. If one partition has no common length we already have F>2k. Otherwise the splits differ and the three sums are F+2x, F+2y and F+2x+2y. Subtracting the last from the first two gives F>4k/3. The length F must therefore exceed 2k, since the even subgraph is a cycle or has at least two cycles. Also F<8k/3 by any one partition.

## Six labels

Suppose the even subgraph with six labels is a single cycle. Within each tree it pairs the six terminal incidences by three disjoint paths, allowing length zero where two links meet. This follows by following the cycle in the tree. The two matchings together make a hexagon on the labels. Index the labels in that cyclic order. A tree edge splitting the labels 2 against 4 has as its smaller side one matched pair. Indeed it is unused, so the two labels there must be matched to one another. Similarly every 3-against-3 split contains a matched pair on either side since exactly one matching path crosses that edge.

Let R be the sum of lengths of edges with even split, omitting unused pendant material. Let F be the sum of lengths with odd split, including the six links themselves. This is the length of the proposed cycle.

* Sum F(S) over the six four-sets complementary to a consecutive pair on the hexagon. Each odd split contributes at most four times, since a nontrivial subset of a hexagon has at least two boundary edges. Every even split contributes twice by the matched-pair property. Thus 12k < 4F+2R.
* Sum F(S) over the six pairs at hexagon distance two. These edges form two disjoint triangles. An odd split contributes at least twice, since it cannot be a union of these triangles. For a split 3 against 3 this uses the matched pair on either side. Every even split contributes four times since its two labels are in different triangles. Hence 2F+4R < 8k.

Doubling the first comparison and subtracting the second yields 6F>16k. Yet F<4k by expressing the even set as the sum of three short cycles. This forbids a single cycle on six links.

## More links

Suppose a simple cycle uses 2r≥8 links, with 2r as small as possible subject to this inequality. In the first tree there are r disjoint passages of the cycle. Connect two of them by a path inside that tree avoiding all passages in its interior. Such pairs give a connected graph on the passages, by following paths in the tree. Each such path splits the cycle into two simple cycles, each with a positive even number of links less than 2r. These numbers add to 2r. By the six-link exclusion and minimality both counts are at most four. Thus r=4 and every connected pair of passages must be opposite on the original cycle. Opposites alone cannot connect all four passages. This proves the cycle classification.

The shortest cycle has length g. Take h a lower bound on all non-short cycles. Every even subset S gives a disjoint union of cycles, each paying at least min(g,h/2) per two links. Thus

    F(S) ≥ min(g,h/2) |S|/2.

For a uniformly random even subset every nonbridge edge occurs with probability one half, and each link occurs with probability one half. This proves the length bound. For the strict version take the finite minimum over two-link lengths and half four-link lengths, all greater than k.

## Application to a longest short cycle

Take a longest short cycle C in an arbitrary simple subcubic graph satisfying the windows of the proposition. Let c be its length and set d=c−k. Let Y be the union of C and all ears off C with **both** closures short. Then Y is a graph of the type in the proposition. This does not yet assert that Y contains the entire component of the short-cycle support.

The proof of the marked-arc assertion of WINDOW.md applies with real lengths, replacing g by k and δ by d and using strict bounds. In particular the starts of all such ears lie in one minimal arc A and the ends in a disjoint minimal arc B. For any two distinct ears P,Q, the sum with circle part the two near arcs between their starts and between their ends is a single short cycle. Each ear has length at most c/2 and strictly greater than k−c/2>d. If there are no ears take any two vertices of C for the two trees.

Ears with distinct starts and distinct ends cannot meet off C. A meeting point gives walks from start to start and end to end of total length at most c, whereas each walk contains a path of length greater than k−d, by closing on its corresponding short arc. But 2(k−d)>c. Ears sharing just the start have exactly a common prefix. To see this, suppose a portion of one ear outside the other has both ends on the other ear. Their union then contains the cycle formed by that portion and the intervening segment of the other ear. After removing those segments the remaining four tails, with multiplicity, have total length less than c−k=d. At either junction of the cycle one tail from each ear arrives. They cannot come from distinct vertices on C, as that would give a path between distinct vertices of C of length below d, closing on a shorter arc of C to a cycle below k. Hence both ends of the two ears must agree as unordered pairs. This rules out reunion for ears with distinct final vertices, and proves the prefix assertion. The shared-end case is symmetric. When both endpoints agree there is just one divergence and reunion since the union has length at most c and two independent cycles would cost more than 3k/2 by summing three nonzero even sets. The ears then share only a prefix and a suffix.

For ears with a common start, let p,q be their lengths and D the arc separation of their ends in B. The bounds on each by both its closing arcs give p+q+D≤c, by taking the arc going away from the gap of size D at either end.

In all cases the total common length of two distinct ears is less than d/2, by subtracting twice that length from p+q+D≤c in the single short difference of length greater than k. At each start the shared initial segments form a tree, since there is only prefix overlap there. At each end use the corresponding tree of final segments. These two systems are disjoint since each ear is longer than d and each shared portion has length below d/2. Adjoin them respectively to A and B. What is left of each ear is a link, together with the two open gaps of C as two further links. Every pair gives exactly C, a short closure, or the short difference using the near arcs, so the proposition applies.

Review status, 25 December 2026. This argument is refereed by a fresh Astra run only. See the [scope and corrections](../../bridge25_reviews/METRIC_2026-12-25.md).
