# Robust clique bounds and restricted isometry for Paley graphs of prime order

**Yuwei Lyu** · Private working draft · 14 December 2026

[Read the paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [BibTeX](paper/references.bib) · [Review status](reviews/README.md) · [Source history](reviews/provenance.md)

How many edges must a set of about $\sqrt p$ vertices in a prime Paley graph miss? Deleting a perfect matching from a complete graph halves its clique number while removing a vanishing fraction of its edges. A clique bound alone therefore gives little control of this question.

For primes $p\equiv1\pmod4$, the manuscript gives a lower bound of $(2-\sqrt{3})/4-o(1)$ on the fraction of missing edges when $m\sim\sqrt p$. It also gives a uniform estimate for **every** choice of at most $1.03\sqrt p$ columns of the Paley equiangular tight frame, including the extra column.

## Results in the manuscript

Write $d=(p-1)/2$. For a set $A$ of size $m$, let $E$ count ordered pairs with nonsquare difference, so that a missing edge contributes twice.

| Result | Hypotheses | Bound |
| --- | --- | --- |
| Theorem 1, near-cliques | $1\le m\le d+1$ and $E\le m^2/2$ | $m(m-1)\le d+2\sqrt{E(m^2-E)}$ |
| Theorem 3, spectral norm | $m\le 1.03\sqrt p$ | The principal submatrix of the normalized quadratic character matrix has norm at most $197/200$. |
| Corollary 4, full frame | $1\le s\le \lfloor1.03\sqrt p\rfloor$ | Every such column set has squared singular values in $[3/200,397/200]$. |
| Theorem 9, real signs | $p\ge17$, fixed $K\ge1/\sqrt 2$, at most $\min(K\sqrt p,d+1)$ nonzero entries in $\{-1,1\}$ | The absolute Rayleigh quotient is at most $\sqrt{1-1/(4K^2)+7K/\sqrt p}$. |

The proof bounds the dimension lost at a vertex from each missing neighbour. Inverting the other vertices about that vertex turns a character sum into a signed triangle count. Comparing the third and second traces then controls an eigenvalue of either sign. The appendix gives a second missing-edge argument for $m^2<p$.

The support exponent remains $1/2$. [Randomstrasse101, Conjectures 26 and 29](https://arxiv.org/abs/2603.29571v1) concern the localized theta limit and uniform conditioning at a larger exponent. Both questions remain outside the conclusions of this paper.

## Reproduce the draft

Run these commands at the repository root.

```sh
make check
make pdf
make bundle
```

- `make check` uses Python 3.10 or later and its standard library. See [verification coverage](verification/README.md) for the finite ranges and exact comparisons.
- `make pdf` builds `paper/main.pdf` using pdfLaTeX, BibTeX and the New PX fonts. A full TeX Live 2025 installation was used for the checked copy.
- `make bundle` runs the checks and builds a two-file source archive at `build/paley-review-source.zip`. It unpacks the archive in a clean directory and requires a byte-for-byte PDF match on the same toolchain.
- `python3 -B verification/provenance.py` checks the original source and PDF against pinned hashes in a full Git clone.

AI systems contributed to the mathematical arguments, drafting and review. The provenance statement in the paper describes their role. The draft awaits human review. The files here carry no claim of priority or journal acceptance.
