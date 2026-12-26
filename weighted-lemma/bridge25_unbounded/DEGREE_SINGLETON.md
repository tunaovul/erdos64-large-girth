# Unshared singleton 16-classes

**Proposed proof, pending review.** Work under the heavy assumptions of DEGREE_PRICE, with the stars of DEGREE_STAR and prices of ISLANDS. For singletons do not include any member of a pair from DEGREE_DUET. The balanced two-high circle with no extra arm is also omitted here, as it uses DEGREE_UNCUT or DEGREE_CUTSTAR.

The remaining three shapes in cyclic order, with highs in letters, are
$$
         x1234,\qquad x1y234,\qquad x1z2y34 .
$$
Take the original opening $23,23,34$ respectively, subject to the one-exit exception below. We give a payment of 64 for each, allowing **one further opening** at that singleton, except in a special pentagon without any 32-contact where we only need and pay 32. Thus every 32-contact is covered by DEGREE_ONEHIT. No payment from its return is used.

## A star and the exterior components

Make each circle its own star. Its high contacts have exterior incidences by degree. For any passage between two different terminals use
$$
                   \Phi(i,j)=1-2\min A+\max B
$$
on its two arcs, including both ends and the turns to the outside at ordinary terminals. All simple lifts using an exterior path have scale at least 32. A lower scale would give a forbidden triangle meeting or another earlier circle along this singleton, using the earlier meeting rules and the exclusion of paired classes. The change of upper sum is at most 31, less than the gap separation at scale 32, so this comparison is valid. With zero or negative spokes, giving terminals discounts $d_i$ (a spoke has cost $-d_i$) uses the check
$$
                  d_i+d_j+\sum_{L\ {\rm separates}\ i,j} z_L\le\Phi(i,j)
$$
for nonnegative integer discounts $z_L$ on the XORs of exit sets $L$. Negative linear discounts on exits are allowed. Positive spoke costs have the additional rule in DEGREE_STAR. Each of these stars loses one rank, paid by two high incidences and an ordinary cubic at a minimum. Their high intersections are as in the earlier classes and DEGREE_DUET.

At a pentagon call two opposite exits a zero pair if their XOR vanishes. Here opposite means $13$ or $24$ in the ordinary list. This is equivalent to the two exits detaching a component by a two-edge cut. In fact distinct nonbridges with equal cycle coordinates form a two-edge cut. The exterior edges at opposite positions are distinct since a chord there gives a forbidden short cycle. Upon deleting the five circle edges, the two positions of a zero pair belong together in a component having no further terminal. All other terminals lie outside that component. The converse follows by the cut. Each exterior component containing a terminal has at least two terminals by 2-connectivity and the absence of chords. Thus at most one opposite pair can be zero, and if it is zero there are at least three ordinary exits.

Every other connected operation at earlier scales lies entirely on one side of such a separation since it avoids all five edges. It cannot connect the two sides away from the star. This holds through the pruned cut-pair replacements and even for the temporary centres of DEGREE_CUTSTAR. Thus for a zero pair we need the passage tests only within the pair and within its complement. All nonzero exit XORs used below remain nonzero by the projection and bypass proof of DEGREE_STAR.

## Finite local rules

At each ordinary position write $b_i,f_i,g_i,h_i$ for the eight indicator, the lower-three indicator on the circle, and respectively the lower-three indicators going from its exterior edge forwards or backwards. Thus $g_i+h_i=2-b_i-f_i$. Complete the ports arbitrarily. For $t$ highs use $\sum b_i\le3-t$ and $\sum f_i\le t-1$. Let $U$ denote the exit positions in this note. At two highs, $1$ and at least one of $234$ are exits. At three highs, $1,2$ and at least one of $34$ are exits. These are just the H3 restrictions on all-port paths between highs.

All the rules allocate integer discounts greedily after specifying the spoke costs and XOR terms. For each indicated exit in order give the largest linear discount allowed against each **already assigned** terminal, taking the smallest such cap. Include the restrictions from the XOR terms on these pairs. A stated ceiling applies also in the absence of an earlier terminal on that side. Checks among the initially specified spokes are included.

* For $x1234$ with one exit give the high cost zero and use just $\Phi$ at the exit. At exit 2 open $x1$ and $34$ in place of the original choice, and at exit 3 use $12$ and $4x$. These hit both arcs between the only possible terminals. They are paid together. They can be done before using DEGREE_ONEHIT, since no pentagon edge is shared with another early class.
* For $x1234$ with at least two exits postpone the special case of exactly three exits and zero pair $13$ with exits $123$, or its reflection. Otherwise try all choices $d_x\in\{0,11,12\}$ and $z\in\{0,7,8\}$. Use discount $z$ on each nonzero opposite XOR with both exits present. Use order $2314$ and ceiling ten, skipping absent positions. Take the choice giving the largest gain.
* At $x1y234$ take $d_x=d_y=4$. If 3 is an exit use discount two on the XOR of $1,3$ and the corresponding block rule below if it vanishes. Use order $3241$.
* At $x1z2y34$ give $z$ spoke cost $-9$. Give the smaller of $x,y$ cost zero and the larger cost $s=\max(0,-\Phi(x,y))$ with partner the smaller. Both orders are checked. At the latter terminal and any ordinary exit the cap for the exit is reduced by $\max(0,s-1)$, as in DEGREE_STAR. Use order $1234$.

