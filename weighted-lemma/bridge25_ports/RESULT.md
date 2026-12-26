# Adjacent threes and port separation, 25 December 2026

**PROVED, refereed by a fresh Astra run only (astra64_ref_portgap25, 25 December 2026).** In a high-free instance of Lemma 7.3 with every row of weight three, any two ports have distance at least three. Moreover the only remaining orders are

    n = 5D − 8 or 5D − 6.

In particular the subdivision of the cubic kernel is a matching of once-subdivided edges. This removes the adjacent-port boundary from the uniform case of the thread reduction. It leaves the existence of such kernels open. The edge-deletion application below came from the nonlinear subagent.

## A local replacement

Let J be a simple subcubic graph without a witness, with all rows of weight three. Let p,x be adjacent vertices of degree two and let a,p,x,b be the resulting path. Its four vertices are distinct since a triangle has interval [6,9] containing 8. Replace p,x by one vertex r of degree two between a and b, giving its active turn [4,7]. Change the row of a to weight one. Each of these assignments is legal with vacant slots. The result is simple, has one fewer vertex, loses one unit of total weight and has deficiency one less than J.

Every cycle avoiding r occurs in J and loses at most one unit of lower sum, with no increase at the top. A cycle using r uses a too. Replace the passage through r by the old passage through p and x to obtain a simple cycle in J. In the forward direction the three old contributions from a,p,x sum to [6,9], replaced by [5,8]. Thus for every new cycle the upper sum has not increased and the lower sum has fallen by at most one. The old lower sum is even. The extra integer, if any, is odd. No new cycle can witness an even target.

For clarity, J can already have missing edges. The replacement uses no connectivity or cut property and does not require a or b to be cubic.

## Three applications

Let E = 3n − 15(D−2). The degree sum gives n ≡ D modulo two. By (H2), E is a positive multiple of six at most 23, hence is 6, 12 or 18. The graph H is subcubic with deficiency D.

1. If two ports are adjacent, apply the replacement directly to H. The smaller nonempty graph has weight 3n−1 and deficiency D−1, exceeding the (H3) bound by E+14.
2. Suppose p,x,q is a path with distinct ports p,q. The first application makes x cubic. Delete q. The two neighbours of q each lose one incidence, so the deficiency is D+1 and the weight is 3n−3. The surviving p,x are adjacent of degree two. Apply the replacement to this graph. Its output has order n−2, deficiency D and weight 3n−4, exceeding the (H3) bound by E−4 > 0.
3. Fix any port p, take a neighbour x and delete just one of the two other edges at x. Both ends of this deleted edge have degree at most three before deletion, so the deficiency becomes D+2. Now p,x are adjacent of degree two. Apply the replacement. The output has order n−1, deficiency D+1 and weight 3n−1. Its excess E−16 rules out E=18.

All auxiliary graphs have positive order by (H2). Deletions preserve absence of a witness. This proves the asserted distances and the two orders. Suppressing all ports is simple since loops would require a repeated neighbour and parallel links would imply a triangle or a square. Both are forbidden by (H1) on threes. Distinct ports have disjoint neighbour pairs, so the edges created form a matching.

## Two extensions

**PROVED.** In a high-free light graph with arbitrary unit and three rows, the same replacement works for a,p,x all of weight three and p,x of degree two if every cycle of J containing a has an even number of unit vertices. This is precisely the parity needed at the only cycles whose lower sum decreases. It suffices to test this condition in the graph J after any preliminary deletion. The three deficit and weight calculations above remain valid when the specified changed or deleted vertices have weight three, with 3n replaced by the original weight and with the respective strict excess thresholds E > −14, E > 4 and E > 16.

**PROVED.** If two adjacent ports both have unit weight in the light case, there must be a cycle through them on which the number of unit vertices is not 2 modulo 3. Replace the pair by one degree-two three-row, raising the top by one and preserving the lower sum. The graph is simple. If two adjacent ports shared any further neighbour in H, removing that neighbour would separate the two ports from the other vertices, since n>3. This contradicts 2-connectivity and covers a common high neighbour too. Its deficiency drops by one, so (H3) forces a witness. On the lifted cycle of order k with i units we must have 3k−2i+1 equal to a target. A power of two is not divisible by three, proving the assertion.
