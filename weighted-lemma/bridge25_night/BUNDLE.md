# All isolated parallel-arm bundles in the 32 band

Proposed extension of [THETA](THETA.md), 25 December 2026. Same assumptions and notation, including $\beta=3/4$. We remove the restriction on the number and positions of internal highs for isolated bundles. Thus **if all surviving scale-32 cycles are in isolated circles or isolated bundles of any size, the heavy-ordinary case is impossible**. Isolation is in H before the openings. A two-tree class with nontrivial branch paths need not be a bundle.

## 1. Data for four or more arms

Take $k\ge4$. The poles x and y are highs by degree. Every arm has an internal vertex and starts and ends at an ordinary vertex. The sum of the internal $U$ lengths of any two arms is 7 or 8, since a cycle of length 9 in this metric has no high. Consequently either all arms have internal length four or exactly one has length three and the others four. Indeed the minimum and maximum differ by at most one by comparison against a third arm, and two lengths three or any length above four are impossible.

Let $r_i$ count internal highs of arm $i$, $f_i$ its fifteens and $j_i$ its eights and fifteens combined. Put $s=\sum r_i$. Each arm has at least $1+r_i$ ordinary vertices. Between consecutive highs on an arm there must be at least one cubic vertex since a whole chain of ports could be removed, saving one deficiency per port and losing at most 15 per port in H3. These tests include the poles as endpoints. Take one deletion on each of $k-1$ arms.

In (3) of [DEGREE_PRICE](../bridge25_unbounded/DEGREE_PRICE.md) assign
$$
             10.125(k+s)+19.875(k-4)                                      \tag{1}
$$
from $2(k+s)$ high incidences and the two pole excesses. Indeed at a pole of degree $d\ge k$ the proportional share $k(d-4)/d$ is at least $k-4$. In case $k=4$ and at least one pole has degree above four we can add **15** to (1) as follows.

* At degree five we use all the excess $159/16$ and the unused fifth incidence $81/16$. This incidence lies on no small cycle by isolation.
* At degree six use all the excess $318/16$. In this case as well, the remaining incidences are too few to serve any other pole at which THETA §3 or this note uses excess. Only poles using at least three incidences draw on this term in the present joint claim.
* From degree seven use the proportional share $159\cdot4(d-4)/(16d)\ge159\cdot12/112>15$.

No degree-excess assumption is made in the earlier prices or BALANCED. These allocations therefore add without an upper bound on degree.

## 2. A lower bound per arm of length four

For direct payments leave one uniformly chosen arm unopened, opening the others at maximum ordinary loss. We only need the existence of one choice at least as good as the average. Each arm therefore gets at least $3/2$ times its largest ordinary loss in the payment, since $2(k-1)/k\ge3/2$. In addition to (1), a length-four arm contributes at least
$$
                              1.75(4-j_i).                              \tag{2}
$$
If $f_i\ge1$, the stronger bound with $1.5$ added holds. It also holds if $f_i=0$ and $r_i\le1$ and the arm has a length-four partner with no internal high.

Here are the details. A fifteen already gives at least $127/4$ if cubic, or six plus $3/2$ times a loss of six for a hard port, and even more for a soft port. Thus it covers the full strengthened bound by itself. With no fifteen the right side counts $1.75$ per seven. Pay for each cubic seven directly. A soft port covers all the remaining demands by itself. With one or two hard seven ports, the loss of four gives six, covering them and the extra $1.5$. With three seven ports the arm has no internal high by the chain test. Two ports are adjacent, so a loss of eight is available if all are hard. Four ports are impossible.

This proves (2). In the remaining case for the extra $1.5$, if there is any port, a loss of four suffices or it is soft. Otherwise we need one unit of loss. This is available at any cubic seven or a cubic eight whose arm turn has lower end four, by deleting an appropriate incident edge. Four defective eights are impossible on an arm with at most one high and a partner with none, since their pair cycle has lower sum at most $32+3-4$.

## 3. Direct comparisons

If one arm has length three with $r_0\le2$, every other arm has $r_i\ge3-r_0$ since their pair needs at least five highs. Thus $s\ge k+1$. For $k\ge5$ the quantity (1) alone exceeds $32(k-1)+3/4$, as it does for $k=4$ with $s\ge6$. At $k=4,s=5$ the short arm has two internal highs, and the remaining three have one each. On these three the upper bounds give $j_i+j_l\le3$, whence their $j_i$ sum to at most four. The resulting $8\cdot1.75$ from (2) suffices in addition to $91.125$.

Now suppose every length is four. The upper and lower sums yield for distinct arms
$$
 (r_i+j_i)+(r_l+j_l)\le5,\qquad 2(f_i+f_l)\le 1+r_i+r_l.
