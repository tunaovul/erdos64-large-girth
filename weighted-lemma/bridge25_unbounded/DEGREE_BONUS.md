# A smaller attachment bonus

**Proposed refinement for review.** Take the hypotheses and notation of CUTJOINT. Replace its last two rows by
$$
\begin{array}{c|c}
 t=2,\ \hbox{no opposite cut pair}
    &1+3s/4+m/4-\tfrac12 {\bf1}_{F=b=1}\\
 t\ge3 & t-1+m .
\end{array}
$$
The cut-pair row remains $8-m-2F-b$. In the two-arm row here $m$ counts all exits and $s$ counts the exits without an opposite. In particular this row gives at least one since $m\ge2$. With all four exits it gives at least $3/2$.

## Charges

Use the colourings, virtual edges, opposite pairs and active exits of FREEOPPOSITE and CUTUNCUT. Every active A exit now receives a discount of six against its weak cost $w$. For a single give this directly. For a pair with coordinates $e,f$ on the A and B sides respectively, give the two corrections $w_e-3,w_f+3$ and the XOR term $-3$ on $e+f$. Both exits present means no discount. The argument of CUTJOINT proving that this XOR is nonzero is unchanged. The virtual edge has cost $3-\delta$ as in CUTUNCUT. In the adjusted cycle cost subtract an additional $4-\delta$ for each attached active A exit.

We claim the adjusted cost of a simple cycle in the reduced graph is at least three. The two cutting operations, the descent order and preservation of attached bonuses are as in FREEOPPOSITE. In particular any newly separated pair can only reduce the sum of the two adjusted costs, aside from virtual edges just inserted.

## Induction

A pending active A exit at $x$ requesting $y$ already on the cycle can be split off by inserting the unused virtual edge twice. Each child costs at least three inductively, and the increase in the sum is at most
$$
                 2(3-\delta)-(4-\delta)=2-\delta.
$$
Thus the parent in this case has cost at least **four**. The stronger bound applies at any stage where such a request is present. One may prove it simultaneously at each induction step.

We may now assume every requested $y$ absent. If two different vertices $x,z$ request it, the usual cut through $y$ gives two children. The increase in the sum is at most four, by the same calculation once per inserted edge type. If either $x$ or $z$ has two exits requesting $y$, both such exits become attached across the two pieces, since there is just one bundle on each pair of highs. The additional bonus is at least one, as $\delta\le3$. This suffices. If a third vertex requests $y$, its pending exit survives on its piece and now sees $y$ on that cycle. It could not have an opposite exit on the original cycle since $y$ was absent. So one child costs at least four, again sufficient.

The only multiple request left to consider for one absent $y$ is from exactly two vertices, with just one request each. Keep these configurations for direct lifting. Distinct requested vertices are still absent, and an A vertex may also make a request to a different absent vertex.

## Lifts

Use CUTJOINT's lifts. The total of discount and bonus at an attached active exit is $10-\delta$ as before, so every comparison on a used virtual edge is unchanged. The inactive cases are unchanged too. For a pending active exit with row weight $r$ and weak cost $w$, the direct turn has lower end at most $(r+w)/2$. A solo detour around a second arm gives upper end at least $r+22$, excluding the A high. Thus the covered score is at most $w-22$. In the remaining two-vertex configuration take the detour option at just one vertex and always go directly at the other vertex. One saving of 22 covers both discounts of six. Each absent high is used by at most one detour.

For two pending exits at the same A vertex requesting the same absent B vertex, use either the direct path through A or the route through B and the two other ordinary vertices of those arms. The former has twice its lower end at most $r_1+r_2+w_1+w_2+2$. The latter has upper end at least $r_1+r_2+15$. Thus the score at most $w_1+w_2-13$ is sufficient for the allowance $1+w_1+w_2-12$. The interval overlaps are those of FREEALLARM. Where a solo detour needs exterior width, the short lift cannot be a triangle and has at least three other ordinary vertices. The switches at cut pairs remain independent by CUTJOINT.

## Accounting

A selected unpaired A exit has gained one relative to CUTUNCUT. A paired A exit has also gained one in the coefficient sum since the new XOR has one additional unit of discount. Averaging over the colours, each exit is selected and on the A side with probability one quarter. This gives $m/4$ in both rows. No new assumption on port positions is used.
