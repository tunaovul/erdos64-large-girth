# Accounting for systems through a common edge

Proof, 25 December 2026. Follow CENTER.md in a component of the second type in bridge25_series/highmetric/COMPONENT.md. The short window is (1,4/3). We have a central tree A and for each system a separate outer tree joined to A by its labelled links. System intersections occur only in A. The links end at distinct leaves after reserving tiny terminal portions as in CENTER. By weak contact, a pair of short cycles from distinct systems that meet share just a single path and have long binary sum.

## Three cycles

Suppose three short cycles P,Q,R from distinct systems share an edge. Their entire three-way intersection is one path of length t>0. Indeed within one of the cycles its two pairwise intersections are paths of length below 1/3 and their union cannot wrap around a cycle of length greater than one. At each end of the triple path exactly one cycle departs by itself and the other two share the next edge, by subcubicity.

**The same cycle is alone at both ends.** Otherwise say P is alone on the left and Q on the right. Then P,Q share just the triple path. The two additional shared pieces extend from its ends, one shared by Q,R on the left, the other by P,R on the right. The binary sum of the three cycles is simple. It consists of the triple path and the three exclusive paths joining its right end to the far end of the left extension, then to the far end of the right extension, then back to the left end. Their interiors are disjoint by the pairwise intersection description. Its length is

    |P+R|+|Q+R|−|R|+2t > 4−4/3 = 8/3,

yet less than four, impossible.

## Binary hierarchy

Take any subfamily of at least three systems with a common edge e. Cutting A inside e gives left and right sides. Each system has labels on both sides, since some pair cycle uses e. Any choice of one of its labels on each side gives a short cycle through e. From the cut point on either side the individual initial paths run to the selected terminal leaves in A.

For three distinct systems and any left choices, there is a unique closest pair among their three paths, meaning the two continuing together beyond the common initial interval. This is a rooted binary tree with distinct leaves. The corresponding right choices have the same closest pair by the three-cycle result. Left and right choices are independent, so for each triple its closest pair is independent of every choice.

Select one left leaf per system. At the first separation after the shared initial path, partition the subfamily into two nonempty groups I,J according to the branches taken. Every triple with two in one group and one in the other has its closest pair in the same group, on **either** side of e and with arbitrary choices.

The two unions of systems, one per group, meet in a **single path of length below 1/3**. Here are details to cover variable attachments. On either side all cross intersections are common prefixes, because the pieces in A are rooted subtrees spanned by the paths to the chosen side's leaves. For any pair of systems i in I and j in J, and any one leaf of each, the common prefix belongs to every system on both sides of the partition. In fact any third system is in the group of i or j. Its chosen path must share this whole prefix by the closest-pair result. Thus the intersection of the two unions equals the common subtree of all the systems in this subfamily. It cannot branch. At a fork after the initial interval every system could choose either outgoing edge. Keeping two systems on opposite edges and varying the third would vary a triple's closest pair. This proves that the intersection is one path. Its length bound follows from any pairwise intersection.

The same construction applies recursively to each group of at least three since all systems still contain e. This gives the binary hierarchy. At a singleton use TREES, with length greater than (r+1)/2 at rank r. At a group of size two use CENTER, with length greater than (r+2)/2. At an internal join the ranks add, and the two lengths overcount by less than 1/3. Thus every common-edge subfamily has length greater than (r+1)/2.

## Common vertex without a common edge

Let v be the common point of all the systems. If they have no common edge, v has three incident directions a,b,c, and each of the three types ab,bc,ca occurs, where a type uses exactly the two indicated directions. No system uses all three. Otherwise consider the common edge in direction a for that system and two systems of types ab,ac. On the side of the edge toward v the former would be free to continue along b or c, changing the closest pair. This violates the three-cycle result.

For types ab,ac consider the union of the systems of just these two types. Suppose there are at least three systems in this union. Their common edge points along a. On the side toward v every triple with two of the same type has this pair closest. The cross intersections in the a direction therefore give a single path of length less than 1/3 by the same common-prefix proof. In the other directions they do not meet off v by the tree structure. The identical statement holds for the other pairs of types.

Consequently if all three type groups are present and at least two groups have size at least two, sum their three common-edge estimates and subtract less than 3·(1/3) for the overlaps. The result exceeds (r+1)/2. If just one group has size at least two, count the other two systems together by CENTER. At the join subtract less than 2/3, again leaving more than (r+1)/2. Throughout, ranks add by COMPONENT. This leaves only exactly three systems with distinct turns. If two of their three intersections are paths the same estimate follows by grouping the remaining pair and paying for the two path contacts. The case of two or more branching intersections uses the separate arm argument.

Review status, 25 December 2026. This argument is refereed by a fresh Astra run only. See the [scope and corrections](../bridge25_reviews/METRIC_2026-12-25.md).
