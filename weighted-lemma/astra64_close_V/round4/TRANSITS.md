# PROVED conditional on the inputs in ISLANDS and night04 — simultaneous transits

In the setting of ISLANDS use the openings of night04 DEGREE_CONTACT through 16, with the modification below. Take the same transit classes as in DEGREE_TRANSIT, detected by two-high scale-32 cycles, and open **all** their surviving transits. There must still be a scale-32 cycle which was not isolated originally.

Use the assumptions of ISLANDS plus the geometric, matching, passage and joint contraction inputs to DEGREE_EXTEND. These remain assumptions in this note. In particular the existing finite path inequalities are used as hypotheses. The extra claim here is the gain estimate at their actual charges.

## Pentagon compatibility

At a one-high pentagon $x,1,2,3,4$ keep the deletion 23 unless no cubic seven exists and both 2 and 3 are cubic eights. Indeed if a middle vertex is a port its lost mass suffices. If a cubic seven exists use its price whether or not incident with the deletion. In the exception both 1 and 4 must be port sevens, and we can open at 12 instead. The only use of deleting 23 in the contact exclusions is to forbid a transit along three consecutive ordinary vertices. These must have exits at both ends. Here both triples have a port end, so this use is preserved. The survivor calculations in DEGREE_CONTACT apply independently for each pentagon. In DEGREE_TRANSIT a representative meeting another earlier class has already been ruled out by those contact exclusions. No selected earlier class is a one-high pentagon.

## Stronger accounting

In DEGREE_EXTEND let $n_T$ be its number of transit classes and keep the notation HH, LL for its two kinds of regions. Each selected region gains **at least 17 above the previous gain**. The selection by matching therefore gives at least $17 n_T/2$ additional gain in S, besides the simultaneous isolated gains.

* For HH with at least three arms the bound $15t-13$ there, less the former at most $3t-1$, suffices. With two arms let m be the number of exits on the two short arms together, F the number of defects and b the number of eights on them. Then $2\le m\le4$, $F,b\le1$. Each long-arm position costs at worst two including its linear exit correction. A cubic has contribution minus one and correction minus one in the gain, and a port contributes at least minus two with no correction. Each short-arm cubic contributes minus one before its 17 discount. Each short-arm port contributes at least one less twice its defect indicator less its eight indicator. Therefore the new gain is at least
$$
 1+4-2m-2F-b+17m-12=15m-7-2F-b.
$$
For $m\ge3$ the old gain was at most six. For $m=2$ the old cut-pair gain is $6-2F-b$, leaving exactly 17 or more. The non-cut-pair expression is at most $1+3\cdot2/4+2/4=3$, also leaving at least 17.
* For LL the stated bound 22 suffices. Indeed the former gain is either three or the two-arm value with $F=b=1$. In the cut-pair case that is $5-m\le3$. Otherwise it is at most $1+3m/4+m/4-1/2\le4.5$. The defective and eight terminals are counted just as in DEGREE_CONTACT, including if the two features occur at one position.

At the multiplier in ISLANDS each transit class has thus earned at least
$$
 \tfrac{17}2\cdot3.9384=33.4764>32.
$$
Deleting one edge on its remaining transit hits all the indicated surviving cycles through that class, even those sharing other edges with other representatives. No use of the high incidence payments, seven terms or additional losses is needed for these deletions. If all the remaining 32-cycles were originally isolated, apply ISLANDS with the new simultaneous surplus. This proof does not cover pairs of overlapping 32-cycles avoiding earlier classes or all contacts involving many highs.

## Price correction in the inputs

The distinct-arm comparison in FREEARM at night04 uses upper end 30, from four sevens and two high units. Thus $2\cdot11-30=-8$, equal to $4-6-5-1$. No strict improvement of that comparison is used here. In particular the extra gain above uses only the published discounts in DEGREE_EXTEND.
