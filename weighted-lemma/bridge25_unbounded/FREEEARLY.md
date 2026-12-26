# A bound on the cost of opening the first two windows

**Proposed summary, for review.** Let $h\ge2$ count the highs, $K$ their total degree, and suppose all other rows are heavy. Use the corrected surplus $S$ of bridge25_reviews/SIGNED_2026-12-25.md. With masses $1,4,4,6$ respectively on highs, sevens, eights and fifteens, one can delete edges to leave only cycles in the mass windows
$$
        (P,5P/4),\qquad P=32,64,128,\ldots
$$
at a rank cost at most
$$
                       \frac4{15}K+\frac9{25}(S-4).
$$
This is an early-scale estimate only. It does not give the unrestricted exclusion.

## Inputs

Use FREETRI.md, FREEBUNDLE.md, FREEFIVE.md, FREETHETA.md and FREESHORT.md in that order. Separately use FREEARM.md and FREEALLARM.md. Neither FREEOPPOSITE.md nor FREEZERO.md is needed. In particular no port-position enumeration enters this proof.

## Classes fully charged by the first contraction

Opening the triangles costs $r$ rank. In the resulting graph open the $p$ pentagons with one high, the $u$ unbalanced singletons and the $N$ ordinary-ended thetas, costing at most $p+u+2N$. Write $K_0$ for the high incidences in all these classes and triangles. They are disjoint as incidences by FREESHORT.md. Thus
$$
               K_0=2r+2p+4u+2\sum_\theta d.
$$
The following is immediate from FREESHORT.md, using $d\ge3$:
$$
 r+p+u+2N\le \frac4{15}K_0+\frac7{75}(S-4).
$$

## Remaining classes

Each remaining class consists of $t\ge1$ arms with two ordinary internal vertices and no internal high, between a pair of highs, and possibly one more arm containing an internal high. Write $\epsilon=1$ if this last arm is present, zero otherwise. This includes the singletons. Indeed a two-high singleton not yet counted has two paths with two ordinary vertices each. A three-high singleton has one intervening path with two ordinary vertices and the other two paths with one apiece, so take the endpoints of the first path. With $\epsilon=0$ necessarily $t\ge2$.

In isolation such a class uses $2t+4\epsilon$ high incidences and costs $t-1+\epsilon$ rank. A shared high incidence between distinct classes is possible only on two three-high cycles meeting in a high-seven edge. At that shared seven the turn of their symmetric difference must be exceptional. Indeed this difference has mass 33 and avoids 32. Every other ordinary vertex of either cycle also has to use its exceptional turn. Thus on each of these three-high cycles the unique defect is at the shared seven. There cannot be a third class sharing that incidence, since the two nonexceptional turns there have already been used. Nor can either of the two cycles share another high incidence with a third class. Its only possible point would be at the same defect, requiring a third nonexceptional turn or repetition of one of the first two turns. Repetition of a turn would share two edges, impossible between classes.

When $t\ge2$, every edge on the first $t$ arms belongs to a two-high cycle, so only the extra arm can share an incidence. Every three-high cycle of this class uses that arm, hence there is still at most one shared incidence for the whole class. All the first $t$ arms of classes with $t\ge3$ are internally disjoint across classes. The pairs of high ends of these bundles are distinct since two classes containing the same two highs on their short cycles would violate the meeting bound.

Consequently the sum over these classes of $2t+7\epsilon/2$ is at most $K-K_0$. The cost is bounded termwise by
$$
 t-1+\epsilon
 \ \le\ \frac4{15}(2t+7\epsilon/2)
      +\frac4{15}\mathbf1_{t\ge3}(7t/4-5/2).
$$
For $t=1,2$ the check is direct. For $t\ge3$ the right side is $t-2/3+14\epsilon/15$. The extra terms sum to at most $4(S-4)/15$ by FREEALLARM.md. Adding the two estimates proves the claim.
