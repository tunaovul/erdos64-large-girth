
## PROVED conditional on the stated inputs — Disjoint prices in H

In the all-unit case without highs the cut axiom rules out triangles and H1 rules out squares. Use **any** edge openings to hit 5–7, at rank cost a and making j original vertices unavailable to cycles (e.g. leaves). One option is to open each connected component of that support to a tree and use its full rank and marks as above. Then the remaining local failures need a hitting set of size at least
$$
 (7/15-c_8)n+E/30-a+c_8 j.
$$
One rank for an isolated 5, 6 or 7 costs a full unit here when all its vertices have exits. On the theta with paths $2,3,3$ the two ranks cost at most $2-c_8$ after marking a branch. In particular the early components cannot be treated as free at this resolution. Even a single pentagon with five exits spends one against $(7/15-c_8)5<.12$.

Alternatively select a maximal **vertex-disjoint** family of 5–7 cycles and local failing pieces as defined above in H (over all scales), and take W to be its vertex union. One may enlarge W arbitrarily. Write s for its size, p for its ports and f for the edge boundary. If the complement has l components, its rank is
$$
 q(H-W)=q(H)-s/2-(f-p)/2+l-1 .
$$
The family is hereditary in the sense needed for hitting, since every piece in the remainder with an eligible containing piece remains such a pair of subgraphs in H. Locality on the complement therefore gives
$$
 f-p+s/15\ \ge\ E/15+2(l-1)+2(7/15-c_8)(n-s). \tag{2}
$$
When $0<s<n$, H3 on the complement separately per component gives the same inequality without the last positive term. H3 on W separately gives $f+p-s/15\ge 2\kappa(H[W])$. Neither of those two H3 estimates forces f small. As a budget check, take abstract counts $n=15D-28$, $E=2$, $s=5r$, $p=0$, $f=5r$, $l=1$, $\kappa(H[W])=r$ for disjoint pentagons with all exits to the complement. At $r=\lceil n/50\rceil$ and large D all three numerical inequalities hold with room. No graph is inferred from these counts. The bound concerns the deficiency of the whole complement, not an independent additional deficit per contact.
