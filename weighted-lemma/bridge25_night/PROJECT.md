# Projection of short cycles and the exceptional edge of a circle

Proposed, 26 December 2026. At least two highs, all ordinary rows heavy. Use [DEGREE_ALL16](../bridge25_unbounded/DEGREE_ALL16.md) with its structural inputs and [DEGREE_TRI32](../bridge25_unbounded/DEGREE_TRI32.md). Let J be the graph after just the initial openings, before any further deletions. In each earlier class these leave a spanning tree. Keep the original masses and U lengths.

## Preserving the exterior

Call the union of the original scale-8 and scale-16 cycles the early union. Every scale-32 cycle using an edge outside the early union projects to a scale-32 cycle in J with **exactly** its original edges outside that union.

To prove it, take the initial openings in order. At each initial deletion there is a cycle of scale 8 or 16 through that edge still intact. For a triangle this is immediate. For a circle it is the first deletion. For a bundle or theta take the arm being opened and the arm left intact. The shared edge in a pair of earlier classes is high to ordinary, and the ordinary-ordinary openings there do not affect the other class. If the running 32-cycle uses the edge, add that smaller cycle over the binary field. The resulting even set has mass at most $39+19=58$. In any simple cycle decomposition there must be a cycle containing an edge outside the early union, and every such cycle has mass at least 33. There can only be one such cycle. It is of scale 32 and carries exactly the exterior edges, so use it at the next step.

## Small high counts in a large class

A pair cycle in J with at most one high cannot occur in a class of at least four labels. With two highs the only possibility there is two arms of U length four between them.

Take four labels including the pair, retaining the two spanned trees. The argument in [CLASS](CLASS.md) applies since every pair remains short. A nine is excluded, and a seven needs five highs. Use [CENTRES](CENTRES.md) in the case of two high centres. An eight through both centres has no internal highs under the stated bound, and lengths four and four unless the path lengths are 5,4,4,3. A pair avoiding a centre also requires that exception to have length eight. In the exception at least seven internal highs are required. A 5,3 pair using both centres leaves at most six on the other two links. A 5,4 pair with one high centre leaves at most five, with at most one internal high on the pair. Both fall short.

For a side with two ordinary branches of separation one and the other side unsplit, the two length-seven pair cycles use the one high centre and need at least four internal highs each. Each label has U distance $7/2$ from its ordinary branch to the high and thus at most three internal highs. Every cross pair therefore has at least three highs. With different splits and an ordinary-branch side of separation one, the four-link cycle alternates with thirteen highs. Each split edge outside this alternating cycle is high-ordinary except possibly the single length-one path between the two ordinary branches. Consequently a U-eight cycle has at most one ordinary-ordinary edge, impossible with at most two highs.

## When a change of arc can change scale

Let X be a 32-circle without early edges, with at most one high, or with two highs on arms of U lengths three and five. Consider any exterior simple path between distinct vertices of X meeting X only at its ends. Both closures use edges of X, so both have scale at least 32. Their upper sums differ by at most 63. If the gaps differ, by [ISOLATED](ISOLATED.md) the smaller scale is 32. Its arc on X has original mass at most $13/2$, since adding X gives a cycle of mass at least 65. Call this a bad arc.

Project the smaller closure to Y in J. Its common edges with X are precisely that arc. The symmetric difference still has mass at least $66-13=53$. Therefore the two cycles are not adjacent. By the four-label result above the class of X has at most three labels, in which all distinct pair cycles are adjacent. Hence Y lies in another class. By [COMMON](COMMON.md) the arc is one edge, high to ordinary if X has a high and ordinary to ordinary otherwise.

**All bad arcs of X use one and the same edge.** More generally this holds for every edge of X in a different class in J. For one such class, if it met two edges of X, it would have a pair cycle through both, contradicting COMMON. Suppose two classes use different edges of X. They have positive contact by transitivity. Pick a common edge of those two classes and a pair cycle in each containing that edge and the specified edge of X. These form three short cycles together with X. The three pairwise contacts are nonempty paths and there is no common edge. The cycles do have a common vertex. Indeed by DEGREE_CLASS the contacts lie in a central tree and each chosen cycle meets that tree in its path on the central side. These paths pairwise meet and hence have a common point. The three-angle contradiction of COMMON now applies verbatim. Its proof uses just these three cycles, their path intersections and their long differences.

The only data needed from a bad arc in the original graph are its endpoints, its fixed exterior path closing it to a 32-cycle, and the fact that no other edge gives such a change of gap. The projected cycle is used just to establish this restriction.
