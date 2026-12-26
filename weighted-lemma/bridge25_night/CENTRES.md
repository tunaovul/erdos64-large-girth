# Two trees with high centres in the 32 band

Proposed extension of [BUNDLE](BUNDLE.md). All ordinary rows are heavy and there are at least two highs. Use the prices of DEGREE_PRICE (3) in the same way as THETA. This note includes classes that are not parallel-arm bundles.

## Configuration and claim

Take a class of the two-tree form in DEGREE_CLASS, with $k\ge4$ normalized links. Each pair gives a 32-cycle, and no original cycle of scale at most 32 uses both an edge inside the class and one outside. The two trees have distinct high centres $x,y$. At each centre some labels attach directly there, and some are grouped in pairs on ordinary neighbours of type o (seven or eight). Each neighbour used this way carries exactly its own two labels. Call it a branch. There are no other vertices on the two trees. Links have disjoint interiors outside both trees. Each centre has at least three incidences in the class.

**Claim.** Such a class can be opened at $k-1$ deletions with payment above $32(k-1)+3/4$. These payments are simultaneous with the isolated circles and the other isolated bundles. The claim does not assume every two-tree presentation has such centres.

Consider the paths from x to y by single labels. Two paths use a common branch edge precisely when their labels form one of the above pairs at that end. Write $W$ for the graph of these pairs on labels, an overlay of two matchings. For label i write $d_i$ for its degree in W, $r_i$ for its number of internal highs, and $m_i$ for its full path length in U. The latter counts o with one, fifteens with two and highs with zero. Thus private ordinary mass in U is $m_i-d_i$. Let $j_i$ count eights and fifteens just in this private interior. Write $R=\sum r_i$.

The pair of labels i and l has length
$$
 U_{il}=m_i+m_l-e_{il},\qquad e_{il}=\text{number of pairs between i and l in W}.
$$
Indeed cancellation of a common edge removes its high endpoint while retaining the ordinary branch once. Each $U_{il}$ is seven or eight. To check this, the U lengths are in $\{7,8,9\}$, and a nine would have no high. Such a pair could only use both shared branches and bypass both centres. Here is an argument also excluding that possibility using no assumptions on W. Add a third label. Their three pair cycles form a theta by following the three paths to the median attachment on each tree. In a theta with a high-free nine all its vertices are sevens since the upper sum is at most 63. Both poles are ordinary sevens. If both other cycles have length eight, parity is impossible since the sum of all three U lengths is even (each edge is covered twice and both poles have U-weight one). If another is a nine, both arms complementary to their common arm also have no highs, forcing a third nine and the same parity contradiction. A seven would require at least five highs all on the one unused arm. That arm has internal U length at most $(7+8-9-2)/2=2$ and at most three internal highs. Thus a nine is impossible.

No two $m_i$ are below four since their pair length would be at most six. If any $m_i\ge5$, a non-neighbour exists since the degree is at most two. All non-neighbours must have length at most three. Thus $k=4$, the label has two different neighbours, and the lengths are $5,4,4,3$. Both partners of the five have length four and the three is paired with neither. Indeed a double partner of the five is impossible and the two different neighbours use up its slots. The two neighbours cannot be partnered with each other because the matchings alternate. The three would have a pair of length six if partnered with a four. If all $m_i\le4$, double edges in W are impossible, and a three, if any, is isolated.

## Four labels

Suppose W contains a path on four distinct labels with three edges. The sum of the two-centre paths for these four labels is a single circuit. The two matching edges of one colour pair the four on one side, and the middle edge pairs two of them on the other, where the two remaining labels are joined either via a branch or via the centre. All four $m_i$ are four by the exceptional cases above. A fourth internal edge in W would give U length twelve on this circuit, impossible by the gap from nine through thirteen in DEGREE_CONTACT. With three edges the length is thirteen. Such a cycle must alternate with thirteen highs. It uses just one centre, so the four $r_i$ sum to twelve. Each is at most three by independence of highs on a four-ordinary path. This forces all four equal to three. The pair of end labels of the path then has U length eight and eight highs counting the centres, violating the upper bound 63.

Thus W consists of $a$ singletons, $b$ edges and $c$ paths of two edges. In a two-edge path on labels $i,l,j$, take any fourth label $v$ outside it. As before their sum is a single circuit, one pairing at each side through a shared branch and the other through the centre. Its U length is the sum of the four $m$ values less two. It uses both centres. If the sum is sixteen, the circuit has length fourteen and needs at least nine highs, so
$$ r_i+r_l+r_j+r_v\ge7. $$
This includes $5,4,4,3$, where the degree sum of the two centres within the class is six. That exceptional case therefore has at least $14+6=20$ high incidences, worth $101.25>96.75$. Here and in the other direct tests, arbitrarily removing an edge of each of $k-1$ links suffices to open the class. We can choose the precise edges to maximize mass loss.

## Direct price for links

The case $W$ without edges is BUNDLE. Otherwise let $K_0=2a+3b+4c$ be the number of original centre incidences used by the class. The high incidence and degree-excess prices together pay at least
$$
             10.125 R+15K_0-79.5.                                  \tag{1}
