# Contact at one side and the two-system tree payment

Proof, 25 December 2026. Use EARCLOSURE, SHARED, and bridge25_series/highmetric/{TREES,MATCHING,COMPONENT}. In this note k=1. Assume the windows at all later dyadic scales as well. The graph is subcubic with positive edge lengths. Work in a component with no shared cycles, so every two systems meet in a tree of diameter less than 1/3. All systems contain a point v, and the union of contacts is a tree. Any two short cycles from distinct systems which meet have a single common path and their sum is long.

## A single side for contacts

Normalize a two-tree representation of a system X. Treat each link as reaching from one branch vertex to another by absorbing the initial and final twigs of the two trees. In more detail, include a terminal edge for each link as a leaf at each of its trees, suppress all degree-two vertices, then retain all branching nodes and the paths connecting them on each side. The exposed portions of the links between sides are the normalized links. For two labels the system is a circle and will be treated separately.

Every normalized link I has length i>1/3. At each of its two ends the two other directions partition all the other labels into two nonempty groups. There are two labels differing in both partitions. Together with the link label these give a theta whose branch nodes are precisely the ends of I. Each arm is longer than 1/3 by adding the two containing short cycles and subtracting the other one.

Let J be the union of all contacts of X with other systems. Suppose J contains all of I. The path in J between its two ends is then I. Each end lies at distance less than 1/3 from v in J since all contact trees contain v. No X-branch is interior to I, so v must lie in its interior. Otherwise one of these paths would include all of I. Choose contacting systems Y,Z at the two ends. They are distinct by the diameter bound. Take pair cycles R,S in them through the respective ends and v. Their intersections with X are paths of length less than 1/3 by the one-excursion and diameter bounds, necessarily containing the respective parts of I from v to the ends. Write r,s for their lengths on I. Thus r+s≥i.

Let D be the shorter of the two other arms in the theta through I above. These two arms form a short cycle, so |D|<2/3. Put T=I∪D. Both R and S meet T, and the two sums with T are long by the distinct-system hypothesis. Thus

    4 < |R+T|+|S+T|
      ≤ |R|+|S|+2(i+|D|)−2(r+s)
      ≤ |R|+|S|+2|D| < 4.

This contradiction rules out coverage of I, including equality r+s=i.

Thus all contacts in X are on just one side, allowing a partial link at each terminal. Indeed a connected contact tree meeting both normalized side trees would contain a whole link. If it misses both side trees it lies inside a single link, and we may choose either side for it. Extend that side along any partial links it needs to include the contacts, leaving positive residual link lengths. In a two-label circle the contacts lie in a proper arc since they comprise a tree. Choose that arc as one side and a point on its complement as the other.

Consequently the component consists of a central tree A obtained by joining all the chosen sides along their contacts and one outer tree for each system. The central union is a tree by the common point and connected contacts. Each label of a system corresponds to a link from A to its outer tree. Links of the same system make the usual short pair cycles. We can move a very short terminal segment of each link into either incident tree to obtain distinct leaf points for its attachments. This changes no lengths of any cycles.

## Exactly two systems

Suppose the systems are Y and Z. Call their outer trees B and D, and their labels two different colours. Every mixed simple cycle uses an even positive number of each colour. Its edge set is the sum of the corresponding even sets of the individual systems. Indeed the links determine the entire even set uniquely since the remaining graph is a forest.

A simple cycle using four labels of Y and two of Z is impossible. The four-label set has length greater than two. The Z pair cycle S satisfies

    |S|−2|S∩Y| > 2/3.

If the intersection has edges, choose a Y pair cycle containing its common path. To see this, use a pair cycle through both ends of that path. Its shorter connecting arc belongs to the intersection tree by EARCLOSURE, hence is the desired path. The long binary sum with S proves the displayed bound. Thus the proposed mixed cycle has length greater than 8/3 and less than four. The same holds with the colours reversed.

We claim that each passage in A of any mixed simple cycle joins labels of opposite colours. Otherwise, choose a run of 2r≥4 consecutive Y-labels between two Z-labels on the cycle. Write them as y_1,...,y_{2r}, with the bounding Z-labels z_0,z_1. The original paths in B match the pairs y_1 y_2, ..., y_{2r−1} y_{2r} disjointly. In A there are disjoint paths between z_0,y_1 and y_{2r},z_1 and between each interior pair y_{2i},y_{2i+1}.

In B at least one connecting path of an interior pair shares an edge with the path from y_1 to y_{2r}. Otherwise that latter path would be covered entirely by the disjoint matched B paths. Indeed alternating those paths with the interior connecting paths gives a walk between the two extreme terminals. A single matched path would then contain the whole path between distinct leaves in different matched pairs, impossible. On these four selected Y terminals the disjoint B paths therefore join each extreme to a different member of the interior pair, since the alternative pairing intersects. In A retain the two original end paths and the path of the selected interior pair. Joining z_0 and z_1 in D now yields a simple four-plus-two cycle, already excluded. This proves the claim.

On a mixed simple cycle take the disjoint A passages and their incident links as composite links joining B to D. Any pair of composite links with their connecting paths in B,D is a simple cycle. It is an even set on two labels of each colour, hence has length less than 8/3. It cannot be short. It meets both systems and any short cycle in this component belongs to one of the two systems, whereas this cycle has links from both. Thus the pair cycles lie in (2,8/3). The two-tree proposition at scale two applies to the resulting system. The mixed cycle has length greater than the number of composite links, hence greater than half its number of original labels.

The same length estimate holds for a single-colour cycle by TREES at scale one. The entire even-set space is parametrized by independent even subsets of the two colour classes. Decompose an even set into cycles and average the length estimate over those subsets. Every edge and every label occurs with probability one half. This proves total edge length greater than half the number of labels, or greater than (q+2)/2, where q is the rank of the component.

The last argument proves the same bound on the union of any two systems in a larger component. A mixed two-colour pair cycle cannot be short there either. If it were, it would give a shared short theta with the two original pair cycles. Equivalently, its symmetric difference description uses a positive shared length between those pairs, whose sum must be long by weak contact.

Review status, 25 December 2026. This argument is refereed by a fresh Astra run only. See the [scope and corrections](../bridge25_reviews/METRIC_2026-12-25.md).
