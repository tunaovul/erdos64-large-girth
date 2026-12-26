# All three rows at every degree, 25 December 2026

**Proof using finite checks, refereed by a fresh Astra run only (astra64_ref_threes25, 25 December 2026).** In the case of Lemma 7.3 with no highs and all rows of weight three the hypotheses are inconsistent, for all D. Here q is the number of edges minus vertices plus connected components.

The only allowed cycle orders lie in the open intervals (P,4P/3) for dyadic P≥4 by H1. The degree sum in the connected graph H gives

    q(H) = (n−D)/2 + 1 = 2n/5 + E/30 > 2n/5,

where E=3n−15(D−2)>0 by H2. By the port separation and ported pentagon arguments, H has ports at mutual distance at least three and none on a pentagon.

1. Apply EXITS.md to H. Keep a spanning tree in each component of the union of cycles of orders 5,9,10, removing all its other edges. Every removed edge still has a detour in its chosen tree, so this costs at most n/10 in rank. No cycle of these orders remains.
2. Apply SIXTEEN.md to the remaining graph on the same vertices, now of girth at least 17. Repeat the same deletion on the union of cycles of orders 17 through 21. By that result this costs at most n/8 in rank.
3. Every remaining cycle has order at least 33. Apply TAIL.md to bound the remaining rank by (7/40 − 1/21120)n. The coefficient is exactly 1/12+1/22+1/44+3/128.

All these graphs inherit the allowed cycle orders since they are subgraphs. Only the first stage uses the restrictions on ports. Thus q(H) ≤ (2/5 − 1/21120)n, a contradiction. The conclusion concerns only the original uniform-three case. It gives no universal rank inequality on graphs lacking the port assumptions.

## Sources and audit

All paths below are relative to context/Erdos64. For the port arguments use bridge25_ports/RESULT.md and bridge25_global/PENTAGON.md. The support enumeration uses astra64_close_V/round1/FINITE.md and clusters.py. The local charge is in bridge25_series/EXITS.md and exits.py. Stage two uses bridge25_series/first16/SIXTEEN.md with the ear bound explicitly restricted to tight ears as verified in astra64_ref_threes25/REVIEW.md. To reproduce the class checks in an empty scratch directory copy the contents of first16 to work/round2 there before running the two commands. The source for the general window arguments is astra64_close_V/round1/WINDOW.md. The sharpened estimate is in bridge25_light/TAIL.md. The independent calculations and the working copy reference map are in astra64_ref_threes25. The review reproduced all 46 small component types and all 1,252 configurations at the next scale.
