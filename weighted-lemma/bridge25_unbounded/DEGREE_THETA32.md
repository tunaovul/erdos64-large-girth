# Signed 32-theta and four-arm prices with earlier contacts

**Proposed proof, pending review.** Use the heavy assumptions, prices and reductions of DEGREE_ALL16, DEGREE_TRI32, SINGLE and DOUBLE. Let $J$ be the graph after the initial openings as in PROJECT in bridge25_night. Write $J'$ for the further graph after all surviving contacts with the 16-classes have been removed by DEGREE_ALL16. A family here is a positive-contact family in $J'$. Its members can meet other 32-classes in $J$ or in the original graph.

**Claim.** In a family consisting of just one class, the theta and four-arm prices of SINGLE are valid with no original cleanliness hypothesis, using PURE for groups of at least three pure arms. In particular these statements do not need any restriction on the classes destroyed between $J$ and $J'$. We also give the general intersection check against DEGREE_DUET below, including for two-high circles.

## Direct payments first

Take $p=5.64$ per high incidence, $g=3.9384$ per signed unit and the other prices of SINGLE. An ordinary vertex is called o if it has row seven or eight, f if fifteen. A high is h. Let $d$ be the number of highs in a theta, including any poles. Triangle openings leave the full high prices and the cubic seven direct prices available by DEGREE_TRI32. Its direct arguments for a theta or a four-arm class containing triangle edges did not require cleanliness. No signed operation below uses triangle vertices.

As in CLASS every theta pair has $U$-length seven or eight. Let $h$ count high poles. At $2d+h\ge12$ the high prices alone cover the two openings.

* With poles fh, every pair cycle has at least three highs, by its fifteen and the lower bound on $A$. Thus $d\ge4$ by summing the three pair counts. Already $9p+17>64$ using the cubic fifteen pole.
* With poles oh, the sum of the three lengths is odd. Thus one pair cycle has length seven and needs at least five highs. At $d=5$ that cycle has no defects. If it has a port we can open an edge there. Otherwise an ordinary seven or eight interior on that cycle permits an incident deletion with at least one unit of ordinary loss, since its active turn is hard. Thus $11p+1.96\ge64$. Open also a different arm.
* Pole types of and ff are excluded by THETA §1. Indeed of needs an odd sum and a seven with a fifteen, impossible, while in ff all pair lengths must be eight and the two fifteens force exactly five highs on each pair by the lower and upper bounds. This would require three integer counts with pairwise sums five, impossible.
* With oo poles and $d=5$ choose a pair of maximum high count. It has at least four by averaging. If of length seven then the two sevens required by parity would both contain all five highs on their common arm. That arm has $U$-length $(7+7-8)/2=3$ with ordinary ends, impossible. So the chosen pair has length eight. There are $10p$ in high payments. A cubic fifteen, a soft port, or an opening at a hard port suffices for the remaining 7.60. Without these there are eight cubic sevens or eights on the chosen pair, and at least five of them are sevens, worth $5\cdot1.70$.
* With hh poles use the direct proof of SINGLE for $d\ge3$. The spare fourth incidence at either pole of degree four is available when required. The other three are in this family, and an earlier 16-piece or a different surviving family would need two incidences there. The triangles take no high prices. At $d=2$ use PURE.

For the four-arm exception at two occupied poles in SINGLE, $R$ counts the internal highs over the four arms, each of $U$-length four. At $R=3$ use the direct estimate (3) there. Its margin is $5.52+38.94-44.5=-0.04$. There is an arm without an internal high and a different one with at most one internal high. Thus at least one allowance improves by 1.4 by SINGLE (2). At $R=2$ assume fewer than three pure arms since PURE handles the other case. The internal high distribution must be $1,1,0,0$, since arms with zero internal highs paired together are pure. This is the remaining occupied case below.

## The two regions requiring new comparisons

1. An oo theta with $2\le d\le4$. One or zero highs is impossible since a pair would have none. Every pair has length eight, so the three arm lengths are four. If $f$ is the count of fifteens then $4f\le2d-3$ by summing $2f_C\le t_C-1$. Thus $f\le1$ and $f=0$ unless $d=4$.
2. The occupied four-arm case at $R=2$. Every pair has length eight and at most four highs. There is at most one fifteen. Indeed each pure arm has none, either remaining arm has at most one by pairing with a pure one, and the pair of the remaining arms has at most one in total. The two high poles have no exterior incidences. Only the two internal highs can serve as high terminals.

