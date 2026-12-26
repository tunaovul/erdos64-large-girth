# Removing all scale-32 contacts with the 16-classes

**Proposed joint statement for review.** Under the assumptions of DEGREE_PRICE and the tail prices of ISLANDS, suppose there are at least two highs and all ordinary rows are heavy. Pay for the usual triangle openings. One can also open the 16-classes and pay enough further openings to hit **every surviving 32-cycle sharing an edge with an original 16-class**, without any restriction on the number of highs or on the interactions of the returns.

This supersedes the low-count transit arguments for these contacts. No part of this proof needs their computations, colouring, or classification of intersections among the 32-cycles. The remaining 32-cycles can still use triangle edges. They avoid every ordinary vertex in a 16-class, since meeting one would require a shared edge.

## Selection

Use the star rule of DEGREE_STAR and the signed gains there. Apply the following list in order, with no duplicate payment.

1. Keep the triangle charges of FREETRI and their ordinary-edge openings. Keep the ordinary-ended theta operation of FREETHETA in the star interpretation of DEGREE_STAR16. Open two arms there, as paid by ISLANDS. No 32-contact remains there by DEGREE_ONEHIT.
2. Take all paired earlier classes of FREEEARLY as unions in DEGREE_DUET, *including* paired singletons. Its proof covers all the initial openings and a second opening on each side.
3. For unshared classes with $\epsilon=1,k\ge2$, use the full operation below. These have the two high poles and an extra arm with an internal high.
4. With $\epsilon=0,k\ge2$, use DEGREE_UNCUT including DEGREE_STAR16, or DEGREE_CUTSTAR when $k=2$ has an opposite cut pair. These proofs pay to open every two-ordinary arm at its middle.
5. Use DEGREE_SINGLETON on the remaining unshared singletons. It pays for the first opening and, when needed, a second one. At one-exit pentagons use $x1,34$ for exit 2 and $12,4x$ for exit 3. For exit 1 or 4 retain the default $23$. The terminal separation in the latter cases is only $1/2$, excluding a surviving contact by DEGREE_ONEHIT.

Perform the original openings first, taking $23$ at pentagons except for the cases with just exit 2 or just exit 3. In those cases take the first indicated opening, then the other. For classes that have been allocated one further arbitrary opening use DEGREE_ONEHIT on that original opened graph. The arbitrary additional openings of different classes may be chosen independently. All subsequent deletions only decrease the remaining cycles. For the all-arm purchases use the contact conclusion of DEGREE_UNCUT after all their openings. Its argument for at least three arms applies to the full extra-arm operation below even if only two of its arms are ordinary.

## A full unshared extra-arm bundle

Write the arms as
$$
             x-a-z-b-y,\qquad x-c_i-d_i-y\quad(1\le i\le k),\quad k\ge2.
$$
Both $a,b$ are cubic. There is at least one cubic vertex per ordinary arm. All positions are sevens and at most one turn on the ordinary arms has lower end three. Give the larger of $x,y$ spoke cost two with partner the smaller, whose spoke cost is zero. Give $z$ spoke cost $-10$. This high has only two incidences inside, so the negative spoke is nonzero. Give $a,b$ linear discounts three and every exit on an ordinary arm discount six.

For a clean local check use four and seven as surrogate endpoints at every ordinary turn. All choices for passages using the exterior can be compared. Indeed the full class is unshared, with no triangle at any ordinary position. A simple cycle using an interior and exterior edge is therefore of scale at least 32. A path uses at most three arms, at most six ordinary vertices and three highs. Its upper sum ranges between eight and 45, enough for one gap. Here are bounds for the minimum lower and maximum upper sums, taking $c,d$ on one arm and $e,f$ on another in $x$ to $y$ order. Reflections suffice for all other cases.

| terminals | lower at most | upper at least |
|---|---:|---:|
| $x,y$ | 10 | 17 |
| $x,z$ | 6 | 24 |
| $x,a$ | 5 | 31 |
| $y,a$ | 10 | 23 |
| $x,c$ | 5 | 31 |
| $y,c$ | 9 | 24 |
| $z,a$ | 5 | 31 |
| $z,c$ | 10 | 38 |
| $a,b$ | 9 | 30 |
| $a,c$ | 9 | 38 |
| $a,d$ | 14 | 45 |
| $c,d$ | 8 | 31 |
| $c,e$ | 9 | 38 |
| $c,f$ | 13 | 45 |

For the last four longer paths take $a,z,b,y,f,e,x,c,d$, $c,x,a,z,b,y,d$, $c,d,y,b,z,a,x,e$ and $c,d,y,b,z,a,x,e,f$ respectively. For $z,c$ take $z,a,x,e,f,y,d,c$ and for $a,c$ take $a,z,b,y,f,e,x,c$. These bounds give the local tests of DEGREE_STAR, including the effective discount of one at the larger high in any passage other than $x,y$.

With $m\ge k$ ordinary-arm exits the old ordinary sum is at least $2k-2m-2-2$. Thus the gain is at least
$$
     2+(2k-2m-4)+6m+6+10-2
           =2k+4m+12 .
$$
Already $3.9384(6k+12)+5.642325(2k+4)>32(k+1)$, enough for all middle edges and one deletion at $z$. The rank lost is $k$, paid by at least $k+2$ cubic vertices and $2k+4$ high incidences.

## Combining the estimates

All the permanent regions are disjoint at ordinary vertices and use distinct high incidences. Any two have at most one high in common, by the early meeting results and the proof in DEGREE_DUET. Each permanent region and temporary centre avoids the ordinary positions of every other pruned cut pair. Apply DEGREE_STAR, the proof on tested cycles in DEGREE_CUTSTAR, and the independent upper insertions at the end of DEGREE_SINGLETON. In that last proof the ordinary lifts and switches are chosen first. The inserted paths need no corresponding charge on the other side of the separating star. The nonzero XOR and nonbridge tests in these proofs are simultaneous, including the zero-pair block repayment in DEGREE_SINGLETON. The degree bound $q\ge1+\#\{\text{ordinary cubic}\}/2+K/4$ pays all rank costs as in DEGREE_JOINT. Thus $S$ is at least three plus all the stated gains.

The only incidence, cubic and mass-loss payments used at 16 are those belonging to the stated regions. They do not use any external payment from a 32-cycle. The one use of an exterior path for an improved signed comparison in DEGREE_SINGLETON spends no weight or incidence price there. This proves the joint statement.

### Inputs for verification

The new inputs beyond DEGREE_PRICE, ISLANDS and their earlier local lemmas are DEGREE_STAR, DEGREE_STAR16, DEGREE_UNCUT and DEGREE_CUTSTAR, followed by DEGREE_ONEHIT, DEGREE_DUET and DEGREE_SINGLETON. The last two have local verifiers degree_duet_check.py and degree_singleton_check.py with forward and reverse logs. The full extra-arm table above requires no search. It is unnecessary to use any other payment on a region already priced by one of these rules.
