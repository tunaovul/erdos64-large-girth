# Isolated thetas and parallel arms in the 32 band

Proposed proof, 25 December 2026. This extends [BALANCED](BALANCED.md) and [ISOLATED](ISOLATED.md), including the inputs used there. Prices refer to (3) in [DEGREE_PRICE](../bridge25_unbounded/DEGREE_PRICE.md), with $\beta=3/4$, for at least two highs and all other rows heavy.

## Claim

A bundle consists of $k\ge3$ internally disjoint paths with the same two ends, the poles. Every two arms give a cycle of scale 32. A bundle is isolated if every original cycle of scale at most 32 sharing any edge of the bundle is contained in it. This permits meetings at highs.

Add the following to the isolated circles in BALANCED.

* Every isolated theta ($k=3$).
* Every isolated bundle of any size in which both poles are highs and each arm has four ordinary vertices internally and no internal high.

All such bundles together can be opened at $k-1$ deletions each, with payment strictly above $32(k-1)+3/4$ each. In particular, if these and the isolated circles contain every surviving 32-cycle, there is a contradiction. This claim uses the stated previous results as inputs. Other forms of overlap are still open here.

## 1. Paths in isolated bundles

Ordinary vertices in different pieces are disjoint. Indeed any shared ordinary vertex entails an edge in common. Every two edges of a bundle lie together on a pair cycle. Thus isolated bundles meeting in an edge are identical.

For two distinct terminals inside a bundle, take the score $w=2\min A-\max B$ using all simple paths in the bundle with both ends included. Terminals can be highs or ordinary vertices with an exterior incidence. As in ISOLATED the separate extrema are valid on a lift using an exterior edge, with the rest fixed and outside the bundle except at the terminals. Every lift is in a gap of scale at least 64 by isolation. To change any path to another, take the first place they diverge, follow the desired path to the first return to the current path and replace that portion. This gives a longer common prefix. Each step changes the upper length by at most 63 since the two alternative portions form a pair cycle. The gap cannot change by the $6P/5$ comparison in ISOLATED. This proof does not require a bound on the total variation between the extreme paths.

Write o for seven or eight, f for fifteen and h for high. For the path calculations use $(4,7),(6,15),(1,1)$ respectively as conservative lower and upper data. These only increase the score. In particular ordinary terminals need no special exterior-turn tests. For each pair cycle require lower sum greater than 32 and upper sum below 64 with these data. Its length $U$, counting o, f, h by $1,2,0$, lies between seven and nine. Indeed each h has a different following ordinary vertex and the two bounds imply $5U>32$ and $7U<64$. In a theta twice the internal $U$ of each arm equals the sum of its two pair lengths minus the other pair length minus the $U$ of the poles. Hence an internal length from zero to five suffices.

The check [theta.py](theta.py) generates the words with no adjacent h, including at the poles. At remaining length zero it allows termination or a final h if permitted. It takes triples with repetition in the chosen order, keeping those passing all pair tests. None surviving has an empty arm. The two directions reverse the pole list, the lengths and word recursion, terminal order and adjacency search. H and O in the score table mean high and ordinary terminals. Let $d$ count all highs including poles.

| poles | condition | triples | HH max | HO max | OO max | minimum payment in sixteenths |
|---|---|---:|---:|---:|---:|---:|
| oo | all | 2429 | −6 | −14 | −16 | 1416 |
| of or ff | all | 0 | | | | |
| fh | all | 98 | −7 | −15 | −24 | 2425 |
| oh | $d\le5$ | 27 | −5 | −4 | −13 | 2971 |
| oh | $d\ge6$ | 487 | | | | |
| hh | all | 664 | | | | |

In the last line the counts at $d=2,3,4,5,\ge6$ are $1,9,48,128,478$. Through five highs every arm there has internal $U=4$. With two highs each arm consists of four o. The checks also give $d\ge2$ in oo, $d\ge4$ in fh and $d=5$ in the small oh row.

## 2. Contraction for the three rows with score bounds

Include these thetas in the first collection of DEGREE_JOINT as in ISOLATED. Use discount three for every high in the theta and $c=8$ at every ordinary exit, except $c=2$ in the small oh row. The high discount is on the XOR from FREETHETA for the high-side cut in the incidence tree. The ordinary discount is linear. A passage between two terminals therefore gets allowance one minus the sum of their two discounts. These dominate all the listed maxima. Staying at the same high costs just one. The count of degree-two ordinary vertices in the theta does not constrain the number of exits we allow.

For clarity we check compatibility with the other pieces.