For the unbalanced two-high case, if the XOR vanishes omit the term and credit two units from blocks instead. At that star the two nonbridge exits lie in a block containing no other incidence there. Indeed in one cycle block any two distinct incidences at the same vertex could be paired on a simple cycle, and here these two bits are always equal. This includes a loop as its own block. A spoke is a further nonbridge incidence, so the star has at least two incident blocks. As in ISOLATED, each distinct such star contributes at least one excess in the block incidence forest, giving at least one additional block per charge. In rank $r$ each block contributes at least $r+2$ by the integer signed lemma. Summing these estimates is valid since edge weights occur once and nonzero negative XOR terms can occur in more than one restriction. Thus every block after the first adds two. The vanishing test here uses the original graph, and the fact that the XOR stays zero follows by the exterior-component separation or its original pocket cut. For the same reason as in the pentagon this separates the two exits at the new star. In particular one can add these block charges to other claims using the same block count at other distinct vertices.

## Exact test

The old ordinary contribution is
$$
            O=-|U|+\sum_{i\notin U}(1-b_i-2f_i).
$$
Use the gain $G=t-1+O+\sum d_i+\sum z_L$, with a positive spoke contributing the negative of its cost. In this formula the zero unbalanced pair counts its two block units. For the indicated original deletion let $L$ be the lost mass at ordinary positions plus half a unit per deleted high incidence. Count both specified deletions only in the one-exit pentagon exception. An ordinary vertex touched by one deletion gives $4-f_i$ if a port, $g_i$ if cubic and the backwards edge was deleted, $h_i$ if cubic and the forwards edge was deleted. Losing both edges gives four at a cubic. No loss from the unspecified second opening is used. A lower bound for price is
$$
 2t\cdot5.642325+3.9384G+2L+
 \sum_{i\in U}(1.4923(1-b_i)+0.10815)
 +\sum_{i\notin U}(2.4461 b_i+9 f_i-0.1236).
$$

[The check](degree_singleton_check.py) uses exact millionths, all exit masks allowed above and all admissible local states. The seven and eight rows give six oriented states. Only one dummy orientation at a port is needed.

    python3 -I degree_singleton_check.py 1
    python3 -I degree_singleton_check.py -1

The [forward](degree_singleton_1.log) and [reverse](degree_singleton_-1.log) orders give the following minima, across 968 cases. Underpaying by one unit leaves two failures. Another 52 cases of the special pentagon are handled below.

| highs | exits | minimum gain | minimum price |
|---:|---:|---:|---:|
|1|1|7|66.0369|
|1|2|14|66.39135|
|1|3|14|70.1154|
|1|4|13|69.90105|
|2|2|11|75.3531|
|2|3|10|67.13875|
|2|4|9|64.9244|
|3|3|12|95.7925|
|3|4|7|71.82455|

## A pentagon with two separated pairs

By reflection take exits $1,2,3$ and zero pair $13$. Thus $x,2$ are together in one exterior component and $1,3$ in the other. Only these two terminal pairs can be used. Give no spoke cost and give the two pairs linear discounts with sums $\Phi(x,2)$ and $\Phi(1,3)$. These are at least six and two by FREEFIVE. Since the old contribution is at least $-3$ the gain is at least five. Thus the first opening is paid. Indeed there is at least one cubic seven, so $2\cdot5.642325+5\cdot3.9384+1.4923-0.1236>32$.

Suppose a 32-contact survives the original openings. Fix its exterior $P$. It is on one pair, with the other pair in the other component. **Increase the sum of discounts on the other pair by twelve.** This pays for the additional opening. The following justifies the improvement.

First, every simple cycle closing a path in either exterior component by an arc of the pentagon uses scale at least 32. Both possible closures stay in a common gap. If of scale 32, an exterior at $x,2$ has $U$-length $11/2$, since the two interior lengths are $3/2,5/2$ and both closures have a high. An exterior at $1,3$ has length five or six since both arcs have length two and one closure uses the high. These possibilities cannot both occur. Indeed the two exteriors would be disjoint, and joining them by $x1$ and $23$ would give length twelve or thirteen. At thirteen alternation is compulsory and the edge $23$ prevents it. Hence on the other pair every exterior closure has scale at least 64.

For a passage at that other pair allow one more upper choice in addition to the two arcs. Join the terminals by $x1$, the fixed $P$ and $23$, in the appropriate order. This is simple with any given exterior on the other pair by component separation. The interior of $P$ contributes at least 28 at the top. Indeed it has at least four units of ordinary $U$-length after subtracting half the endpoint contributions. Its upper contribution is at most 48 since its 32-closure also uses an arc of upper sum at least 15. The new local upper sum, using $x,1,2,3$ and the interior of $P$, is at least $1+21+28=50$ and at most $31+48=79$. The old upper choices lie between 15 and 31. The change thus stays below the separation at scale 64 and the top improves by more than twelve.

For simultaneity take a resolved simple lift including ordinary star choices and pocket switches. At each increased passage its exterior lies wholly on the other side from the reserved $P$. The replacement can be inserted at any subset of these passages. To see explicitly why, consider two such sites $C,D$. The edges of $D$ form a connected graph avoiding all edges of $C$. The lift uses a path in $D$ outside $C$, so $D$ lies on the exterior side at $C$, away from the reserved component. Likewise $C$ lies away from the reserved component at $D$. The two reserved components are therefore disjoint. Otherwise the component at $D$, avoiding $C$ and connected to a vertex of $D$, would connect the two sides at $C$. If the sites have a common high, neither reserved component can contain it by this same argument. Thus both use that high as terminal, and the two inserted paths concatenate there. Count its unit just once as usual.

For fixed choices outside one increased passage, its geometric check uses the actual simple exterior on the other side. The other local comparisons may first be made without the insertions. At the combined maximum-upper lift insert all corresponding $P$ paths. Each such change stays in the common gap by the preceding bounds. The lower lift remains available. This proves the simultaneous price increase. It uses none of the weights of the vertices of $P$ in the payment.
