# At most two upper classes in a disconnected family

Proposed proof with finite checks, 25 December 2026. Keep the setting of [THIRDPRICE](THIRDPRICE.md). Put an edge between two upper classes in the same component L of F when they share an edge outside U. Suppose this neighbour graph is disconnected.

**Claim.** There are exactly two upper classes. They meet only in one common lower region R. Their terminal sets in R are disjoint. The split template of R is a circle of mass 5,9,10 or the rank-two pure region of mass 11.

Consequently, combined with THIRDPRICE and the single-class and isolated results, it suffices to treat exactly two upper classes.

## 1. A common lower region

Since L is connected there is a region R used by two classes of different neighbour components. Any such pair has disjoint terminal sets in R. Change the tree of R so their two spanned subtrees meet. Indeed choose two used terminals per class, take two disjoint paths joining the pairs crosswise by 2-connectivity, connect the paths by a shortest link and extend to a spanning tree. The two terminal paths now meet on the link. By [MASS16](../bridge25_light/MASS16.md) §1 the upper cycles on their exterior edges persist. The intersection of the two classes stays entirely inside R, since it is connected by [W16](../bridge25_light/W16.md) and there is no common exterior edge.

Every class in L uses R. Otherwise by connectedness of L a class Z avoiding R would touch a class X using R, either by a common exterior edge or by sharing some other region. Choose Y using R in a different neighbour component from X. Make X,Y meet in R as above. Independently ensure X,Z meet, by a tree choice in the other region if needed. If two classes using a region share a terminal then they already meet there. These three classes lie in a connected component of the opened upper support. Their common vertex by W16 must lie in R, impossible for Z.

Classes X,Y in different neighbour components cannot share any other region, by making them meet there simultaneously and using connectedness of their intersection. Their upper cycles are thus disjoint outside R. In fact an ordinary vertex common to two cycles gives a common edge by subcubicity. For a nonpentagonal R every two classes have disjoint terminal sets by the nonpentagonal contact exclusion of MASS16 §2. Making the two classes meet in R now shows they cannot share an exterior edge anywhere, since their common tree would have to use a shared exit from R. Thus all neighbour components are singletons in this case.

## 2. Pentagon

For a pentagonal R each neighbour component requires at least two terminals of its own. With more than two classes there would be two components on two and three terminals. Two distinct classes cannot use the same pair of terminals, since their common path would have a nonordinary interior region, excluded by MASS16 §2. Thus two classes of the three-terminal group have upper cycles using pairs (t,u) and (t,w) with u≠w.

The exterior paths from t coincide up to a branch x outside R and then are disjoint to u,w by W16, fixing one tree in R. Their combined exclusive path from u to w has internal mass at most 33. Indeed each exterior portion has internal mass from 14 to 17, by using the two alternative passages in a pentagon. At their shared branch at least one unit is counted twice. Closing the exclusive path between u,w inside R gives the binary sum of the two upper cycles for a fixed tree. It cannot be short by distinctness of the classes. Taking a tree giving a shortest passage between u,w shows that the exterior exclusive path has internal mass at least 30.

Take the exterior path of a cycle in the other neighbour component, of internal mass from 14 to 17. It is disjoint from the first two exterior portions. Use disjoint cross connections in the pentagon. This gives a simple cycle of mass from 30+14+4=48 to 33+17+5=55. The windows are violated.

## 3. Other regions

Choose one upper cycle from each of three classes. Mark the three disjoint terminal pairs in R. For a pair (x,y) with exterior path of internal mass b, every internal terminal path of mass m with j doubles must give

    17 ≤ b+m,     3(b+m)+j ≤ 63.

These necessary conditions ignore exterior doubles. They are justified by the single-visit and tree-change properties in MASS16 §1.

For two chosen pairs put their four sites into the region and take any two vertex-disjoint paths connecting them crosswise. With the two corresponding exterior paths these form a simple cycle. It is not short. Indeed the two cross paths can be extended together to a region tree. In that choice the cycle is the binary sum of the two chosen cycles, by injectivity on the exterior edges. A short sum would mean one class. Its mass is at most 2·19+19<64 from the region size bound and b≤19. Thus for total internal passage mass m, double count j and the two exterior masses b,d the necessary tests are

    33 ≤ b+d+m,     3(b+d+m)+j ≤ 127.

Finally insert all six sites and test every simple cycle using all three exterior paths against the ordinary dyadic windows of [double/RESULT](../bridge25_series/double/RESULT.md). The program represents each outside path by a single vertex of its internal mass and charges no doubles there. It still counts the marked double sites only once at the ends. Splitting other degree-two doubles only weakens the tests.

Use the 185 split templates and terminal rules of double/RESULT. For each of the 12 eligible nonpentagonal types, enumerate a terminal pair with each possible exterior mass. Form all disjoint selections passing the pair tests, first two and then three, allowing every compatible arrangement before the last test. The two orders give the following nonzero counts. The compatibility filter on old cycles in structural.py checks those of slack at most two. On more than two merges this is a relaxation, sufficient here.

| region mass | rank | marked branch doubles | pairs | triples before last test | surviving triples |
|---:|---:|---:|---:|---:|---:|
| 9 | 1 | 0 | 1710 | 1755 | 0 |
| 10 | 1 | 0 | 855 | 715 | 0 |
| 11 | 2 | 0 | 29 | 0 | 0 |

Reproduce here in both orders.

    for i in 1 -1
    do
        python3 -IB disjoint.py "$i" > "disjoint$i.log"
    done

As a control, take the pure 9-cycle labelled from zero and two additional paths joining (0,3) and (5,1) with 13 and 15 internal unit vertices. All cycles pass. An additional path on (6,2) with 14 internal vertices produces a forbidden closure using all three. This proves the claim.
