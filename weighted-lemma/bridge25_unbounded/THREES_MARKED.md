# Allowing three missing incidences in a heavy block

Proposed, 26 December 2026. Assume [THREES_DEFICIT](THREES_DEFICIT.md) and its inputs, in particular the combined argument [HEAVY26](../bridge25_night/HEAVY26.md). Here the thresholds are different for blocks of low rank.

## Statement

In a finite simple 2-connected witness-free B, distinguish independent high vertices of **degree at least three**, with unit turns. All ordinary vertices are heavy, of degrees two and three, with degree two called a port. Let $\Delta=15(d-2)-b$ with d the port count and b the weight. A mark is required at each high of degree three. Call their number l. Also mark ports so that each path between distinct highs whose interior consists of ports contains a mark **in its interior**. At most three marks in all are permitted. Let h count highs. Then

* for $h\ge2$, $\Delta+15l\ge48$,
* for $h=0,1$, $\Delta+15l\ge30$, and the bound 48 holds if $q(B)\ge4$.

The conclusion is unconditional on the existence of an exterior graph. In particular the previous condition on four consecutive ports is dropped.

Suppose the relevant assertion fails. Charge 15 per missing high incidence, so the effective deficit is $\Delta_*=\Delta+15l\le47$ or, in the small-rank cases, at most 29. In the first comparison of THREES_DEFICIT we can pay each high of degree three as though it had degree four, including a spare fourth incidence as needed. Indeed the formula with actual degree gives the high part before losses
$$
 (15d_h-33-9\beta)+\lambda
$$
per high, using the true unit weight term. It costs exactly 15 to replace three by four in this expression. Do not invent a mass loss at an artificial incidence. The constant improves by $15(1+\beta-\lambda)>22$ per mark of this kind, since $E_B=-\Delta=-\Delta_*+15l$. Thus the change is paid. In the second comparison with $\beta=1/2,1$ the same replacement leaves a further $15\beta l$. In both comparisons the upper bound on S in (2) improves by $15l/8$.

## Rank without the local cubic counts

We only need positive rank of each simultaneous signed graph, with only the earlier stars or with all stars. Every original edge outside the replaced regions remains a nonzero coordinate by projection and the bypass argument of DEGREE_STAR and DEGREE_CUTSTAR. This includes the exit edges at any pruned cut pair, which are external to all the other replacements since their ordinary endpoints on the pair are private. At a high shared by two permanent stars, each spoke is nonzero by connectivity off that high. Thus a zero rank would require B to be one entire permanent star region, with no exits.

A triangle or one-high circle would have a high of degree two. An unbalanced or three-high singleton, an ordinary-ended theta, a bundle with an extra internal high, a signed oo theta, and an occupied four-arm signed region all have a high of degree two inside. The other two-high circles also have such a high. In a DUET, even the two original wings require at least four marked gaps if there is no exit. Indeed in each of the first two path shapes the two gaps excluding the common position each need a mark, and in the third shape the same holds of the two single-position gaps. Each ordinary or pure parallel arm on high poles with no exits requires a port mark. There are at least three, and at exactly three both poles also need a high mark. This is impossible.

The only remaining whole signed region is an all-seven nine with no exits, of rank one. It has $\Delta=42$ and satisfies the statement. This argument also handles the use of a virtual spoke of cost zero on a high with no exterior incidence. Such a spoke contributes nothing. A positive bridge cost can be omitted in a lower bound on the original signed sum. Negative spoke costs at a high of internal degree two are still on nonzero coordinates, because its actual degree is at least three. The one possible negative spoke at a high of internal degree three is treated below.

The initial comparisons still give $q(J)\ge1$ by the same projection argument and the rank-loss formula. Structural arguments based on the degree bound use the distinguished high set, regardless of a high having degree three. In particular at an ordinary branch degree three leaves no further incidence, and at a high the only required exterior incidences in the comparisons occur at internal degree two, apart from DUET.

## Modifications through 16

A triangle has an exit by connectivity off its high. The nonzero XOR proof applies at degree three. The same holds for the pentagon calculations. Keep all earlier opening choices for the first comparison.

For unbalanced and three-high singletons use DEGREE_SINGLETON, now with **all** exit masks. In the unbalanced case use the term on $1,3$ whenever 3 is present, understanding that in the absence of 1 it is a single linear discount. In the three-high case try every discount 0 through 14 at z and keep the largest feasible gain. This does not affect the global order on x and y. All the full prices are at least 64 and the gains at least four. For the initial-only comparison, cut at an incident port instead when this improves the estimated loss. Each has $4G+A_{1/2}\ge32$ and $8G+A_1>40$ on its own positions. The finite checks are below.

