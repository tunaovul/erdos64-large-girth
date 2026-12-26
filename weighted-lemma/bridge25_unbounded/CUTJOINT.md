# Combined pruning of all balanced bundles

**Proposed proof for review.** Use CUTPRUNE.md and CUTUNCUT.md, with their stated inputs. The eligible families consist of internally disjoint two-ordinary arms between high pairs as in FREEARM.md. Assume each high pair occurs in just one bundle. Let $S$ be the surplus from the corrected signed rank lemma. For each bundle define $g$ by

| case | $g$ |
|---|---:|
| $t=2$ with an opposite exit pair forming a two-edge cut | $8-m-2F-b$ |
| $t=2$ without such a pair | $1+3s/4-\mathbf1_{F=b=1}/2$ |
| $t\ge3$ | $t-1+3m/4$ |

Here $t$ is the number of arms, $m$ the number of ordinary exits, $s$ the number of those without an opposite exit in the two-arm case, $F$ the number of lower-three turns on the arms, and $b$ the number of eights. In all cases $F,b\le1$. Then
$$
                         S\ge4+\sum g.                         \tag{1}
$$
In particular **all** terms are positive. Weight-eight ports and their actual turns are included in these counts.

## Graphs and functionals

Apply the CUTUNCUT two-colouring to the last two rows only. Include every first-row bundle, regardless of colouring, choosing one cut pair per bundle. Form $J_0$ with all included virtual edges and delete all the first-row virtual edges to obtain $J$. Use CUTPRUNE charges at the first-row bundles and CUTUNCUT charges at the other included bundles.

The replacement paths of CUTPRUNE §2 remain valid. Each additional included bundle is connected and does not use either cut edge of any first-row bundle, so is entirely on one side. Thus collapsing it preserves the two routes as walks that can be trimmed, and its virtual edge is available on those routes. In the induction on edge-set sizes replace only first-row virtual edges. Every other original nonbridge remains a nonbridge through all deletions.

Every nonzero exit XOR of CUTUNCUT survives. It is nonzero on $J_0$ by projection. To check it at the removal of a first-row edge $e$, close $e$ separately by the two paths in $A_e,B_e$ avoiding all first-row virtual edges. The XOR cannot meet both closing paths. Its own virtual edge has endpoints on the same side of the pocket cut, and its exit incidences belong to that side. More precisely, an edge on the cut can be one of the two exits in this XOR only from the pocket side. Its other incidence belongs to the first-row bundle already. Thus at least one of the two cycles using $e$ has XOR zero. If a nonzero functional vanished on deleting $e$ it would have been the edge coordinate of $e$ itself, contrary to that cycle. This proves the claim at each deletion.

## Cycles

Perform the induction of CUTUNCUT on the last two rows. First-row charges on $J$ are linear edge terms. Neither kind of cut introduces an edge at such a bundle, so the adjusted-cost comparisons still hold.

For a terminal cycle of that induction, first use the direct lifts of CUTPRUNE at all its first-row incidences. The route choices for the last two rows can be performed in the same way as before. A high used by a direct first-row contact is never omitted by these choices, since an omitted high needs both of its cycle incidences for its own bundle. It also cannot be visited as a pending request, which would require it absent from the original quotient cycle. Next allow all the first-row switches. Each one still exchanges the connections at a two-edge cut in the original graph, and every other bundle used in any lift stays on one side of that cut. No switch therefore interferes with any other choice.

For the combined score argument, the ordinary vertices used for different comparisons are disjoint. A high present in two portions is retained by both. Count it only once, equivalently removing its fixed unit from the interval and charge comparison of one portion. All reverse and forward interval overlaps proved individually remain applicable. At any choice requiring exterior width, the lift contains an ordinary contact on a two-high six-cycle and therefore cannot be a triangle. Thus the overall set of choices still gives a covered interval by changing one portion at a time. This proves signed cost at least three on each simple cycle.

If $T$ counts the arms of all included bundles and $B$ the number of included bundles of the last two rows, then the remaining rank is $q-T+B\ge1+B$ by the degree count of FREEARM. If $B=0$ use the rank argument of CUTPRUNE. Any bridge still present is a last-two-row virtual edge, of nonnegative weight. The rank lemma applies, and the gains now add before averaging since the terminal sets of ordinary vertices are disjoint. This proves (1).

## Cost of the first two windows

In the setting of FREEEARLY.md this improves its deletion bound to
$$
                   \frac{3K}{13}+\frac{27}{65}(S-4),               \tag{2}
$$
where $K$ denotes total high degree. In the first contraction of FREEEARLY use
$$
 r+p+u+2N\le\frac3{13}K_0+\frac7{65}(S-4)
$$
by FREESHORT. For each remaining class, retain the notation $t,\epsilon$ of FREEEARLY. Give it $I=2t+4\epsilon$ high incidences, subtracting one half if it shares a high incidence with another class. Then $\sum I\le K-K_0$. If $t\ge2$ use its first $t$ arms in (1). They have mutually disjoint interiors by the two-high meeting restriction, and distinct classes using those arms have distinct high endpoint pairs. Set $g=0$ when $t=1$.

We have
$$
                        13(t-1+\epsilon)\le3I+4g.
$$
For $t=1$ one has $\epsilon=1$ and $I\ge11/2$. For $t=2$ the gain is at least $1/2$, sufficient when no high incidence is shared. If shared, then $\epsilon=1$ and every three-high cycle using that shared edge has a unique defect there. The other ordinary vertices are all sevens on exceptional turns by the symmetric difference of mass 33. The first two arms therefore have $F=b=0$, and $g\ge1$ suffices since $I=15/2$. For $t\ge3$, $4g\ge7t-4$ and $I\ge2t+7\epsilon/2$. This proves the inequality. Summation gives (2).

This still uses the contraction estimate of FREESHORT separately. The two bounds on $S-4$ from FREESHORT and (1) are used with different multipliers. The rank of the graph remaining after the first two windows is not bounded by this argument.
