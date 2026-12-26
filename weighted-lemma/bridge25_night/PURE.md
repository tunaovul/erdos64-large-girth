# Pure parallel arms with arbitrary earlier contacts outside the group

Proposed, 26 December 2026. Use [SINGLE](SINGLE.md) and [DOUBLE](DOUBLE.md), including the ordered-star assumptions on simultaneous use. A group of $a\ge3$ pure arms has high poles and four ordinary sevens or eights on each arm. It is chosen in the surviving graph. A pure pair cycle contains two highs and does not use any early edge by the removals in [DEGREE_ALL16](../bridge25_unbounded/DEGREE_ALL16.md) and the triangle alternatives in [DEGREE_TRI32](../bridge25_unbounded/DEGREE_TRI32.md). We permit original 32-cycles on its edges even if they disappeared in the openings.

## One exceptional edge

The pair cycles are in one class in the graph J of [PROJECT](PROJECT.md). Every pair cycle of that class visiting an arm edge contains the whole arm. Indeed any three pure arms specify three labels, as their cycles are pairwise adjacent and sum to zero. Restrict to those labels and any further label, keeping the spanned trees. The old two high poles remain branch vertices, so these are the two centres of [CENTRES](CENTRES.md). On restriction to the three labels the branch points are the old poles. Thus no two of the original three labels are paired on one side, as then the branch point would have been ordinary. The three full paths between the high centres have length four and no internal highs. An additional label sharing part of such a path would have to be paired with that label at one end. Its length cannot be five since 5,4,4,3 is impossible here. Then the pair has length at most seven, but only one centre and at most three internal highs, impossible. Consequently there are no branches on the pure arms even with all labels present.

The intersections with all other classes of J use at most **one edge in the whole group**. For any two candidate edges choose a pair cycle through both and apply the final paragraph of PROJECT, using [COMMON](COMMON.md) on that balanced two-high pair. The last paragraph concerns contacts between different classes and does not require the unbalanced hypothesis. The edge, if present, is high-ordinary.

## Passage test

Consider a simple exterior lift with a passage in the pure group between terminals that include an ordinary exit. Keep the exterior fixed, meeting the group only at the terminals, as in DEGREE_STAR. The exterior incidence at this exit belongs to no early class. Indeed the two arm edges and the third incidence exhaust its three edges. An early cycle there would also use an arm edge. If any lift has scale 32, PROJECT preserves its group edges **and** that exterior incidence. The projected cycle cannot use the entire arm through this exit, so belongs to a different class. Thus the passage is precisely the exceptional edge. All other lift choices have scale at least 64. Between two terminals other than this exceptional pair, the ordinary path switches in THETA §1 therefore remain in one gap. A pole-pole traversal uses one fixed arm and requires no switch.

At the exceptional pair use just its edge. The high costs one. The ordinary part depends on the turn, since the ordinary part costs at most zero for an eight, and at a seven at most one. At a seven with a hard arm turn the exit gives score minus one. If the active arm turn is soft, its exit turn can cost one. To cover this possibility let $\epsilon$ be one at a soft seven here and zero otherwise. The direct bound is $1+\epsilon$.

Use the discounts of SINGLE except at the exceptional exit. If the adjacent pole has spoke cost zero replace the old discount zero by $-\epsilon$. If it has spoke cost five replace the old discount four by $-4-\epsilon$. Its effective cost at this exit is minus four, by DEGREE_STAR. Thus the joint allowance suffices, other comparisons only improve, and averaging the global order and its reverse costs at most $(4+\epsilon)g$ against SINGLE.

## Allowances

Before paying for the exceptional exit, improve the base 2.44 per ordinary position of SINGLE (1) by 1.40 per cubic position and another 1.40 per seven, keeping the full extra 15.68 on each opened arm. At cubic ends the averaged contribution is at least $g$ plus 1.70 for a seven. Cubic middle positions have $11g$ before the seven price and can also pay the extra by themselves. A hard seven port has g, a hard eight port at least 2.44. After allowing 1.96 to make up for a potential mass loss shortfall, a soft seven port has at least
$$
         2+16\beta-8\lambda-g-1.96>3.84 .
$$
For a soft eight use the estimate of SINGLE. Each arm has at least one cubic vertex, and there are at least $2a-1$ sevens by the pair upper bound of five eights on every pair. Thus after the $a-1$ openings and before pole excesses there remains at least
$$
       M(a)=4.72(a-1)+5.28+1.40(3a-1)-5g.
$$
This is at least 6.22 for three arms and increases by 8.92 per further arm.

Here are the interfaces replacing the use of SINGLE (1).

* For a pure theta use $M(3)>0$. In the case of one matching edge in CENTRES the other two labels give 62.04 as in SINGLE, so $M(3)$ suffices.
* In DOUBLE the marked arm pays $11.28(1+r)$, and besides it one has $M(a)-9.44l+18.7(k-4)$ with $k=a+l+1$. This exceeds six and proves DOUBLE (3) as before.
* In the parallel bundle with $l\ge1$ additional arms, the margin above all payments is at least $M(a)-9.44l+18.7(a+l-4)$. Only $a=3,l=1$ needs a further amount, at most 3.22. The remaining arm has an internal high. Two or more pay enough directly. With one such high, if any pure arm has at least two eights then the remaining arm has $j_i\le2$ by the pair upper bound. Its own opening thus gives at least 3.40 in SINGLE (2), also with triangle positions by DEGREE_TRI32. Otherwise the pure arms have at least nine sevens, four more than counted, again sufficient. If all arms are pure use the positive margin alone.

No power-avoidance comparison has been required across a change of gap. This proves all uses of pure groups conditional on the simultaneous star and earlier opening inputs.