Any triangle contact in the theta is already paid directly. Nor can the occupied case have one. At length eight this would require a double triangle passage by DEGREE_TRI32. A high pole could not be its middle since any arm using a triangle edge could be paired with a third arm. An internal high would allow pairing with a pure arm, giving only three highs, impossible at the contact. Thus every edge of either region considered from here on is outside the early union. No ordinary vertex in the region belongs to that union, by its degree. None of the region's edges is used by an earlier signed operation.

### The class cannot grow in $J$

Let $B$ be this region. The arm pairs remain in one class of $J$ since their adjacencies are preserved. In its two-tree description any three of our arms specify three labels. Indeed the three pair cycles sum to zero, so their label pairs are the three pairs of a triple. With four arms take the three pairs formed by the first with the others. Their label pairs intersect in pairs, and do not form a triangle since their sum is not zero. They share a label, giving the claimed four labels. In the trees spanned by these labels the old shapes are unchanged, since the pair circuits determine the entire support.

Suppose there is another label. For the oo theta restrict to it and the original three labels. In the four-arm case the old stars on each side have centres of degree four, which have no other incidence. The attachment to either old side of any new label must therefore branch on one of the four old arms. Retain three old labels including the arms where it attaches on both sides, choosing others arbitrarily up to three. To justify this in the two-tree picture, add a single label to the minimal old spanned trees, intersecting each tree at the attachment of the new twig. Every old side is the union of the four paths from its centre to the respective link terminals. The new twig meets the old tree on one such path away from the centre. Retaining that arm and two others keeps this split.

In both four-label restrictions each side has a nonzero split. For the oo case the original branch already used all three available incidences. In the occupied case the preceding choice gives this assertion, even though one old arm was omitted. Write $\alpha,\gamma\ge1/2$ for the split lengths. The three sums of lengths of complementary pairs are 15 or 16 since the three old pair cycles have length eight. A split subtracts twice its length from exactly one sum relative to a pairing crossing it. Hence the splits are different and $\alpha=\gamma=1/2$. Two new pairs have length seven, and the third has length eight.

The four links together give a simple cycle of $U$-length $16-2\alpha-2\gamma=14$ by joining them on the two sides along the distinct split pairings. It needs at least nine highs by DEGREE_CONTACT. But the original three-arm support has at most four highs. The additional path between the two attachments has length three: the route through both split edges and this path has length four by pairing it with the old arm whose direction does not contain either attachment. In the oo case the new path joins two highs and has at most two internal highs. In the occupied case it joins two ordinary vertices with at most three internal highs. Either way nine is impossible. This proves that $B$ is a whole class in $J$.

### Exterior passages of scale 32

Take a simple local path with a fixed exterior which joins its two distinct terminals and meets the region only there, as on a resolved cycle in DEGREE_STAR. In the occupied case a pole cannot be a terminal. Every lift has scale at least 32. If a lift has scale 32, project it to $J$ by PROJECT. The projected cycle uses **exactly the same region edges**, since all are outside the early union. These edges are a path, not the whole projected cycle. Hence the projection lies in another class of $J$.

By the intersection bound of DEGREE_CLASS and the mass estimate in DOUBLE, that path has original mass at most $6.5$. The path therefore consists of one or two edges. In $J$ take the union of all contact edges in $B$ with different classes. This union, when nonempty, is a single edge or a star. For one other class this follows from the diameter bound. For more, COMMON gives a common edge and the initial contact argument of MANY and DEGREE_PEEL places the other contact edges at a single ordinary end of it. When two edges of this star are shared with the same other class, **each pair cycle of $B$ through both** has at least four highs. Indeed DOUBLE, longer contacts, gives at least eleven before summing and the other cycle has at most seven. The two edges must have total $U$-length one in our cases: with greater length the sum has length at most thirteen and cannot have thirteen highs after cancellation. In particular their pattern is h-o-h or o-h-o.

The following consequences refer to **paths that can actually close at scale 32**. One may take the union of all such paths. For contacts with more than one other class, any additional contact edge outside the common one is shared with the same class as that common edge, permitting the two-edge test just used.

