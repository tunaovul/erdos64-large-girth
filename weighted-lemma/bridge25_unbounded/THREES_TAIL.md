# The last occupied scale saves almost three ranks

Proposed, 26 December 2026. Use [TAIL](../astra64_close_V/round4/TAIL.md), including its allowance B in the remaining graph, [DEGREE_CLASS](DEGREE_CLASS.md) and [DEGREE_PACK](DEGREE_PACK.md). No assumptions about which early openings were chosen are needed. Only the remaining cycles are subject to the hypotheses. The result holds for arbitrary degrees.

## Terminal allowance

Suppose all remaining cycles have metric lengths in $(P,5P/4)$ for dyadic $P\ge64$, with the weights of TAIL. Their allowance, using one unit per high traversal, is at least $P+1$ per cycle. Every original ordinary vertex has current allowance at most six and is subcubic. If the remaining graph has positive binary cycle rank q, then
$$
                 32q + 95.99 \ \le\ (2-0.0309) B.                  \tag{1}
$$
If it has several components of positive rank, add 95.99 per such component. One can also split at articulation vertices, as long as the allowances are additive upper bounds on those of the split copies. In the given degree setting this follows because at most one cyclic block uses an ordinary vertex and the high allowance is the floor of half the degree.

In particular (1) is available if all ordinary rows except one cubic three are heavy. Give that vertex mass two, all other original masses as in [DEGREE_PRICE](DEGREE_PRICE.md). A cycle with $u$ sevens or eights, $j$ of them eights, $f$ fifteens, $N$ threes and $t$ highs has
$$
   m=4u+6f+2N+t,\qquad
   5b(C)-8m=3u+5j+27f-N-3t\ge 24f-4N
$$
since $t\le u+f+N$. Thus $m\ge5P/4$ for a cycle of scale P with $N\le1$ would give $5b(C)\ge10P-4$, impossible by integrality. The same window test applies to a single ordinary unit, replacing $2N$ by $N$ in m and $-N$ by $-3N$ in the middle expression, except when $t=u+1$, $j=f=0$ and $m=5P/4$. That exception is impossible since $5P/4\equiv0\bmod 5$ while then $m=5u+2$. The lower endpoint in either case does not exceed m. This is a tail result only, applicable once all cycles through scale 32 have been hit.

## Proof

Write $c_k$ for the coefficients in TAIL. Use the same openings from scale 64 through scale 32768. For scales from 65536 on, continue the paired openings or use any independent pivot coordinates, now with $c_k=4/k$. At each step
$$
                   c_k B - r \ \ge\ c_{2k} B'
$$
where r is the dimension lost there and $B'$ is the new allowance. This follows from the induction step in TAIL (for the large scales already from DEGREE_PACK and $B'\le B$). A cubic light has allowance two or one when it is trivalent, and becomes a leaf after two cuts, so it satisfies the same paired-loss rule.

At the last step with a nonzero rank, $r=q_{\rm current}$, since the graph left has rank zero. It suffices to show
$$
                   c_k B - r \ \ge\ 95.99/32 .
$$
For $k\ge64$, $kc_k\ge3.938$ and $(k+1)c_k\ge3.9997$. These are ten rational substitutions, reproduced below. As in TAIL, writing h for the number of classes with an even number of labels gives
$$
             c_kB\ \ge\ c_k (k+1/2)(r+h/3)/2,\qquad h\equiv r\bmod 2.
$$
This suffices for $r\ge3$ and for $r=2,h=2$. At $r=1$, use $B\ge k+1$ instead.

The only remaining case $r=2,h=0$ is a single class of three labels. Its three pair cycles are the three choices of two arms of a theta. Half the sum of their allowances counts every position of the theta once except that each pole is counted one and a half times. At an ordinary pole this costs at most three extra, and at a high pole at most half a unit extra. Thus
$$
                B\ \ge\ 3(k+1)/2-6.
$$
The estimate $kc_k\ge3.938$ gives $c_k B\ge3.938(3/2-4.5/64)>5$. This finishes the induction.

For a direct rational check run

    from fractions import Fraction as F
    c = F(4,65536)
    for i in range(15,5,-1):
        k = 1 << i
        c += (2-c)/(k+F(1,2))
        assert k*c >= F(3938,1000) and (k+1)*c >= F(39997,10000)
    assert 32*c <= F(19691,10000)

## Consequence for the early payment

In the price comparison of [ISLANDS](../astra64_close_V/round4/ISLANDS.md), a nonempty cyclic tail supplies an extra 95.99 in the lower bound on $32R$. This can pay as many as two additional deletions and leave 31.99 for other estimates. The increment is conditional on positive rank **after** the openings. If the tail is a forest one must instead use all its unspent mass or a separate argument.
