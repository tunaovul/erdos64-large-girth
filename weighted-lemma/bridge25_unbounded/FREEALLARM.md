# Including defective sevens and eights in the bundle bound

**Proposed strengthening of FREEARM.md.** Assume its hypotheses except that the $t\ge3$ arms in each selected high-to-high bundle need not have exceptional sevens. Each still has the form $x-u_i-v_i-y$ with two ordinary vertices, so the permitted four-ordinary cycles force all these vertices to be sevens or eights. If $b$ counts eights and $F$ counts lower-three turns on the arms, then $b,F\le1$. Indeed any two arms together permit at most one of each. Use $m$ for exit incidences as before. We obtain
$$
 S\ \ge\ 4+\sum_{\rm bundles}\left(t-1+3m/4-F-b/2\right)
    \ \ge\ 4+\sum_{\rm bundles}(7t/4-5/2).
$$

## Changes to the charges

Keep the colouring, construction of $J$, and the virtual-edge cost three. Use the following corrections on exits in place of the two constants there. An A exit still takes the additional $-5$ when attached, only for the induction.

| row and turn on the arm | A | B |
|---|---:|---:|
| seven at four | −6 | −1 |
| seven at three | −4 | 1 |
| eight, either turn | −5 | 0 |

The cuts and induction on pending exits are identical. A B exit continued directly to its high gives at most its indicated score. If there is no attached exit at either side of a used virtual edge, use any arm with lower end at most ten and upper end at least sixteen, including both highs.

In the one-exit comparison with a used virtual edge, the shorter route has lower end at most eight for an exit at a seven taking four on the arm, at most nine otherwise. The longer route has upper end at least 23 for a seven and 24 for an eight. Thus the combined score is at most $-7,-5,-6$ for the three rows of the table, precisely the adjusted charge in the A case or better in the B case. The intervals still touch since the shorter has upper end at least fifteen and the longer has lower end at most fourteen.

Suppose both exits are attached. On the same arm the short lower end is at most eight and the long upper end at least thirty, giving score at most $-14$ against an allowance of at least $-8$. The short upper end at least fourteen and the longer lower end at most eighteen need exterior width at least three.

On distinct arms write $e=u_i,f=v_j$ and use their B charges $w_e,w_f$. Either exterior turn has twice its lower end at most $r+w$. Thus twice the lower end on $u_i,x,u_j,v_j$ is at most $r_e+w_e+r_f+w_f+10$. On $u_i,x,u_k,v_k,y,v_j$ with a third arm k, the upper end is at least $r_e+r_f+16$. The score is at most $w_e+w_f-6$, exactly the required allowance $4+w_e+w_f-5-5$. The first upper end is at least 22 and the other lower end at most eighteen.

For a pending exit requesting a B vertex alone the direct lower end is at most four and the longer upper end at least 29, excluding the A high. The longer lower end is at most seventeen against the direct upper end at least seven, needing exterior width at least nine. For two exits at the same A vertex making the same request, the lower end including the high is at most nine and the upper end at least 29. This gives score at most $-11$, sufficient. Here a longer lower end at most seventeen against a direct upper end at least fifteen needs exterior width at least one.

These widths are available as before since a lift through any of these arms cannot be a triangle. In fact a two-high four-ordinary cycle cannot share an ordinary vertex with a triangle. The argument at the start of FREESHORT.md uses only the ordinary and high counts, not the unbalanced shape. For a direct check, a common path of two edges would leave a one-high pentagon sharing an ordinary vertex with that triangle, impossible by FREEFIVE.md. Any chord of the six-cycle gives such a triangle or two quadrangles, so is impossible. A single common edge on the high side would leave a cycle with five ordinary vertices and two highs, impossible. A single common edge between sevens would force both to take nonexceptional turns on the six-cycle, also impossible. Thus the shorter lift has at least four ordinary vertices and all gaps are covered by changing one choice at a time.

## Averaging

Relative to the perfect-arm calculation, a cubic defective seven gets two more units in either column and a cubic eight one more unit. Their old contributions are unchanged. A port taking a lower-three turn loses two units of old contribution against the corresponding lower-four port, and an eight port loses a further unit relative to a seven. Hence the change to the gain for each selected bundle is at worst $-2F-b$. Selection probability one half proves the result.