* For oo with $d=2$ there can only be one edge, high to ordinary by COMMON. At $d=3$ there can only be one edge.
* For oo with $d=4$ there are at most two edges altogether. A three-edge contact star would have centre an ordinary pole. By the two-edge test its three neighbours on the arms are highs. Then every pair cycle omits at least one of the four highs, impossible.
* In the occupied region any two shared edges forming a path must turn through a pole, using the two arms with an internal high each. Otherwise both edges belong to one arm and pairing with a pure arm would use at most three highs. A contact at a pole necessarily uses a second edge there since there is no exterior incidence. Thus the possibilities are just one edge away from the poles or one path with two ordinary ends through one pole. There can be no further edge in the latter case by uniqueness of the two arms.

If one pair of terminals has a path closing at scale 32 we will use **only a direct comparison** for this pair. For every other pair for that fixed exterior all choices have scale at least 64. The ordinary path change argument of THETA §1, by replacing a first divergence up to its return, changes the upper sum by at most 63 in each step. Each elementary change uses one arm pair. Thus all choices stay in one gap and separate extrema suffice. Choose at every affected site, before selecting any other routes, the direct contact path if its terminal pair is joined by such a path in the indicated star. Use this as its sole route, regardless of its eventual scale. All remaining pairs admit no scale-32 choice for any simple exterior meeting the region only at their terminals. Hence their varying choices always have a common gap by the argument above. This prescription is also valid with the pocket switches and temporary stars of DEGREE_CUTSTAR. The exterior insertions of DEGREE_SINGLETON take place only after the ordinary comparisons. Thus no comparison between different scales is needed.

## Prices for the altered stars

Use the whole region as a single star. A discount $c$ at a high means spoke cost $-c$. Let $\Phi=1-2\min A+\max B$ as before. The following minima use the conservative data $(4,7),(6,15),(1,1)$ at o, f and h respectively, even for ordinary terminals. For the four-arm case ignore the two occupied high poles as terminals. All other nonpole positions are tested. Distinguish HH, HO and OO by whether two, one or zero terminals are high.

| poles | internal highs | fifteens | layouts | HH | HO | OO |
|---|---:|---:|---:|---:|---:|---:|
|oo|2|0|10|30|19|24|
|oo|3|0|44|11|17|23|
|oo|4|0|97|9|15|22|
|oo|4|1|68|13|21|27|
|hh, four arms|2|0|6|23|21|12|
|hh, four arms|2|1|18|28|22|13|

[The check](degree_theta32_check.py) enumerates arm words of interior $U$-length three for oo and four for hh. Select unordered triples or quadruples with repetition, requiring all pair lower sums above 32 and upper sums below 64 with the conservative data. These are necessary conditions. In hh restrict to at most one internal high per arm by the distribution above. Enumerate all simple paths for every pair of candidate terminals. Reproduce with

    python3 -I degree_theta32_check.py 1
    python3 -I degree_theta32_check.py -1

Both the [forward](degree_theta32_1.log) and [reverse](degree_theta32_-1.log) orders have 243 layouts and 18,874 comparisons. Raising the necessary $\Phi$ thresholds in the next rule by five fails 38 times.

### Charges

Before allowing direct comparisons give the following discounts.

* In oo take four at all ordinary exits. At highs take ten for $d=2$, five for $d=3$, and respectively four and five for $d=4$ with zero and one fifteen.
* In hh take three at every ordinary exit and ten at each internal high. Give the poles cost zero.

The preceding table proves every required pair test for these discounts. Now mark the ends and internal vertices of the indicated exceptional paths. Give each marked ordinary exit discount $-2$ instead. At marked high terminals set both the cost and discount to zero, with the following single exception. When a two-edge path joins two high terminals, take cost two at the larger one with the smaller as partner in the global order. Its effective discount at every other terminal is one by DEGREE_STAR. This only relaxes the table tests. At two such highs the direct comparison has score at most three. In fact each turn on any of these direct paths costs at most one. A single edge with an ordinary terminal allows at least $1+2-1=2$ even with the positive spoke. A two-edge path with ordinary terminals allows five. This proves the prescribed direct tests as well. All negative spokes here are nonzero since only interior highs of class degree two carry them.

### Monetary check