$$
Thus $\sum(r_i+j_i)\le 2k+1$ by integrality (a maximum above two leaves every other summand at most five minus that maximum). If two arms have no internal high, all such arms consist of four o. Call these pure arms.

Assume for now that there are at most two pure arms. Then $s\ge k-2$. Combining (1) and (2) gives
$$
       10.125(k+s)+19.875(k-4)+1.75(2k-1+s).                         \tag{3}
$$
At $s=k-2$ this is $45.375k-105$ and each additional internal high increases the bound by $11.875$.

* At $k\ge6$ this suffices, as it does at $k=5,s\ge4$ and $k=4,s\ge4$.
* At $k=5,s=3$ and $k=4,s=2$ there are exactly two pure arms and all other arms have one internal high. Thus use the extra $1.5$ on every arm in §2. For five arms we get $121.875+7.5>128.75$. For four arms, if either pole has degree above four, we get $76.5+6+15>96.75$.
* At $k=4,s=3$ with such a pole already (3) plus 15 gives $88.375+15>96.75$.

## 4. Both poles occupied

It remains in the direct analysis to treat $k=4$, both degrees four and $s=2,3$. Contract the entire bundle in the first collection of THETA §2. The poles are **not terminals** since all their incident edges belong to the bundle. Treat them as internal vertices, adding one each to the surplus gain. Use a high-side cut discount of ten for each of the $s$ internal highs, and an ordinary exit discount of three. The high-side graph only includes highs with external incidences. In particular there is no XOR for either pole.

For the separate extrema in THETA §1 the worst scores with the same conservative data are as follows. Each H terminal is an internal high. Here $f=\sum f_i$.

| s | f | four-arm words | HH | HO | OO |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 9 | −22 | −17 | −8 |
| 2 | 1 | 21 | −27 | −21 | −12 |
| 3 | 0 | 20 | −23 | −15 | −6 |
| 3 | 1 | 93 | −23 | −19 | −10 |
| 3 | 2 | 18 | −28 | −23 | −14 |

These are at most $-19,-12,-5$, respectively, as needed. [bundle.py](bundle.py) reuses the word generator, pair feasibility tests and path enumeration of [theta.py](theta.py), taking multisets of four internal words of length four. It tests all potential terminals except the poles. Run both directions with assertions. Raising both discounts by one fails one comparison in each order. See [forward](bundle.1.log) and [reverse](bundle.-1.log).

    python3 -I bundle.py 1
    python3 -I bundle.py -1

Any two vertices lie on a pair cycle. Thus the short-arc, incidence forest, survival of XORs and pair uniqueness proofs of THETA §2 apply unchanged. In particular any high where an XOR is charged has two internal incidences, so an exterior one exists and a leaf has a remaining incidence. Rank loss three is covered by at least twelve high incidences. Beyond (1), merging the highs including the two occupied poles and applying the cut discounts gives $6(s+1+10s)$. Each o contributes a nonnegative further payment including its discount as in THETA §2. A fifteen adds at least $-12$ since a cubic adds $127/4+6(3-9)$, a hard port $6-18$ and a soft port $6+28-42$. Even subtracting for two fifteens, the gain alone exceeds 97.

## 5. Three or more pure arms

Let $p\ge3$ arms be pure and $l=k-p$ others. Use the gathering in THETA §4 only on all the pure arms. Every other arm has at least one internal high by the lower bound with a pure arm. No other operation changes its ordinary interior.

The only additional point for this use of gathering is gap preservation. A lift using a pure-arm passage and an edge outside the **whole** bundle has scale at least 64. Any change of the passage again has such an edge, so THETA §1 applies. If the lift stays in the bundle, its only possible passage is between the two poles, the rest being a single additional arm. Every choice of a pure arm then stays at scale 32. In particular changes for distinct pieces still preserve the gap. The pole pair is distinct after merging and not repeated by any other selected virtual operation by THETA §2 and isolation. The unselected additional arms can stay as actual paths, including one meeting another operation at an internal high. A cycle using a genuine ordinary exit on a pure arm necessarily leaves the whole bundle. Rank, projection and nonbridge arguments use only the selected pure arms.

Open $p-1$ pure arms and all $l$ other arms. THETA §4 gives at least
$$
                38.125(p-1)+22.125-12
$$
including the pure-arm pole incidences. Each additional arm has four or more high incidences worth $20.25$ and the pole degree term still contributes $19.875(k-4)$. The payment above $32(k-1)$ is therefore at least
$$
         6.125(p-1)+10.125-11.75l+19.875(p+l-4).
$$
Even at $p=3,l=1$ this is $10.625$ and it increases in both counts. With $l=0$ use THETA directly.

This proves the extension. As before, it settles isolated bundles jointly with isolated circles. No payment for contact between different classes is included.