For balanced two-arm classes at $k=2$ with no extra arm, the cut-pair hypotheses still imply one exit per arm. Otherwise run DEGREE_UNCUT with all masks. With at least one exit the full prices and both initial prices hold. With no exits reserve an additional 2.05 for the full price, since the minimum is 61.9517. In the initial-only comparison use $4G+A_{1/2}\ge24$ and $8G+A_1\ge32$ there. Such a class uses at least two different port marks.

For $k\ge3$ without an extra arm use DEGREE_STAR16 and increase the base discount from two to three on the side with more exits. Opposite pairs now use at most five before terminal improvements, same-side pairs at most six, and a single exit at most three. Consequently
$$
                    G\ge2k+2m-2+\lceil m/2\rceil                     \tag{3}
$$
where m counts exits. At $m\ge1$ the full-price calculation at the end of DEGREE_UNCUT now passes, since
$$
 2k I+1.4923(m-1)+gG+2(8k-3m-2)+0.10815m-0.1236(2k-m)-32k
$$
is at least 2.91 at $k=3,m=1$ and increases in both parameters. At $m=0$ use loss at least $8k-F$ with F the number of soft turns, and port bonus at least $9F$. This gives
$$
 2kI+g(2k-2)+16k-0.2472k-32k>0 .
$$

For an unpaired full extra-arm class with $k\ge2$, keep the discounts of DEGREE_ALL16. Among the $2k+2$ ordinary positions the old signed contribution is at least $2k-2m-4$: the ordinary arms have at most one soft position, each extra-arm position contributes at least $-1$. Thus $G\ge2k+4m+6$ without counting extra-arm exit discounts. The full price follows even with the rough lower bound
$$
             (2k+4)I+g(2k+4m+6)+2(8k-3m-1)-0.1236(2k+2)>32(k+1)
$$
using the loss on the k middle edges.

In a DUET with no additional copy, the old ordinary contribution on the original seven positions plus twice the number of exits is **five**, since only the common position is an internal cubic and the other positions are all hard sevens. Thus the initial star gain is at least $4+5+10=19$ regardless of the exits. This pays 128 already with the eleven high incidences. With additional copies keep the rule of DEGREE_DUET. Even at zero exits an added arm gives
$$
                 2I+2g+16-0.2472>32.
$$
If X is the distinguished high but has no exterior incidence, it has degree three in B and one mark. Use no discount at X. It cannot be a terminal. In this case neither wing has the first shape. With no added copy take five on each of Y and P, both of internal degree two, and two at all exits. With any added copy take **six** on all exits and zero on all highs. The local comparisons when X is omitted are checked below, using the same restriction to two copies as in DUET. If there are n added copies there are at least $4+n-2$ exits, since only two port marks are available by the degree of X. Relative to the old rule with three on all exits the change loses ten at X and gains at least $3(n+2)$ on ordinary exits. At $n\ge1$ this loses at most one, covered by the original surplus $11I+19g-128>8$. Equivalently, the new gain is at least $18+\sum(2+m_i)$, sufficient also for the initial-only comparison. All nonzero tests, the high-intersection proof and the step bound on upper sums are unchanged.

## Modifications at 32

