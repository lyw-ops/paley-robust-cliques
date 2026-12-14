# Robust clique bounds and restricted isometry for Paley graphs of prime order

**Yuwei Lyu** · Public working draft · 14 December 2026

[Read the PDF](paper/main.pdf) · [Verification data](data/README.md) · [Review record](reviews/README.md) · [Citation](CITATION.cff) · [License](LICENSE)

How many edges must a set of about $\sqrt p$ vertices in a prime Paley graph miss? Deleting a perfect matching from a complete graph halves its clique number while removing a vanishing fraction of its edges. A clique bound alone therefore gives little control of this question.

For primes $p\equiv1\pmod4$, the manuscript gives a lower bound of $(2-\sqrt{3})/4-o(1)$ on the fraction of missing edges when $m\sim\sqrt p$. It also gives a uniform estimate for **every** choice of at most $1.03\sqrt p$ columns of the Paley equiangular tight frame, including the extra column.

## Results in the manuscript

Write $d=(p-1)/2$. For a set $A$ of size $m$, let $E$ count ordered pairs with nonsquare difference, so that a missing edge contributes twice.

| Result | Hypotheses | Bound |
| --- | --- | --- |
| Theorem 1, near-cliques | $1\le m\le d+1$ and $E\le m^2/2$ | $m(m-1)\le d+2\sqrt{E(m^2-E)}$ |
| Theorem 3, spectral norm | $m\le 1.03\sqrt p$ | The principal submatrix of the normalized quadratic character matrix has norm at most $197/200$. |
| Corollary 4, full frame | $1\le s\le \lfloor1.03\sqrt p\rfloor$ | Every such column set has squared singular values in $[3/200,397/200]$. |
| Theorem 9, real signs | $p\ge17$, fixed $K\ge1/\sqrt 2$, at most $\min(K\sqrt p,d+1)$ nonzero entries in $\lbrace -1,1\rbrace$ | The absolute Rayleigh quotient is at most $\sqrt{1-1/(4K^2)+7K/\sqrt p}$. |

The proof bounds the dimension lost at a vertex from each missing neighbour. Inverting the other vertices about that vertex turns a character sum into a signed triangle count. Comparing the third and second traces then controls an eigenvalue of either sign. The appendix gives a second missing-edge argument for $m^2<p$.

The support exponent remains $1/2$. [Randomstrasse101, Conjectures 26 and 29](https://arxiv.org/abs/2603.29571v1) concern the localized theta limit and uniform conditioning at a larger exponent. Both questions remain outside the conclusions of this paper.

## Repository guide

| Directory | Contents |
| --- | --- |
| [paper/](paper/) | The manuscript as a [PDF](paper/main.pdf), [LaTeX source](paper/main.tex) and [bibliography](paper/references.bib) |
| [data/](data/) | Five CSV tables with [column definitions and an example](data/README.md) |
| [verification/](verification/) | [Exact arithmetic checks](verification/check.py), [build script](verification/build.py) and [source comparison](verification/provenance.py) |
| [reviews/](reviews/) | [AI reviews and responses](reviews/README.md) and [source history](reviews/provenance.md) |

[Version `v0.1.0-rc.2`](CHANGELOG.md) preserves the manuscript from `v0.1.0-rc.1`. AI systems contributed to the arguments, drafting and review. The paper describes their role. Human review is pending. Work is paused and no arXiv submission has been made.

## Reproduce the checks

Run `make check` at the repository root with Python 3.10 or later. The checks use only the standard library and run offline. They repeat the finite tests and compare all five CSV files byte for byte. The [verification notes](verification/README.md) describe the ranges and limits of the tests.

| Table | Coverage |
| --- | --- |
| [Near-cliques](data/near-cliques.csv) | 89,165 eligible sets out of 95,681 sets |
| [Directions](data/directions.csv) | 17,402 pairs of a set and a threshold |
| [Real signs](data/signed.csv) | 128,560 configurations and 649,960 local inequalities |
| [Full frame](data/frame.csv) | 145,945 subsets, including 24,514 with the extra column |
| [Trace comparisons](data/trace.csv) | Three exact rational margins |

### Other commands

- `make data` regenerates the five CSV files. Use `make check` to verify them without overwriting them.
- `make pdf` builds `paper/main.pdf` using pdfLaTeX, BibTeX and the New PX fonts. A full TeX Live 2025 installation was used for the checked copy.
- `make bundle` runs the checks and builds a two-file source archive at `build/paley-review-source.zip`. It unpacks the archive in a clean directory and requires a byte-for-byte PDF match on the same toolchain.
- `python3 -B verification/provenance.py` checks the original source and PDF against pinned hashes in a full Git clone.

## License

The [MIT License](LICENSE) covers the code (`Makefile` and `verification/*.py`) and verification data (`data/*.csv`) only. Yuwei Lyu reserves all rights in the paper, its source and bibliography, and the review reports and records.
