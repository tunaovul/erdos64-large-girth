# Power-of-two cycles in graphs of large girth

Erdős and Gyárfás asked whether every finite graph with minimum degree at least 3 has a cycle whose length is a power of two. This is [Erdős problem 64](https://www.erdosproblems.com/64). It is open.

This repository proves the case where the graph has no short cycles.

**Theorem.** There is an absolute constant $`g_*`$ such that every finite simple graph with minimum degree at least 3 and girth at least $`g_*`$ contains a cycle whose length is a power of two.

The proof is in [PROOF.md](PROOF.md).

## What this does and does not say

- It covers every such graph of large girth, of any size and with any maximum degree. In particular it covers all cubic graphs of large girth.
- The proof gives no value for $`g_*`$. It only shows that one exists, and a value read off from the proof would be enormous.
- By itself it says nothing about graphs with short cycles. The next section goes further, but the problem itself stays open.

## Beyond large girth

[EXPANDERS.md](EXPANDERS.md) allows short cycles that overlap in any way. It proves two more statements.

- **Theorem A.** Every sufficiently large bridgeless cubic graph on $`n`$ vertices with edge expansion at least $`n^{-1/20}`$ has a cycle whose length is a power of two.
- **Theorem B.** In a graph with no such cycle one can delete $`O(n/k^{1/19})`$ edges, plus a term for vertices of degree other than three and for leaves of the bridge structure, and leave only components of at most $`k`$ vertices, for every $`k`$.

So a counterexample has to be poorly connected at every scale. The case that remains is graphs made of small pieces joined by few edges.

## Idea of the proof

1. In a counterexample the vertices of very large degree carry only a small share of all edges. Otherwise short paths between them would form a graph of large average degree. By a theorem of Liu and Montgomery that graph has a power-of-two cycle, and it lifts to one in the original graph.
2. After removing those vertices the degrees are bounded. At some length scale $`L`$ there are many disjoint cycles of length about $`L`$, and more than a third of their vertices have a short path to another of these cycles.
3. A random walk from cycle to cycle can go around each one in two ways. The two choices differ in length by an amount that varies enough to reach every fourth integer in a long interval. This is where more than a third is needed, since at exactly a third all the differences could be multiples of three.
4. Joining many such paths gives cycles of every length divisible by 4 between some $`A`$ and more than $`2A`$. A power of two lies in between.

## What was known

- Large average degree is enough (Liu and Montgomery, [J. Amer. Math. Soc. 2023](https://doi.org/10.1090/jams/1018)). The proof here uses this theorem.
- For regular graphs, the repository [adoshi-6/erdos-problem-64-research](https://github.com/adoshi-6/erdos-problem-64-research) reports the result when the girth grows with the number of vertices, like a power of log log n.
- The conjecture is also known for several special classes, for example 3-connected cubic planar graphs (Heckman and Krakovski, [Electron. J. Combin. 2013](https://doi.org/10.37236/3252)).

I did not find the theorem above in the literature. If you know an earlier source, please open an issue.

## How it was found and checked

I used a multi-model AI system that I set up. GPT-6.3 Astra found the proofs. For each of the two files, Claude read it line by line and a separate run of Astra was asked to break it. Neither found a gap. There is no Lean proof yet, and no expert has reviewed it so far. Corrections are very welcome.

## License

Apache-2.0, see [LICENSE](LICENSE).
