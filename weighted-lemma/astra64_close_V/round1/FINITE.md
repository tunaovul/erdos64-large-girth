# Finite rank bounds

## PROVED — Setup

Write $q=m-n+\#\text{components}$ for cycle rank, including $q=0$ for the empty graph. All graphs in this note are finite, simple and subcubic, with cycle lengths in $\mathcal A=\bigcup_{k=4,8,16,\ldots}(k,4k/3)$. Equivalently every cycle of order $a$ avoids the targets in $[2a,3a]$. An edge of a cycle can be deleted at a cost of one rank. All other deletions of edges cost at most one rank. A subgraph cannot have larger rank than its host.

## COMPUTED — Components for cycles up to order ten

Let $U$ be the union of all cycles of lengths 5, 9 or 10. Each nonempty connected component of $U$ has one of the following ranks and orders. The last column counts isomorphism types summed over the listed orders.

|Rank|Orders|Count|
|---:|---|---:|
|1|5,9,10|3|
|2|11,13,14,17,18|5|
|3|15,19,21,22|11|
|4|23,25,26|22|
|5|27|5|

In particular $q(U)\le |V(U)|/5$. See c10a and c10b for the diameter breakdown and totals. Commands from the workspace root are
~~~sh
python3 -I work/clusters.py 5 10 1
python3 -I work/clusters.py 5 10 2
~~~

## PROVED — Completeness test for the component enumeration

Begin with each of the three cycles. From a connected graph already built, try every ear with distinct degree-two ends and new internal vertices that makes a cycle of length at most ten. The only new cycles are the ear with a simple path between its ends. Check every such path against the exact allowed orders. For endpoints at distance $a$, it suffices to try lengths up to $10-a$ for these additions. The program also tries lengths through 4 even if $10-a<4$, and reports an exception if such an ear passes the cycle tests without adding a cycle of length at most ten.

If the current graph is properly contained in a target component, there is a short cycle touching the graph and adding an edge by connectedness of the union. The graph has minimum degree two so touching implies a shared edge. A single excursion off the graph gives an ear of the kind enumerated. With at least two excursions, at most nine edges are new, so one excursion has length at most four. It gives an enumerated extension or an exception, and there were zero exceptions. Isomorphic intermediate graphs can be merged since all feasible extensions are tried. Hashing only selects a bucket for actual isomorphism checks. The two visits order starts, endpoints and lengths oppositely. The first uses a stack and direct order windows, the second a library simple-path generator and direct powers in the interval. The theta with lengths $2,3,7$ is a positive control (row of order 11, rank two), also checked in check.py. This argument uses no search results for cap 21.

Deleting the non-tree edges of a spanning forest of $U$ removes all cycles of orders below 17 from the full graph. This costs exactly $q(U)$ in rank since each deleted edge has a detour in that forest.

## COMPUTED — Terminal costs

For $k=16$ and $1\le r\le8$, or $k=32$ and $1\le r\le5$, every graph of girth at least $k+1$ and rank at least $r$ needs at least
$$
 N_k(r)=k+1+(r-1)k/2
$$
vertices. For all higher powers of two we use this formula only for $r=1,2$, where it is elementary.

The connected cubic simple kernels generated, and counts after excluding bridges, are

|Rank|All|Bridgeless|
|---:|---:|---:|
|3|1|1|
|4|2|2|
|5|5|5|
|6|19|18|
|7|85|81|
|8|509|480|

Use
~~~sh
python3 -I work/lp.py 1 8
python3 -I work/lp.py -1 8
~~~
Logs lpa and lpb give the two orders. The initial UNRESOLVED line in each is the intended positive control with a looser bound of 40 on the sum of the six thread lengths of a $K_4$. There really is a feasible integer graph below 40. Put lengths $1,8,1,8$ around a square and 9 on both diagonals. Its triangles have length 18 and the other cycles have lengths 18,20,34. The graph has 34 vertices and 36 edges. It is checked by check.py as well. Every actual exclusion must finish with the corresponding DONE line.

## PROVED — Reduction and verification of the terminal computation