1. A theta here and another first-collection piece cannot have two highs in common. Any two highs in one theta have connecting distance less than 20 in the original mass by taking a shorter arc on a pair cycle. The same upper bound holds in the earlier pieces used by ISOLATED, by their short cycles. Trim one such path at consecutive visits to the other piece and close within the other by a shortest such path. The resulting simple cycle has mass below 40, uses an edge of the theta and also leaves it, impossible. Hence on any shortest cycle of the incidence graph involving a new theta, choices between consecutive highs give simple lifts as in FREETHETA. Every such passage has actual combined score at most $-5$ and one unit is removed per repeated high. This contradicts the cycle bound three using §1. Thus the incidence graph remains a forest.
2. Every high has an edge outside its theta since even a pole uses only three edges. A chord from a high to another vertex there would give an exterior cycle of mass below 64 using a theta edge, by closing along a shorter pair-cycle arc. As in FREETHETA, in H minus this high connect its outside neighbour to the first other point of the theta. Closing inside shows the high-side XOR is nonzero. These XORs survive the virtual deletions by the same one-side bypass test as in DEGREE_JOINT and BALANCED §6. The tree path of a retained visit uses exactly its active XORs. A bypassed location in the lift is still a single original high and uses none.
3. At a leaf high of such a tree at most three edges are used by the unique piece. The extra-incidence proof for the two-incidence blocks of ISOLATED still works with one edge left. Rank loss is two per contraction. In the degree count there are two cubic ordinary poles and at least four high incidences in oo, or one cubic ordinary pole and at least nine high incidences in fh and oh. Cubic vertices count for one half, high incidences for a quarter. Thus there is still positive rank.
4. Neither an early virtual bundle nor a balanced circle nor a bundle of §4 can have its original poles merged. Its arm adds at most four in score to a nontrivial merged passage of at most $-5$. For two of these bundles to acquire the same pair, their chosen arms together add at most eight. If both end connections are nontrivial or one crosses two or more merging pieces, the end scores sum to at most $-10$, as one subtracts one per duplicated high. If one connection crosses just a single earlier piece and the other is trivial, use BALANCED §1. If it crosses just one new theta, choose the shorter arc of mass below 20 there. With up to eight ordinary vertices on the two arms, a single other high and the two remaining high half-endpoints, this gives mass strictly below $20+32+1+1=54$ on a simple exterior cycle using the theta, impossible. With no identification the same pair is already forbidden by the earlier results and isolation, since a cross-pair of arms has mass at most 34. This establishes pair uniqueness.

The signed surplus gain is $d-1+3d+\sum S_v+cm$, where $S_v$ are the previous ordinary contributions, and $m$ counts exits. Use the incidence price $81/16$ on $2d$ incidences plus one more per high pole. Add six times the gain and the ordinary direct prices. In sixteenths this gives the following lower terms beyond the high payment and $96(4d-1)$.

* An ordinary pole costs 96 at o or 356 at f, since the latter gets 508 from the cubic fifteen price against $9\cdot96$.
* Each interior o adds at least $\min(68,96(c-1))$. Indeed at a cubic it has $S_v=-1$ before the discount. At a hard port a seven adds 96 and an eight 68. At a soft port the additional 224 covers the decrease of 192.
* Each interior f adds at least $\min(-192,508+96(c-9))$. A hard port adds $96-288$ and a soft port gets an additional 448 against a decrease of 384.

These are exactly the payments checked in §1. Even the smallest exceeds 65 in full units. No loss term or excess degree has been spent.

## 3. Direct payments in the remaining theta cases with at least three highs

For oh with $d\ge6$, or hh with $d\ge6$, the $2d+1$ or more high incidences pay at least $1053/16>65$.

For hh with $3\le d\le5$, count two extra incidence prices, one per pole. At degree four the fourth incidence is unused by any cycle of scale at most 32 by isolation. At degree $D_x\ge5$ use the degree-excess term proportionally on the three incidences at this pole. It gives
$$
 \frac{159}{16}\frac{3(D_x-4)}{D_x}\ \ge\ \frac{81}{16}.
$$
This is disjoint even for shared poles. Thus we have at least $10\cdot81/16=50.625$. A cubic fifteen suffices. At a fifteen port one can open its arm at an incident edge, getting six plus twice the active value, together with 28 if soft. This also suffices.

Otherwise there are twelve ordinary vertices, all o. At most six are eights. In fact summing the upper inequalities $j_i+j_l+d_i+d_l\le5$ on the three pairs gives this, where $j_i,d_i$ count eights and internal highs on arm $i$. Use the largest mass losses on two different arms. Each soft port already supplies 14 plus a loss of three. Two hard ports on different arms give total loss at least eight, as do adjacent ports on one arm. In every other case with ports there are at most two, so there are at least four cubic sevens. Their price seven plus twice a loss of four suffices.

With all ordinary vertices cubic, a seven can lose one on removal of at least one of its two arm edges. There are at least six sevens, meeting two or more arms. Mark each incident arm edge giving loss one at a cubic ordinary vertex, with multiplicity. A seven supplies two marks and an eight one when its arm turn is hard. Each defect subtracts one from this count. With $F_i$ defects on arm $i$, lower sums give $F_i+F_l\le1+d_i+d_l$. Thus there are at most four defects and at least fourteen marks. Unless some edge has two marks or a high-incident edge has a mark, at most nine marks are possible, one on each ordinary-ordinary edge. Consequently one opening gives at least $3/2$ loss including one half per lost high incidence, and on a different arm we can obtain at least one more. Together with the six sevens the price reaches $50.625+10.5+5>65$.

