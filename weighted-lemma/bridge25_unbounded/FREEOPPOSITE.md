# The two-arm case in the signed bundle estimate

**Proposed extension.** Use FREEALLARM.md and allow $t=2$ in the family, still using distinct unordered pairs of high endpoints and disjoint arm interiors. This includes a two-high short singleton whose two paths each contain two ordinary vertices. Keep the terms from FREEALLARM.md for $t\ge3$. For $t=2$ with arms $x-u_i-v_i-y$, call $u_i,v_j$ opposite for $i\ne j$. Count an opposite pair when both positions have exits. Let $s$ count exit incidences with no opposite exit, and $z$ count the opposite pairs whose two exit coordinates on the original cycle space coincide. With $F$ the number of lower-three turns and $b$ the number of eights on the arms, the further term per two-arm bundle in the lower bound for $S$ is
$$
                         1+3s/4-z-F-b/2 .
$$
Terms with negative sign can be omitted by not selecting the corresponding bundles. This bound can vanish when opposite exits form two-edge cuts.

## Opposite exits

Keep the two-colouring, reductions and virtual edge weights of FREEALLARM.md. At a $t=2$ bundle let $w_i$ denote the weak charge at an exit, meaning the B column of FREEALLARM.md applied to the row and arm turn there. This bounds its direct turn score. At an exit without an opposite exit use the previous rule, namely $w_i-5$ on the A side and $w_i$ on the B side. For an opposite pair with exit coordinates $e,f$ on the A and B sides respectively, give the two exits corrections
$$
                 w_e-2,\qquad w_f+2,
$$
and give $-2$ to the binary functional $e+f$ (XOR). Omit this last coefficient in the total if the functional vanishes. Every original even set projects to an even set on $J$, with these exit edge coordinates unchanged, so there are at most $z$ omissions.

On a simple cycle the combined correction is $w_e+w_f$ when both exits are used. If just the B exit is used, it is $w_f$. If just the A exit is used, it is $w_e-4$. Call an A exit active unless its opposite exit is also used. At $t\ge3$ all A exits are active as before.

## Adjusted costs

Only active A exits are attached or pending for the purposes of FREEARM.md. Keep the additional bonus of five per attached active exit. Induct lexicographically on **the total number of exit incidences on the cycle, then the number of pending exits**. Neither cut adds any exit. If a child has as many exits as its parent, no opposite pair has been separated there, and a triggering pending exit is attached instead. Thus the induction descends even if some other opposite pairs would activate after a separation.

The adjusted costs satisfy the same comparisons for the cuts. In fact the edge corrections add and the negative XOR term can only decrease their sum on the children. An attached active exit stays active and attached, because the cuts split only pending A ends and at most one B end. The triggering exits now gain the attachment bonuses. This proves the inductive step as before.

At the final lifts an inactive A exit and its opposite B exit can both take the direct weak charge if their virtual edge is unused. They have no conflicting pending request from this bundle, since that would request an already visited high. If the virtual edge is used with these opposite exits the third arm needed in FREEALLARM.md is unavailable. Instead take the path $u_i-x-u_j-v_j$, omitting $y$. Its score is at most $w_e+w_f+2$ from the high and one middle turn besides the two exits. The adjusted allowance includes $w_e+w_f+4$ since no attachment bonus is charged here. No alternate route is needed. All other lifts are unchanged. Active A charges are never smaller than in the previous calculation. The shorter route just specified is simple and the use of exterior widths at other passages is valid since any lift through this bundle is not a triangle.

As in FREETRI.md negative XOR coefficients allow the cycle result to be applied to arbitrary even sets, so the signed rank argument goes through.

## Contributions

Suppose first that all the arm turns are at exceptional sevens. Write $p$ for the number of opposite pairs and $m=2p+s$ for the exit count. The old ordinary contribution was $4-2m$. The correction sum for the selected bundle is at most
$$
                 2-m-5s_A-2(p-z),
$$
where $s_A$ counts the singles at the A end. Hence the gain, conditional on selection and averaged over the two orientations, is at least $2+3s/2-2z$. A defect or an eight lowers this by at most two or one respectively, including a loss for both when an eight has lower end three. The bundle is selected with probability one half, giving the stated term.