* For a nine with four consecutive ports, cut at that run and discard the rest of the run edges, now on no cycle. This does not drop additional rank. The lost allowances and soft bonuses give at least $4\cdot4\cdot1.96$, and a cubic seven outside gives at least another 1.70. Without any cubic the entire graph is that nine. Thus the RESCUE lower count is valid whenever needed. In a two-high circle of ISLANDS the all-port case directly permits an adjacent port deletion since there are only two highs and eight ordinary positions.
* In the pure-group payment of PURE allow a loss of 1.40 for each arm without a cubic. This restores exactly the change in its lower bound, and every deficient arm contains a marked port.
* In SINGLE (2) and its uses with a reduced opening probability in DOUBLE, pay up to 1.60 per link needing a missing cubic on a gap between highs. Indeed for three nonadjacent or four nonadjacent hard seven ports the ordinary loss still supplies at least $4(1.96)(2/3)>5.22$ against at most $4(1.70)=6.80$ or $3(1.70)+1.40=6.50$. Four nonadjacent ports require at least three internal highs so the extra 1.40 is not sought. The adjacency conclusions used in the old proof require the absence of port-only high gaps only in precisely these cases. An adjacent hard pair gives more than the full demand. The requirement to have a mark in these cases can also be seen directly: with four ordinary positions, three nonadjacent ports require at least one intervening high. The high-to-high paths on this arm alone then require at least two cubic positions in the absence of marks. Branch positions are ordinary cubics and count among the four. Every all-port gap involved here lies within this link between successive highs, so the port mark is private. In a four-unit link with an ordinary branch there are at most three private vertices. For three nonadjacent private port positions the same count applies. A hard eight port or a soft port on the link only helps the loss estimate or gives its bonus. The uses of the three-position links need no such extra payment.
* For all these extra amounts charge only the affected private seven positions. In the two-class argument payments use unmarked links or private positions, with the corrections for shared positions already in DOUBLE and DEGREE_PEEL. For clarity, a private link position here lies strictly between the two side trees of the **class**. If it is shared with another class, account only in the class that keeps the position in those corrections. Dropping a full private-link contribution or a full incremental allowance at a shared position drops the corresponding mark as well. A port on a link shared on both its incidences cannot be the far endpoint of another class's intersection: such an endpoint has degree at least three in the union. Its only possible use in a shared path is as the middle of a two-edge overlap, and that position lies on a marked contact path. Thus on unmarked links the costs are disjoint. Even allowing two charges of 1.60 at each port mark would suffice in the next estimate.

The area through 16 uses its private ordinary positions. The 32 operations avoid all its ordinary positions except the explicitly paid triangle contacts, where a surviving triangle position cannot be a port. Consequently a reserve of 12 exceeds all monetary shortfalls: at most one charge 2.05 at a zero-exit balanced class, and at most three marks charged $2(1.60)$ each. The first comparison now gives a contradiction if a cyclic tail survives, since $95.99-70-12>0$. As in THREES_DEFICIT the 32-span in J is therefore full. The trimming of a port run removes no additional cycle and can be omitted when comparing actual rank. A restored cut disabling such a run would change the bound 12 per restored edge. Treat the opening and the trimming separately: only cut a run if its circle is still present, in which case this cut is active. A nine with four consecutive ports cannot disappear because of a prior deletion on another class, as this is the single-circle case. No high or ordinary incidence of the run can be restored by skipping an inactive cut. This justifies the same allowance comparison.

## Initial-only comparison

Use the two comparisons from THREES_DEFICIT. In changing initial openings preserve their number. Take one private edge per triangle or singleton, and one on each arm except the retained one in a bundle. Never use the common edge of paired wings. At each cut cancel its coordinate with the still present pivot cycle, then split every resulting even set into simple circuits. This projects onto the retained space and keeps the mass of each summand at most $39+19=58<65$. If $h\ge6$ use $\beta=1$. At $k=2$ use the mask price including 32 at zero exits. At $k=3,m=0$ the gain bound (3) gives only four in total for two openings. Use the losses as well. With $m\ge k-3$ one has $G\ge 4k-8+\lceil m/2\rceil$. At each initial opening take a middle edge, choosing the one surviving arm to maximize total loss. The loss is at least
$$
                   (k-1)(8k-3m-2)/k.                               \tag{4}
$$
At $m\ge k-1$ the gain alone suffices. At $m=k-2,k-3$ the twice-loss contribution is at least $2(k-1)(5k+4)/k$. The gain shortfall relative to $4(k-1)$ is at most two at $m=k-2$ and at most four at $m=k-3$. For $k\ge4$ the bound $2(k-1)(5k+4)/k\ge36$ suffices. At $k=3,m=0$ the loss is 16 unless there is a soft port on the opened arms, in which case it is at least 15 and we have the soft bonus. This gives at least 32 besides $8G$. At $k=3,m=1$ use $8\cdot7+2(2/3)19>64$ from (3) and (4). This verifies the claim for $h\ge6$.

For $h\le5$ use $\beta=1/2$. Now $G\le12$ by the upper bound on S, ruling out DUET and ordinary-ended thetas by their gains of at least 18 and 21. To rule out a full extra arm count its $s'$ exits. At least $k-m+2-s'$ port marks are needed, hence $s'\ge(k-1-m)_+$. Restoring the extra-arm exit discounts gives $G\ge 2k+4m+6+3(k-1-m)_+\ge 5k+3>12$ for $k\ge2$. This also exceeds $4k$ for the preceding comparison. The only possible shortfalls on initial payments are eight for an uncut zero-exit pair and the following table from (3), (4) and $1.5(m-1)_+$. The entries are upper bounds on $32(k-1)-4G-A_{1/2}$.