## 4. Gathering the exits at one high

Now take a bundle of $k\ge3$ arms between two highs x and y, with four o inside each and no other vertex. This includes the last theta case. Use the same random colours and induction as BALANCED. Select the bundle on opposite colours and orient from A to B, say x to y. **Move every ordinary exit of this bundle to x.** Keep one virtual edge xy with edge charge five, so the full passage has allowance $J=6$. Apply a linear discount
$$
                  (0,\ 12,\ 12,\ 4)
$$
on the four exit positions of each arm in order from x. An exit need not exist at every position. Treat every used exit as active, including a zero-discount exit. As in BALANCED, if the virtual edge is used the active exit is attached and receives an additional discount nine only in the induction. Otherwise it is pending and requests y.

For a present exit $i$ let $c_i$ be its discount. The required inequalities are
$$
 w(x,y)\le6,\qquad w(i,x)\le1-c_i,\qquad w(i,y)\le6-9-c_i,\qquad
 w(i,j)\le1-c_i-c_j.
$$
For each pair use just three arms including the specified locations. With the conservative data, the four values of $w(i,x)$ in order are $-48,-33,-18,-3$ and those of $w(i,y)$ are reversed. On one arm the pairs in lexicographic order give $-42,-27,-12,-42,-27,-42$. On distinct arms the score is at most $-30$. These bounds follow by enumerating the simple paths, also tested in theta.py in both directions. They use the third arm in the comparisons between different arms.

For two pending exits at x requesting the same absent y, use the last inequality and allow the path to omit x or use y. All other cases use precisely the other three entries, since there is no moved exit on the B side. Pair uniqueness is checked in §2. In the induction of BALANCED §4 the new virtual edge costs at most $2\cdot5-9=1$ across a cut at a request. A collision with any other type thus costs at most three. No new exit is inserted, the triggering exit becomes attached and an existing attached bonus is retained whenever its exit is retained. Indeed a split A vertex already has a pending exit. An attached exit there could coexist only by a third incidence. In a terminal lift any omitted original high accounts for both contacts of this particular replacement. Paths at the other pieces therefore still use their recorded tree locations. Lifts use an exterior edge so §1 applies. This proves the same induction and cycle bound three.

The projection preserves both old high-side parities. Give the virtual edge the parity of the old arm incidences at y, which equals that at x plus the moved exit parity. There are no new XOR terms or new pruned edges. A prior pocket boundary contains no edge of this piece, so the earlier bypass and deletion proofs are unchanged. At an end needing a further nonbridge in the block argument, a moved exit there suffices. Otherwise if there is any other original incidence there, form a cycle at that high through this incidence and just one of the arm incidences, by connectivity on removing that high. This gives virtual coordinate one, since no exits moved to the end in question. The nonbridge survives pruning as in BALANCED. If all incidences at the high were arm incidences, no other piece uses that high. Every arm has a cubic ordinary vertex, since deleting its four interior vertices if all ports gives deficiency $D-4$ and loses at most 32 weight, contrary to H3. Rank loss $k-1$ is covered by $k$ cubic vertices and $2k$ high incidences in the degree argument. Any remaining virtual bridge has positive charge.

In one orientation the signed gain on selection is
$$
                  -4+\sum S_v+\sum c_i
$$
by the virtual correction $J-2=4$. Each orientation has probability $1/4$. Thus in (3) the constant costs twelve, each old ordinary contribution enters as $3S_v$, and a present exit adds six quarters times the sum of its two oriented discounts.

Count an ordinary vertex together with its direct price. At an end position a cubic gives at least $-3+6=3$, at a middle position at least $-3+36=33$. A port gives at least three, and a soft port gives at least eleven. Indeed hard sevens give three, hard eights $17/4$, and changing to soft adds fourteen and loses six. In addition every arm has $81/8$ for its two high incidences. Open any $k-1$ arms. For an opened arm with both middle vertices ports choose their common edge, giving eight in mass loss less one per soft middle port. The increase in the soft prices covers this shortfall even with the factor two. If some middle vertex is cubic the price of 33 suffices without using any loss. Thus each opened arm pays at least $81/8+12+16$, and the unopened arm at least $81/8+12$. After the constant twelve the result exceeds $32(k-1)+3/4$.

## 5. Checks and conclusion

    python3 -I theta.py 1
    python3 -I theta.py -1

See [forward](theta.1.log) and [reverse](theta.-1.log). Increasing each contraction discount by one makes 42 tested passage comparisons fail with oo poles and 12 with oh poles. Increasing all gathering discounts by one fails the attached bound in both orientations. These are positive checks of the rejection tests. The two orders share the same formulas.

Use one deletion in each chosen arm. The bundles and circles have disjoint ordinary sets and disjoint high incidences, with the extra fourth incidence in §3 on no other small cycle. High losses are charged by removed incidence only. All payments therefore add, with the first two windows still paid by DEGREE_PRICE. If any listed bundle or isolated circle is present its surplus covers the worst constant $-3/4$ in (3). If none is present use the no-survivor clause there. This proves the stated conditional exclusion.
