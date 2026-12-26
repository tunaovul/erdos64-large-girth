# A deficit of 48 for a heavy core

Proposed, 26 December 2026. This strengthens [HEAVY26](../bridge25_night/HEAVY26.md) conditional on its stated inputs. It uses [THREES_TAIL](THREES_TAIL.md) and the existing early calculations. The new finite check is on 922 two-arm cases. The hypotheses below are local. In particular, no bound on the order in terms of the number of ports is required.

## Claim

Let B be a finite simple 2-connected graph with independent highs of degrees at least four and ordinary vertices of degrees two and three. There are $h\ge2$ highs of degree sum K. Ordinary rows are heavy and high turns are units. Port means an ordinary vertex of degree two. Require the following three conditions.

1. There is no power witness on any cycle.
2. No path between two different highs has only ports internally.
3. On every circle of nine sevens, no four consecutive positions are ports.

For $d$ ports and total weight b one has
$$
                         \Delta=15(d-2)-b\ \ge\ 48 .                 \tag{1}
$$
For instance this excludes an instance with at least two highs and one light ordinary vertex v if removing v produces such a B with the same highs. Indeed at most three ports are added and at most three weight is lost, so $\Delta\le45+3-E\le47$. The claim does not assert that B always has these properties.

The structural, price, rank and joint lifting arguments in HEAVY26 apply as stated to B, starting after the initial reduction to $h\ge2$. The use of H3 on a port chain in those arguments is covered by condition 2, including the tests for a cubic position on every high-to-high arm. In particular a port between highs is impossible. A chain returning to its own high and having no internal exit contradicts 2-connectivity. The four-port use of H3 in RESCUE is exactly condition 3. Neither E nor the original lower bound on q is needed for the simultaneous rank test $q\ge1+(\#\text{ordinary cubics})/2+K/4$. When using a numerical estimate from an early file, only the local comparison and the baseline three in the quotient are used. The inferences in those files which substitute $E>0$ or strengthen the baseline to four are not needed here.

## If any rank survives

Assume $\Delta\le47$, so the substitute $E_B=-\Delta$ for E is at least $-47$. In the price identity of HEAVY26
$$
 C(E_B) = 2-6\beta+30\lambda+(1+\beta-\lambda)E_B
         \ \ge\ -0.4903-47(1.47685)>-70 .
$$
The rest of the right hand side pays $32R$ by that proof. For the rank comparison, keep the first openings through 16, giving J as in PROJECT. Now actually make only the subsequent prescribed deletions which hit a still intact 32-cycle. This skips no necessary deletion, since an edge presently on no such cycle cannot be part of one after further deletions. Keep the signed estimates and the loss payments of the **full** prescribed list, without altering the price account.

Indeed suppose the actual final rank t is positive. Let M be initial allowance, L the loss for the full list and U the number of skipped deletions. Current allowance is at most $M-L+12U$, since each restored incidence raises allowance by at most six. Apply THREES_TAIL to this actual graph. The original rank q satisfies
$$
 32q+95.99\le32(R-U)+(2-0.0309)(M-L+12U)
                      \le32R+(2-0.0309)(M-L).
$$
The price identity therefore improves by $95.99$, impossible. Thus $t=0$.

Write $r=q(J)$. The span of the 32-cycles of J now has dimension **exactly r**. Indeed each actual deletion after forming J lowers the rank by one and lowers the dimension of this span by at least one, since some such cycle uses the deleted coordinate and surviving short cycles avoid it. This argument works even with additional unneeded deletions on the full list.

## Initial payments only

We switch price identities. Use only the initial openings of the triangles and the 16-classes, exactly $R_0$ of them. Let $B_0$ denote their remaining allowance as in TAIL, and $L_0=M-B_0$. The initial choices of edges will be specified where necessary. They may be made differently for this comparison. For a change of choice the same full-span assertion follows from projection. In detail, express all original even sets in generators through scale 32, using the initial opened cycles in their order and the just-proved basis for J. At any new initial opening add its intact short cycle to each generator that uses its edge. On decomposition into simple cycles these have mass at most $39+19=58$, so all new generators are still through scale 32. At the end only generators at 32 remain. The earlier rank $R_0$ is unchanged since one cycle is opened at a time.

Use the early signed comparisons of DEGREE_ALL16 only. With the notation of HEAVY26 their gains G satisfy
$$
  3+G\le S,\qquad 8S\le9h+77.                                       \tag{2}
$$
The signed graph retains positive rank. Its rank loss is at least $R_0$, since the cut-pair replacements can only lose more than the initial openings and the other early signed operations each lose their region rank. Thus $r=q-R_0\ge1$.

The allowance $B_0$ is at least $16r$ by DEGREE_PACK at 32, since the 32-span is full. Put $Z=2B_0-32r\ge0$. Use DEGREE_PRICE (1) with $\delta=\lambda=0$, retaining this Z in place of the tail slack. Explicitly
$$
 32R_0\ge 2-6\beta-47(1+\beta)+8\beta G+
       (27-9\beta)K/4+(33+9\beta)(K-4h)/4 + Z + A_\beta ,
$$
where
$$
 A_\beta=(1+\beta)a+(57\beta-11)f+(7\beta-1)p_8+
 (24\beta-12)p_{15}+(2+16\beta)(z+e)+(4+32\beta)y+2L_0.
$$
All terms of $A_\beta$ are nonnegative at the two choices $\beta=1/2,1$.

Here is the initial gain table. Counts and charges in different regions are disjoint. An extra arm means one with an internal high, beyond k ordinary two-position arms on high poles.

| region | initial openings | lower bound on gain |
|---|---:|---:|
| triangle, FREETRI | 1 | 8 |
| ordinary-ended theta, DEGREE_ALL16 | 2 | 21 |
| unpaired pentagon, DEGREE_SINGLETON | 1 | 5 |
| unbalanced two-high or unpaired three-high singleton, DEGREE_SINGLETON | 1 | 7 |
| balanced two-arm, no extra arm, DEGREE_UNCUT or DEGREE_CUTSTAR | 1 | 5 |
| $k\ge3$, no extra arm, DEGREE_STAR16 | $k-1$ | $2k+2m-2\ge4k-2$ |
| $k\ge2$, extra arm, unpaired, DEGREE_ALL16 | k | $6k+12$ |
| paired wings and n added arms, DEGREE_DUET | $2+n$ | $15+\sum_i(2+m_i)$ |

Here m counts exits on the k arms and $m_i\ge1$ the exits on added arm i in the last row. For DUET retain the additional gain on each added arm by giving the three-unit discounts specified there.

At $\beta=1$ the term $8G+A_1$ exceeds $32R_0$ by at least **eight** whenever $R_0>0$. For each DUET extra arm with one exit, use also twice its initial mass loss of five upon opening it. With two exits its gain already suffices. All other assertions follow from the table. Moreover the total excess is strictly greater than eight in every nonempty case. A tied pentagon or balanced two-arm class has at least one cubic seven (the lowest pentagon gain is possible only in the three-exit case, and there are at most two eights there). It gives positive extra charge.

Consequently $h\ge6$ is impossible since $-98+18h>0$. At $h=5$ the same proof works when $R_0>0$. If $R_0=0$ use $\beta=1/2$, giving $-71.5+22.5h>0$.

## Two to four highs

Here $Z\ge23$ and at $h=2$ even $Z\ge27$. To see this, distinct classes in J have no common edge by COMMON. A long difference would require at least five highs. Allowances can therefore be counted separately for these classes, taking the floor of half the local incidence count at each high. Each class has all its pair cycles of U length eight unless it is a single circle, by CLASS and the need for five highs on a seven.

* A circle contributes at least $2(33)-32=34$ to Z.
* On three labels, half the total of the three cycle allowances counts each pole one and a half times. It overcounts allowance by at most three per pole. Thus the contribution is at least $3(33)-12-64=23$. With just two highs no fifteen is possible on any such pair cycle since $4U+t-2f_C\ge33$, and both pole corrections are at most two. This gives 27.
* At k labels with $k\ge4$, every split is of length zero by the pairing sums in CLASS, now all equal to sixteen. Thus the arms are parallel on two high poles. Each pair of arms has combined internal allowance at least 31, so summing gives at least $15.5k$ internally. The poles supply $2\lfloor k/2\rfloor$ further units. This yields $Z\ge 31k+4\lfloor k/2\rfloor-32(k-1)\ge34$ on the class.

Use $\beta=1/2$. By (2), $G\le11$, and at $h=2$ even $G\le8$. Thus only rank-one rows of the table and possibly $k=3$ without an extra arm occur. For one such rank-one region,
$$
                        4G_{\rm region}+A_{1/2,\rm region}\ge32 .
$$
Here are the details.

* Gain eight suffices directly. At a pentagon with gain seven and just one exit, choose the initial edge at a port. All pentagons with two or more exits have gain at least eight except the separated-pair exception of DEGREE_SINGLETON. On that exception, call the fourth position's eight indicator b. The gain is at least $-3+(1-b)+6+2=6-b$. Open at this port, giving loss four. If $b=1$ add the eight-port charge 2.5 and two cubic-seven charges totalling three.
* Unbalanced two-high singletons have gain at least nine. A three-high singleton has at least three cubic sevens, adding 4.5 to four times its gain of at least seven.
* In a balanced cut pair the gain is at least eight. In the uncut case use the two-arm gain formula of DEGREE_UNCUT, taking for the initial cut the better of the two middle edges. At three or four exits the gain is at least eight. With two exits the minimum of this price is 33, as checked below.

Finally a three-arm row is impossible at two highs by (2). Otherwise its price shortfall is at most 18. Indeed there are at least two cubic sevens, gain at least ten and two opened arms. If the gain is below twelve then $m=3$ and both opened arms have a port giving loss at least three each. If the gain is at least twelve the shortfall is at most sixteen. No second region can occur with this row by (2).

At two highs the right side of the price comparison less $32R_0$ is therefore at least $-71.5+45+27>0$. At three and four highs it is at least $-71.5+67.5+23-18>0$. This proves (1).

## Check

Run with assertions enabled in this directory.

    python3 -I threes_initial_check.py 1
    python3 -I threes_initial_check.py -1

The two orders evaluate the same 922 cases with the original uncut formula at the new prices. Increasing the required price by two gives failures. No assertion is made here for a core with a missing high incidence or a separated block violating the stated chain conditions.
