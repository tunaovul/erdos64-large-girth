# Paying for a pentagon with one three, 25 December 2026

Proposed input to the one-three case of [HEAVYCIRCLES](../../bridge25_factor/HEAVYCIRCLES.md). Use [DENSITY](DENSITY.md) and assume there are no units or highs. Suppose every cycle with b<64 has at most one three. The following estimate is for pentagons, leaving the other circles to their own calculations.

## Which cycles can meet

Every cycle with b<64 is a pentagon or a nine-cycle. With no three it is an all-seven nine-cycle by HEAVYCIRCLES. With one three and m heavy rows, of which x are fifteens, use b≥3+7m+8x and a≤2+4m+2x. For b≤31 the only possibility is m=4 and x=0 since m≥2 gives b≥17. For 32<b≤63 the requirement a≥33 gives m=8 and x=0. A pentagon must have all four heavy rows seven since b≤31. In it at most one seven uses lower end three, by a≥17.

Two distinct such early cycles cannot meet. They would share an edge by subcubicity, so one supplies an ear of at most eight edges off the other. Its two closures have at most 16 vertices and no fifteens, hence a≤64. They must both have b<64 by H1. One has even order, impossible. A chord of any such circle is ruled out in the same way.

## Signed contraction

Let the three be at position 0 and label the four sevens 1 to 4 in cyclic order. Write f≤1 for the number of sevens taking lower end three on the pentagon. Call such a turn soft and the others hard. Let g be the number of exits, thus 2≤g≤5 by bridgelessness and the order bound.

At an exit i let x_i be the original exterior signed incidence, using the half-odd-integer assignment of DENSITY. After contracting use incidence x_i+y_i for an integer adjustment y_i. Write A,B for the lengths of the shorter arc in edge count using the lower and upper metrics respectively. For each lower edge length sum its two incidence lengths, taking 1 at either incidence of a three and 1,2,2 at a seven with 1 opposite the exceptional pair. For the upper metric split each weight in half. By adding the exterior incidences, the required signed value of a contracted turn minus x_i+x_j is at most

    2A + B − 31.

Indeed use the shorter arc to upper bound the minimum lower cost and the other arc to lower bound the maximum upper cost. As in HEAVYCIRCLES, changing the passage on a contracted circle cannot change the dyadic gap of an exterior cycle. Its lifts are never early by disjointness, and the change in upper cost on a pentagon is below 49.

At adjacent positions the bound is at most −16. At (1,3) and (2,4) it is at most −1, from 2A≤16 and B=14. The incidence of a soft endpoint of such a pair can face either arc, so no improvement is assumed. At (0,2),(0,3) it is at most −5, and at (1,4) it is at most −9.

The signed saving is

    Δ=4−2f−Σ y_i,

using only the available exits in the sum, as follows from subtracting the half degree excess before and after contraction. We must find y_i with their pair sums at least the required upper estimates. Also let L be the mass no longer available after the initial deletion, counted separately on this pentagon. In the presence of ports, a full consecutive run of ports is absent from all cycles after deleting an edge at a port of that run. Count ports of weight three at mass one and ports of weight seven at mass at least 3/2. The local goal is

    162Δ + 184 L + Σ_{pentagon} d(v) ≥ 1472.

On the left we may also use 24 times the saving in the second signed assignment and the 46-unit improvement for a lost exceptional turn, as justified below. The possible global rank-one loss of 162 in the first quotient can be paid once from 116+70E. The second quotient, if used, has a vertex of degree four and hence rank at least two.

## Payments

A default choice is y=(−5,−1,0,0,−1). The only tight pair comparisons are the two matched pairs (1,3) and (2,4) and the pairs (0,2) and (0,3).

* When 0 is an exit, start with the default choice on the available exits. With five exits Δ≥9 and 162·9+30>1472. With fewer, a seven port pays at least 276. Whenever 1 or 4 is present, Δ≥8, so this suffices. Otherwise 0 has one or both of 2 and 3 as fellow exits. With both present use y_0=−4 and y_2=y_3=−1, giving Δ≥8. With just one present there is a run of at least two seven ports, enough even with the default Δ≥7.
* Suppose 0 is a port and g=4. Give the four exits the default adjustments, obtaining Δ≥4. Contract just these g=4, port-0 pentagons also in the integer assignment, where the original local contribution is 1−4/2=−1. Use x_i+y_i from the first assignment, rounding one up and one down by half in each matched pair. The pair sums are unchanged there. Every other pair has at least one unit of slack. The new total incidence sum is −8+2f and the score after subtracting half the degree excess is −9+2f. This gives a saving of at least six in the second assignment. The contractions in the two assignments are independent. At least one of 1,4 is a hard cubic seven. After the opening at 0 its only possible remaining turn has lower end three. Thus L≥1+1/2, counting the half unit lost at that seven. The total is at least 162·4+24·6+184·(3/2)+401+24=1493.
* Suppose 0 is a port and 2≤g≤3. If a surviving seven has no surviving matched partner, give that seven −7 and use the default values for the others. Its other comparisons have bound at most −9, so all are valid and Δ≥9. The mass of 0 alone is enough.
* Otherwise precisely one matched pair survives. The run containing 0 contains one other port, hence L≥5/2. Also Δ≥3 by the default choice. This gives 162·3+184·(5/2)+401+24=1371. If f=0 then Δ≥5 suffices. A soft port adds 464 in the d table and also suffices. With a soft exit the other exit is a hard seven. Both exits lie at ends of that run and the hard one loses at least 1/2 in future mass. One can also omit it from the C_7 term in the final priority comparison when its only possible turn is soft, as explained below.

After the deletion of a port run, all edges into the run can be discarded since no cycle uses them. This preserves rank. A hard cubic seven adjacent to it then has only a possible turn of lower end three. A half-unit reduction of the allowance is valid through all future bands. If it is charged by a later second-priority deletion there is still another half to remove, since it then leaves all cycles. In the estimate for the rank of the second and third deletion classes together it contributes at most zero to the upper bound after adding one per trivalent vertex, since its only possible turn has signed value −1 and it cannot be trivalent. Thus it is omitted from the C_7 term there. This saves 46 in (3) of DENSITY in addition to 92 from the mass. In the last case 1371+92+46=1509 suffices.

All losses are local to the pentagons and can be used simultaneously. In particular they are independent of any savings on disjoint nine-cycles.
