# PROVED conditional on DEGREE_CLASS and DEGREE_PACK — a smaller tail in arbitrary degree

Use the amended DEGREE_CLASS from night05, in particular its short-sum membership argument, with DEGREE_PACK from night02. This uses their strict ratio $5/4$, not the unrestricted unit-row problem. In a heavy graph as in HIGH32, after any openings leaving scales $P\ge64$, let B be the allowance of DEGREE_PRICE using the **floor of half the current degree** at an original high. All cycle allowances are integral and at least $P+1$, using one unit per traversal of a high. At ordinary vertices use zero at degree at most one, the lower end of the remaining turn at degree two, and the maximum lower end at degree three. Use the original positive metric for windows.

Then
$$
 q\le c_{64} B,\qquad
 c_{64}=225874476890215075628332117/3670712285399053973396471808,\qquad
 32c_{64}<2-0.0309.
$$

## Opening a single scale k

In each positive-contact family every class has t labelled links and rank $t-1$ as in DEGREE_CLASS, and the sum r of these ranks is the dimension of the short span over all families. Write h for the number of classes with even t, here unrelated to the number of highs. There is an edge-disjoint selection of total scale at least $k(r+h/3)/2$. Indeed use DEGREE_PACK's proof. In families without a three-angle possibility take the largest even number of labels per class, getting an extra label per even t. With the three-angle possibility there are exactly three classes. If some t is odd, the proof omits one label in such a class to prevent the exceptional passage, preserving every extra label. If all t are even, at most two of the three extras are lost. All selected cycles have scale k or 2k, so
$$
 B\ge(k+1/2)(r+h/3)/2.
$$

One can hit all short cycles by r edge deletions losing at least $(r-h)/2$ of B. Work from the private outer tree of each class, with labels as leaves extending into their links. Root at one designated label, reserved to survive. In the minimal tree still connecting the remaining labels, take a deepest branching point with two or more descendant labels in separate child paths, each path ending at just one remaining label. Delete the two edges immediately toward two such labels and remove these labels from consideration. Prune the tree and repeat. Each pair cycle involving one of these two labels and another still present before this step is hit, since its outer route uses at least one deleted edge. With just two labels left delete on a private link of the nonreserved one. This includes classes starting at two. There are $\lfloor(t-1)/2\rfloor$ pairs of cuts. A branch has degree at least three in the current graph. The cuts drop the allowance by one at a high, and by at least one at an ordinary branch which becomes a leaf. If artificial attachment twigs were used, make the cuts on the original edges leaving the branch. A real branch has distinct original edges in the directions used. Contacts end before the outer tree, and each private link has an original edge exclusive to this class because contact endpoints are original vertices. For a two-label class use any edge outside its contact arc. Different positive-contact families may share highs but never edges, and at a high each pair of cuts always lowers the floor by one, regardless of other losses. Pruning is just for finding cuts and does not require additional deletions.

The argument uses only the pair cycles within classes. These include every short cycle by the class construction (a short cycle in the support has an even selection of links and more than two links cannot be short by the simple-cycle analysis in DEGREE_PACK).

## Substitution

At 65536 use $c_{65536}=4/65536$ by the tail corollary. For $k=32768,16384,\ldots,128,64$, let $c=c_{2k}$ and put
$$
 c_k=c+(2-c)/(k+1/2).
$$
Indeed for the current graph,
$$
 q\le r+c(B-(r-h)/2)\le c_k B
$$
since $c/2\le(1-c/2)/3$. The bound on visits in an individual selection uses the floor, since the traversal count is integral. The ten substitutions give the fraction stated above, reproducible by prices.py.