Delete edges if necessary to get rank exactly $r$. Induct on rank, starting with a cycle. Removing dangling trees preserves rank. With at least two cyclic components after discarding bridges the smaller ranks add up to $r$ and the individual bounds sum to at least $N_k(r)$. Otherwise work in the single bridgeless component. With rank at least two, suppress all degree-two vertices there. The cubic multigraph has $2r-2$ vertices, $3r-3$ edges and no loop (a loop at a cubic vertex forces a bridge). A pair of parallel edges represents a cycle, so the longer of its threads has length at least $k/2+1$. Removing that thread including its internal vertices drops the rank by one and saves at least $k/2$ vertices. This covers rank two as well.

It remains to handle simple cubic kernels. Start with one vertex and fill a chosen incomplete vertex with all possible subsets of available old neighbors and as many fresh vertices as needed. Reject states exceeding the desired order. Connectedness makes this complete, since every unseen neighbor in a completion can always be given a fresh label, and a finished component cannot grow. Exact isomorphism checks can merge equivalent states. The search orders change the vertex filled and the order of the choices. For each relevant kernel, compare the simple cycles edge for edge with the connected nonzero supports in the binary cycle space. This second description holds since an even subgraph has maximum degree two.

Let $m_0$ count kernel edges. Write $1+x_e$ for thread lengths, with $x_e\ge0$ integral. The desired lower bound on their sum is $M=N_k(r)+r-1$. Start by requiring every cycle length to be at least $k+1$. Branch on a cycle and $p\in\{k,2k\}$ by requiring length at most $\lfloor4p/3\rfloor$ or at least $2p+1$. Both choices together cover all allowed lengths. The program can ignore any other forbidden lengths for this relaxation.

Every pruning step has an integer verification. For the current inequalities $Ax\ge b$ a floating-point LP suggests nonnegative integer multipliers $z$ via rounding. Put $h=\max(1,\max_j(z^T A)_j)$. The branch closes only upon checking
$$
 z^T b>(M-m_0-1)h .
$$
Indeed $h\sum x_e\ge z^TAx\ge z^Tb$, so a smaller total thread length is impossible. The entry bounds in the code, $|A_{ij}|\le1$, $\sum z_i<10^{11}$ and $|b_i|<500$, keep the checked dot products in signed 64-bit range. The LP's artificial variable is used only to find multipliers or select a branch. No approximate feasibility or infeasibility test certifies an exclusion.

## PROVED — Using the two computations

After the first deletion stage for $U$, use WINDOW.md successively for $k=16,32,\ldots$. Put $t=8,5,2$ for $k=16,32,\ge64$ respectively, and let
$$
 w_k=k-\lceil\lfloor4k/3\rfloor/2\rceil.
$$
Each deletion in that stage removes at least $w_k$ vertices from its current short-cycle union. If $r$ deletions are still to come at this stage, that union has rank at least $r$ because the cycles selected later are all in it and are linearly independent. Indeed each selected cycle uses an edge that no later cycle uses. Therefore the final $\min(t,r)$ deletions need a terminal union of order at least $N_k(\min(t,r))$. Earlier deletions each cost $w_k$ more. Thus the stage contributes at most $B_k(n)$, the largest nonnegative $r$ that is zero or satisfies
$$
 N_k(\min(t,r)) + w_k\max(0,r-t)\le n.
$$
This bound holds even using the size of the support at the start of the stage instead of $n$.

## COMPUTED — Finite bound for V

Let $F(n)=\lfloor n/5\rfloor+\sum_{k=16,32,\ldots} B_k(n)$. Then $q\le F(n)$, and $F(n)\le 2n/5$ through $n=107$. At 108 the arithmetic bound is 44, above $2n/5$. This last test is a positive control for the boundary calculation, not an example graph. The check in sizes.py uses both the inverted formula and a descending search in the defining inequality, with the orders of $n$ reversed.

## COMPUTED — Extending V to order 128

