# Deleting the only ordinary light vertex

Proof candidate, 26 December 2026. Use [THREES_MARKED](../bridge25_unbounded/THREES_MARKED.md), including its deficit, tail and earlier heavy inputs. Work under H1–H5 for arbitrary D, and allow an arbitrary number and arbitrary allowed degrees of highs.

**Claim.** If there is exactly one ordinary vertex v with weight 1 or 3, then $H-v$ has a cut vertex.

Suppose instead that $B=H-v$ has no cut vertex. It is connected by 2-connectivity of H, and has at least three vertices, so it is 2-connected. All remaining ordinary rows are heavy. Denote by p the indicator of v being a port, and by j the number of its neighbours which are highs. No ordinary port can be a neighbour, since then B would have degree one there. The high vertices have remaining degree at least three. The number l now having degree three is at most j.

Mark those l highs and all $3-p-j$ newly created ordinary ports. The total is at most three. A path in B between distinct highs with only ordinary ports internally must use a marked port. Otherwise its internal set consists of original ports. It is nonempty by high independence. Removing these t internal vertices from H reduces the deficit D by t since the two distinct high endpoints each absorb one loss. Weight decreases by at most $15t$. H3 gives a contradiction with $b=15(D-2)+E$, $E\ge1$. This proves the required marking condition.

Write X for the total excess above degree three at the highs in H. Then
$$
 q(H)=1+(n-D+X)/2\ge6,\qquad q(B)=q(H)-2+p\ge4,
$$
using $n-D\ge9$ and integrality. Thus in all cases, including zero or one high, THREES_MARKED gives
$$
 48\ \le\ 15(d(B)-2)-b(B)+15l
     = 15(3-2p-j+l)+r_v-E\ \le\ 47 .
$$
This proves the claim on the stated inputs. It does not exclude articulation blocks after the deletion or two ordinary light vertices.
