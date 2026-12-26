# The price of the 32 band

**Proposed reduction for review.** Use DEGREE_PACK, DEGREE_JOINT and the inputs there. Assume $h\ge2$ highs and all other rows heavy. Write $K$ for total high degree, $a,j,f$ for the numbers of cubic sevens, eights and fifteens, $p_7,p_8,p_{15}$ for the port counts and $z,e,y$ for the port counts at the smaller lower end for each of these three rows respectively. Let $E=b-15(D-2)$. Use the half-integer assignment of SIGNED with its corrected formula
$$
 S=h-a-j-9f+p_7-3p_{15}-2z-2e-4y,
$$
so $8S=9h+30-E-a-7p_8-57f-24p_{15}-16z-16e-32y$.

## The surviving mass

Define a mass allowance $M$ by counting $4,4,6$ respectively at the cubic ordinary vertices and the actual lower turn at every port. At a high of degree $d$ count $d/2$. After deleting edges, count zero at ordinary vertices of degree at most one and just the surviving lower turn at degree two. Count $\lfloor d'/2\rfloor$ at each high of current degree $d'$. In the resulting graph, a simple cycle has total mass using one unit per high traversal at least its actual lower end, which exceeds the dyadic scale $P$ of its original mass window by FREETRI. Use the original metric for identifying windows, independent of these allowances.

Let $R$ be a number of deletions leaving only windows $P\ge64$. Let $L$ be the total fall from $M$ after them. For the original binary rank $q=1+(a+j+f+K-2h)/2$, DEGREE_PACK yields
$$
 q\le R+(M-L)/16.
$$
The weak version includes $M=L$ and allows deletions which cost no rank. In particular, since $M=4(a+j+p_7+p_8)+6(f+p_{15})+K/2-z-e-2y$, for any $\beta$,
$$
\begin{split}
32R\ \ge\ & 2-30\beta +(1+\beta)(E+a)+(57\beta-11)f
  +(7\beta-1)p_8+(24\beta-12)p_{15}\\
 & +(2+16\beta)(z+e)+(4+32\beta)y+
       (27-9\beta)K/4+(33+9\beta)(K-4h)/4+8\beta S+2L.             \tag{1}
\end{split}
$$
Indeed $32q-2M=2+E+a-11f-p_8-12p_{15}+15K-33h+2z+2e+4y$. Add the zero from the $8S$ identity above with multiplier $\beta$.

## Buying the first two windows when $\beta=3/4$

Use the same classes as FREEEARLY. Pay 32 per deletion. We use only $81/16$ per high incidence, $7/4$ per cubic seven, twice the loss of current mass and six times the gains $G_1,G_2$ in DEGREE_JOINT. No smaller port or eight or fifteen price is used. The following are lower bounds on what remains after payment.

* Triangles use just their gain of eight, leaving 16 per triangle. One-high pentagons use their gain of five and two of the units available from their two high incidences, leaving $65/8$ in high payments per pentagon. Unbalanced singletons use their gain of three and 14 out of $81/4$ available at the highs, leaving $25/4$. Ordinary-ended thetas use two deletions and all are paid by just 64 out of $6(7d+4m)\ge126$ from their gains. None of these cases needs the cubic seven payment or the mass loss.
* Every remaining class has $t$ two-ordinary arms between high ends, with possibly one extra arm having two ordinary vertices and an internal high. Use $\epsilon=1$ if this extra arm occurs. Charge $I=2t+4\epsilon$ high incidences, reduced by one half on a shared high-ordinary edge, and give half payment for a shared cubic seven. These accountings are disjoint by FREEEARLY. The first $t$ arms have $m$ exits, $P=2t-m$ ports, $F$ defects (turns with lower end three) and $b$ eights. Write $A$ for the number of available cubic sevens in this whole class with that half-counting. The extra arm has two cubic sevens, since each is between highs and cannot be a port by H3. If $\epsilon=1$ all arms use only sevens, by the three-high cycles. When $t\ge2$, $F,b\le1$, and the first $t$ arms share no ordinary vertex with any other class. If $t=1$ then $\epsilon=1$, $I\ge11/2$ and $A\ge5/2$ since the first arm needs at least one cubic vertex. Open it by one deletion. Already $(81/16)I+(7/4)A\ge1031/32$.
* For $t\ge2$, open all the first $t$ arms if $\epsilon=1$, and all but one otherwise. On each opened arm delete the edge between its two ordinary vertices. Neither can now appear on a cycle if a port, and each cubic seven on an exceptional turn now costs at most three. Thus an opened arm contributes to $L$ at least $2+3P_i-F_i-b_i$, where the counts are restricted to that arm. The term for a port at lower end three loses exactly one against four and any eight has been discounted. These losses are disjoint. Write $\ell$ for the resulting lower bound per class.

