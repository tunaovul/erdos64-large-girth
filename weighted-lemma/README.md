# Notes on the weighted lemma, 26 December 2026

These are the documents behind the 26 December rows of [PRIORITY_STAMPS.md](../PRIORITY_STAMPS.md). They are released unchanged, so you can recompute every digest.

## The stamped documents

- [bridge25_reviews/HEAVY_2026-12-26.md](bridge25_reviews/HEAVY_2026-12-26.md) covers every root degree when all ordinary rows are heavy, with any number of high-degree vertices.
- [bridge25_reviews/NONUNIT_2026-12-26.md](bridge25_reviews/NONUNIT_2026-12-26.md) covers every root degree with no high-degree vertices and no unit rows.
- [bridge25_reviews/ONECORE_2026-12-26.md](bridge25_reviews/ONECORE_2026-12-26.md) covers one light row whose removal leaves a 2-connected graph.
- [bridge25_series/UNIFORM.md](bridge25_series/UNIFORM.md) covers the case where every row has weight three.

Each of the first three has a `.sha256` file next to it. It lists the exact versions of the arguments, programs, logs and referee reports it rests on. All of the listed files are in this folder. The list for NONUNIT is incomplete, though. Its argument also uses several earlier working notes that are neither listed nor released here, so it can't be checked from this folder alone. (Corrected 29 December 2026.) [manifest_erdos64_20261226.txt](manifest_erdos64_20261226.txt) is the larger stamped list. Most of its files are working notes on the open cases, and those stay private for now.

The lemma itself is stated in [LEMMA.md](LEMMA.md). It is the last open step in my reduction of Erdős problem 64 to a weighted cycle lemma.

## What this is and is not

The cases with unit rows are still open. So are the cases where high-degree vertices meet light rows. Nothing here settles problem 64.

The arguments and programs were written by AI runs (GPT-6.3 Astra) in my lab. Every claim was checked by a separate fresh run that had not seen how it was written. The computations were repeated in two search orders with an independent checker. Some claims rest on earlier results listed in the reports. Nobody has checked these by hand yet, and there is no Lean proof. Please read them as work in progress.