This uses the overlap table of RESULT.md. Suppose V fails. Choose a connected counterexample of minimum order $n$, then minimum size. It has no bridges by additivity of rank and has $q=\lfloor2n/5\rfloor+1$, since otherwise we could delete a nonbridge edge. Its minimum degree is two. Put $d=n+2-2q$ for its number of degree-two vertices.

Let $p$ count pentagons and $h$ count degree-two vertices on them. The pentagons are pairwise disjoint. Indeed two distinct pentagons meeting in the subcubic graph would share an edge and have nonempty even symmetric difference of even size at most eight. No such union of allowed cycles exists. Each pentagon contains at most two degree-two vertices. Otherwise it would have at most two outgoing edges. Removing it would then lose at most two rank and five vertices, contradicting minimality on the remaining components. The graph is larger than a pentagon by the earlier bound.

For $p>0$ there are at most $p-1$ edges directly between distinct pentagons. Otherwise their contraction gives a cycle (possibly a pair of parallel edges) visiting $j$ pentagons and no other vertices. Its lifts by choosing the arc inside each pentagon independently range from a length at most $3j$ to one at least $4j$. Changing one arc at a time from short to long increases the order by at most three. This cannot cross from one allowed window to the next, since the smallest jump between windows is four. Within a window the ratio of largest to smallest order is strictly less than $4/3$, again impossible. There are also no chords of a pentagon. Thus at least $3p-h+2$ edges join pentagons to other vertices.

Let $a=q(U)$ for the order-at-most-ten union of RESULT.md, and write $v$ for the order of the residual 17–21 support after choosing the trees below. Put $\ell=n-v$. Two inequalities are useful, with $e$ counting edges having neither end on a pentagon.
$$
 8a+h\le n+2\ell+3p,\qquad e\ge 5(a-p).
$$
For the second, overlap.py verifies the inequality internally in every component of $U$, which suffices. For the first, use its table row by row. There is at most one pentagon per component. For orders 9 and 10 there is none. Outside orders 5, 11 and 15 the table even gives $8a_L+2\le s+2(s-v_L)$ for the other rows, where $s,a_L,v_L$ are component order, rank and residual order bound. At order 15 we have a pentagon and $8\cdot3+2\le15+2(15-8)+3$. For an isolated pentagon component with a degree-two vertex, delete an edge incident to such a vertex so it becomes a leaf. Then $v_L\le4$, enough for both one and two degree-two vertices. For order 11 the component consists of three paths of lengths $2,3,7$ with the same ends. In the path-union calculation no exterior excursion can use a vertex of degree two in the original graph as an endpoint. Excluding each possible set of $j=1,2$ such pentagon vertices from the endpoint list, overlap.py finds $v_L\le10-j$ (the portloss rows). The same bound with $j=0$ is in the main table. Hence $8\cdot 2+j\le11+2(1+j)+3$. The choices are independent across the components.

When $p>0$, the degree sum off the pentagons gives
$$
 2e\le 3(n-5p)-(d-h)-(3p-h+2),
 \quad\text{so}\quad 5a+4p\le n+q-2+h.
$$
Together these give
$$
 \left\lceil\frac{8a-n-2\ell}{3}\right\rceil\le p
 \le 2n+q-2+2\ell-13a.
$$
When $p=0$ the lower bound alone applies. Finally
$$
 q\le a+B_{16}(n-\ell)+\sum_{k\ge32} B_k(n),\qquad 0\le a\le\lfloor n/5\rfloor.
$$

`python3 -I work/pentbound.py` checks these tests for $108\le n\le129$. The forward search enumerates $a,v$ and uses the eliminated inequalities. The reverse search enumerates $a,p,h$ and uses the degree sum directly, maximizing $\ell$ subject to the required number of deletions by the terminal costs. Both exclude through order 128 and both pass the control at 129. Thus any least counterexample has order at least 129. This does not give a graph of order 129.

## COMPUTED — Consequence for D

With no unit vertices $n\le 5D-3$ by H2, so $D\le26$ implies $n\le127$ and is excluded by the extension. For one unit the calculation through $D=19$ uses $F(n-1)$ directly, without applying this minimal-counterexample argument to a deletion.