For an unmarked ordinary internal position use at least 2.44 at o and at least $-12$ at f, including the old signed contribution and the new exit discount. Indeed cubic sevens and eights have old contribution $-1$, the hard port seven gives $g$ and a hard port eight its direct price. Soft turns have the additional bonuses of ISLANDS. A hard fifteen port costs $3g$, the soft-port bonus covers the difference to $7g$, and a cubic fifteen gives at least $17+g(3-9)>-12$. A marked position can be bounded below by $-3g$ at o and $17-11g$ at f. The changes are needed only at actual exits. These lower bounds remain conservative at ports. An oo pole costs at most $g$.

For oo let $r$ count marked highs, $s$ marked ordinary interior positions, $a$ of these fifteens. Let $c$ be the unmarked high discount. The price is at least
$$
 2pd + g\bigl(d-3+c(d-r)-2{\bf1}_{r=2}-3(s-a)-11a\bigr)
 +17a+2.44(9-2f-s+a)-12(f-a).
$$
There are $9-2f$ internal o vertices. For $d=2$ use $(r,s)=(1,1)$, for $d=3$ use $(1,1),(0,2)$, and for $d=4$ use $(2,1),(1,2),(0,2)$ as upper patterns. Assigning a further mark can only decrease this bound with the corresponding type. Try $0\le a\le\min(f,s)$. At $(d,f)=(2,0),(3,0),(4,0),(4,1)$ the minima are respectively $65.7104,80.9288,80.3936,71.3232$. Thus both openings are paid without any mass loss.

For hh, at least one internal high is unmarked. Use $12p+13g$ before counting ordinary terms. At most two ordinary interior positions are marked and $f\le1$. There are at least twelve unmarked internal o positions, giving $12\cdot2.44$ more. The remaining deduction is at most
$$
         \max\{6g+12,\ 14g-17\}.
$$
This still leaves more than 96 for the three openings. The rank costs are two in oo and three in hh, paid in the former by the cubic poles and at least four high incidences, and in the latter by twelve high incidences alone.

## Common highs, including the paired earlier classes

All stars newly used here are on entire singleton classes of $J'$. A pure group or another chosen class of $J'$ from another family cannot share two highs with one of them. Choose consecutive common vertices on a short path in a pair cycle of one piece between two common highs. Close by a shorter arc in the other. Each path has mass at most 19.5, so we obtain a 32-cycle of $J'$ using both pieces, contrary to different families. Ordinary sets are disjoint by degree. Two pieces each with a pair cycle through any two highs and from **different** families obey this argument whether or not the families were clean. Inside a family the only new signed operations of DOUBLE and DEGREE_PEEL are the pure groups of PURE. Two of these on the same pole pair would be arms in a single parallel class, by closing on different groups and the adjacency through a common whole arm.

An earlier piece whose high pairs have $U$-distance at most two cannot share two highs with a signed 32-piece. Use consecutive shared highs on that earlier path and close within the 32-piece by a path of length at most four. The resulting cycle has $U\le6$, impossible since it has a surviving edge outside the early union. This includes the temporary centres in DEGREE_CUTSTAR. The stars here use no triangle ordinary position.

For the larger earlier pieces of DEGREE_DUET use their outer circle of length seven. It contains all five highs. If there are three common highs, two are on one wing and the earlier argument applies with the length-four circle on that wing. With just two shared highs the shorter outer arc has length at most three, since its length is integral. Every path of length at most four between them in the new piece closes simply. Thus all these paths have length four and the shorter outer arc has length three. Otherwise we again have $U\le6$.

* For any signed two-high 32-circle or pure group take a path with no interior high in the new piece. The resulting length-seven cycle has at most four highs, since the path of length three in the paired earlier class can have at most two interior highs. This is impossible.
* In either region treated here, both shared highs are internal to the arms. Indeed an occupied pole has no free incidence to serve a different region. Two internal highs on one arm are at distance strictly less than four. On different arms cross from one to the other via a third full arm, using either direction through it. These two paths have total length 16, since each arm has length four, and each is strictly longer than four. Close the shorter one by the **longer** outer arc of length four. This gives a simple cycle of length between nine and twelve containing highs, impossible by DEGREE_CONTACT.

This proves the required common-high condition even for the paired earlier pieces. For a zero-high or one-high circle it is automatic. All the new comparisons are in the original graph on resolved cycles, with the usual projection for nonzero spokes. They are therefore simultaneous with the other ordered stars and do not assume that earlier openings preserve every cycle of a particular class.