| k | m | minimum G | shortfall at most |
|---:|---:|---:|---:|
| 3 | 0 | 4 | 18.67 |
| 3 | 1 | 7 | 10.67 |
| 3 | 2 | 9 | 5.17 |
| 3 | 3 | 12 | 0 |
| 4 | 1 | 9 | 19.5 |
| 4 | 2 | 11 | 14.5 |

At least $k-m$ marks are needed on the arms alone. Thus at most one listed class can occur: two require at least four marks or combined gain above twelve. A zero-exit pair may accompany the row $3,2$ or $3,3$ only, with total shortfall at most 13.17. At five highs use $Z\ge0$ and at four use $Z\ge23$, giving at least 41 of slack. At three highs use $Z\ge27$. Indeed in an oo theta a fifteen requires at least four highs by DEGREE_THETA32, an fh or oh theta likewise, and in an hh theta the poles cost even less in the half-sum. The other shapes were covered already. Thus $-71.5+67.5+27=23$ suffices.

At two highs the only possible positive shortfall is on **one** balanced bundle on these poles with at least one all-port arm. There cannot be two separate bundles since their arms would make one class. Leave one such arm intact for the initial comparison. At $k=3$, $G\le8$ permits only $m=0,1$, so the loss is at least $8(k-1)-3m-2$, enough to bound the shortfall by 20. No larger k occurs. At $k=2$ retain the other arm for the initial deletion, with possible shortfall eight only if there are no exits.

Every 32-class in J in this case is a circle. For oo with two highs the arm high counts are $1,1,0$. The two one-high pairs require hard turns at both poles on different turns. Both poles must be eights. On the two-high pair they then both turn soft, impossible. Thus three or more labels require a parallel bundle on the two highs, with each arm of U length four. Such an arm cannot coexist with the intact all-port path of U length two, since closing along it gives length six. The intact path has no internal exits. Therefore $Z\ge34r$.

Here $r\ge2$ whenever needed. If $k=3$ there is no other initial region by (2) and the minimum gains of one-high pieces. At $q(B)=3$ the only possibility from the degree count is $K=8$, no ordinary cubic, or smaller K with a deficient high. In the latter case $l\ge1$ forces $m=1$ or more by the mark budget, and the gain bound tightens to $G\le\lfloor(95-15)/8\rfloor-3=7$. In fact with a deficient high there is no need for $r\ge2$ if $m=1$, since the gain in (3) is then at least seven, the loss is at least eleven, and $-71.5+45+7.5+34=15$ covers even the bound $64-28-22=14$. If $m=0$ no high can be deficient. At $K=8$ with no ordinary cubic, all four high-to-high links need marks, impossible. For $k=2$ the same extra 7.5 pays when $l>0$. Otherwise $q(B)\ge3$. If there is an additional initial region it must be a one-high piece, and its cubic position implies $q(B)\ge4$. No other initial region fits (2). This proves $r\ge2$ whenever needed. Two circles now give $-71.5+45+68>20$.

For $h=1$ and $q<4$ the deficit assumption is $\Delta_*\le29$. The upper bound $8S\le68$ permits only a pentagon as an initial opening, whose charges already suffice without the high payments. All classes in J are circles by the same classification. Thus $Z\ge34$ and $-44.5+22.5+34>0$. At $h=1$ with $q\ge4$, at most one initial opening is possible since $G\le7$, giving $Z\ge102$. At $h=0$, no early opening occurs before the 32 band. All classes are separate circles. Either a cyclic tail survives or J has all its cycle space generated by these circles. In the latter case 2-connectivity forces B to be one circle, already checked. This proves the claim.

## Reproduction

Use the files of DEGREE_SINGLETON, DEGREE_UNCUT and DEGREE_DUET as local comparison inputs. The script loads just the functions preceding their respective original enumerations.

    python3 -I threes_masks.py 1
    python3 -I threes_masks.py -1

Both orders check 535 DUET pairs in the exceptional layouts, 1,408 uncut tests and 1,360 singleton tests. Raising the DUET demand by two gives four failures, requiring 65 on the singleton tests gives six. The uncut minimum at zero exits is 61.9517. The zero-exit half-price bound is checked at 24. Removing the full reserve, requiring 32 at half price and 33 at unit price give 2, 10 and 2 failures respectively. The logs are threes_masks_1.log and threes_masks_-1.log.