For the last case the available amount is
$$
                        (81/16)I+(7/4)A+2\ell+6g.                    \tag{2}
$$
When $t=2,\epsilon=0$, open an arm with a port if there is one. Then $I=4,A\ge m-1,g\ge1$. For $m=2,3$ one has $\ell\ge3$ so (2) is at least 34. For $m=4$ open an arm with $F_i+b_i\le1$, possible since $F+b\le2$. Then $\ell\ge1$ and (2) is at least $67/2$. These exceed 32.

When $t=2,\epsilon=1$, one has $I\ge15/2,A\ge m+3/2,\ell\ge3+3(4-m)$ and $g\ge1+m/4$. For the latter use DEGREE_BONUS and $b=0$, so in particular the cut-pair row gives $8-m-2F\ge6-m\ge1+m/4$. The minimum of (2) with these bounds is at $m=4$ and is at least $2099/32>64$.

When $t\ge3$, use
$$
 I\ge2t+7\epsilon/2,\quad A\ge2t-P-1+5\epsilon/2,\quad
 \ell\ge2t+3P-7+6\epsilon,\quad g=3t-P-1.
$$
Indeed for $\epsilon=0$ the one unopened arm sacrifices at most five in the loss estimate, and for $\epsilon=1$ we have $b=0$. Substituting gives a lower bound
$$
                  285t/8-7P/4-87/4+1091\epsilon/32.
$$
Since $P\le t$, this exceeds $32(t-1+\epsilon)$.

For disjoint accounting with the triangle openings, a three-high four-ordinary cycle cannot share an ordinary vertex with a triangle. Such a meeting shares an edge. A one-edge meeting with the other vertex outside the cycle gives a symmetric difference with either five ordinary vertices or four ordinary vertices and four highs, both impossible. A two-edge meeting with an ordinary middle would leave three ordinary vertices. With a high middle it would leave a two-high four-ordinary cycle sharing an ordinary vertex with the triangle, impossible by FREEALLARM. A third meeting vertex on the cycle in the one-edge case gives a chord. The endpoints of that chord cut the seven-cycle into paths of two and five edges or three and four edges. The latter gives a quadrangle, and the former a two-edge meeting with a triangle, already excluded. This checks the only additional triangle case not already dealt with by DEGREE_JOINT and its inputs.

## What remains

Make the indicated openings at scales 8 and 16. Let $R_{32}$ be any number of further deletions hitting all surviving scale-32 cycles, for example the dimension of their binary span by choosing independent edge coordinates. Write $K',a'$ for the high incidences and cubic sevens not used by the classes at scales 8 and 16, counting a shared incidence or vertex just once. Let $L'$ count any further mass losses beyond those actually spent on the first two bands, including unspent losses there. Let $U$ denote the payments left in those classes from the same four terms used for (2), excluding any unspent mass included in $L'$. No incidence, seven or mass may be counted twice, including in $U$. Then
$$
\begin{split}
 32R_{32}\ \ge\ &-5/2+7E/4+81K'/16+7a'/4+127f/4+17p_8/4+6p_{15}\\
 &+14(z+e)+28y+159(K-4h)/16+6(S-3-G_1-G_2)+2L'+U.                     \tag{3}
\end{split}
$$
The terms after the constant are nonnegative. In particular if a first-band or second-band class was present its leftover exceeds $3/4$ except possibly for the $t=1,\epsilon=1$ case. That case too leaves enough if unshared since then $I=6$, and if shared there is just one defect on the whole cycle by FREEEARLY. If the defect lies on the first arm, the edge joining its two ordinary vertices still gives at least one unit of mass loss. If both shared partners are being opened, the perfect vertex responsible for this unit is not shared. If the defect is on the extra arm, the first arm is unshared and gives the same saving. Thus $2L'+U>3/4$ whenever an earlier class was present, taking all the losses. If none was present all $K\ge4h$ incidences remain. Consequently a cycle in the 32 band is required after these openings. Inequality (3) still needs an upper bound on $R_{32}$ to finish the exclusion.