$$
The exact incidence part is $81(2R+K_0)/16$. Use the proportional degree excess at each centre as in BUNDLE, which pays at least $159/16$ times the used degree less four. At any centre using three incidences, the omission of this negative excess improves (1) by $159/16$. Moreover we can count $81/16$ more there, by the unused incidence or the proportional excess argument of THETA §3. Thus (1) improves by 15 at each such centre. This charge and the matching allocations in THETA and BUNDLE are disjoint. In particular at a degree-six pole already using four of its incidences, no other class can use three.

Each private interior with $m_i=4$ provides at least
$$
                         1.75(4-d_i-j_i)                              \tag{2}
$$
in addition. To see this, leave a uniformly chosen link unopened. Choose an edge of each other link maximizing ordinary loss on its private vertices. The proof of BUNDLE §2 applies with at most four private units of U. In detail, a fifteen covers this whole demand. Cubic sevens pay directly. A soft port or any two adjacent hard seven ports cover the full demand. One to three nonadjacent hard seven ports can be paid from the expected loss credit of at least six on this link. Four seven ports require $d_i=0$ and are impossible between highs by H3. Even if one private o has two branch neighbours, both its incident edges are in the link and it has all the same choices for the loss. If there is no private vertex there is no demand.

When $d_i=0$, $r_i\le1$ and there is a second singleton of length four with at most one internal high, we may add $1.5$ in (2). This is the argument of BUNDLE §2. Three hard seven ports would require $r_i=0$ by the chain test and then two are adjacent. Four defective eights on one arm are impossible since the two arms together use at most four highs and require lower sum at least 33.

All ordinary branches are left uncharged. In particular the above direct payments use no high mass loss.

## At length four

For any $m\ge4$ labels of length four,
$$\sum(r_i+j_i)\le2m+2.$$
Indeed on any two non-neighbours the sum of these quantities is at most five by the upper bound 63 on the pair cycle through both high centres. Extra eights on the branch vertices only strengthen this. If the maximum is three, all labels attaining it must be pairwise adjacent, so there are at most two of them. A maximum four or five has at most two neighbours of total value at most five, since they are nonadjacent. The others contribute at most one each at maximum four and zero each at five. No greater maximum is possible.

First let every path have length four. For any edge of W the pair has length seven and uses just one of the two centres. Therefore $r_i+r_l\ge4$ at its ends. On a two-edge path this requires at least five internal highs since the middle label has at most three. Hence $R\ge4b+5c$. Adding (2) on all links to (1) and subtracting $32(k-1)+3/4$ leaves at least
$$
           11.875R+1.5a-15.5b-32.5c-51.75.                            \tag{3}
$$
In particular two or more nonsingleton components suffice, as each edge component gives at least 32 and each two-edge path at least 26.875 against the constant. With one two-edge path and $a\ge1$ the four-label observation gives $R\ge7$, also enough.

Suppose $b=1,c=0$, so $a\ge2$. At $R\ge6$ (3) is positive. At $R=5$ the singleton labels all have at most one internal high. Adding the extra $1.5a$ from (2) leaves at least $3a-7.875$, positive for $a\ge3$. For $a=2$ use the additional 15 at the centre using three incidences. At $R=4,a=2$ use both the extra three from (2) and the 15 at that centre, giving $47.5+3-15.5-51.75+18=1.25$.

At $R=4,a\ge3$ all singletons are pure. Indeed every pair of them has no internal highs and can have no fifteen. Apply the gathering from BUNDLE §5 just to those arms, opening $a-1$ of them. The remaining two labels together use three centre incidences and eight interior high incidences. Open both. The additional $11\cdot81/16$ plus the surplus $6.125(a-1)+10.125$ of the pure group exceeds $64.75$ as required. To justify gathering, if an ordinary exit is used on a pure arm the lift leaves this class since the private interiors have no other class edges. Thus §1 of THETA applies. A passage only between the centres can simply use one fixed pure arm at score at most six without any change. A second virtual operation cannot have this centre pair, by the short closing cycles in THETA §2. In particular an arm outside this class would close with a pure arm to give an exterior small cycle. No arm inside the remainder has been used for a second replacement. The argument for projections and pockets is unchanged.

## One short path

Suppose one singleton of index zero has length three. Its $r_0\le2$ and pairing with it forces $r_i\ge3-r_0$ on every other label, since each such pair has length seven through both centres. For $k=4$, the possibilities with a nonempty matching are $(a,b,c)=(2,1,0),(1,0,1)$. Both require $R\ge7$. In the first case the other singleton and label zero use at least three together and the edge uses four. In the second case the path uses at least five if $r_0=2$, six if $r_0=1$ and nine if $r_0=0$. In either case at least twenty high incidences suffice.

For $k\ge5$, apply the upper-sum estimate to the $k-1$ labels of length four, using (2) only there. This costs at most $1.75(2+r_0)\le7$ from (3). The remaining bound is positive as follows.

* If $c=0$ and $b\ge2$, then $32b+1.5a>51.75+7$ already. If $b=1$ then $a\ge3$, and $R\ge4+(a-1)+2$ by pairing the short label with one other singleton and using at least one on each of the rest.
* With $c\ge1$, $R\ge4b+5c+(a-1)+2$. For $r_0=2$ this is immediate, for $r_0=1$ each two-edge path uses at least six, and for $r_0=0$ each uses at least nine. For $b+c\ge2$ this suffices. For just one two-edge path $a\ge2$, so $R\ge8$, again sufficient.

This completes the proof for both high centres.
