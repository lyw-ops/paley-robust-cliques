# Scope of the checks

Run `make check` from the root with Python 3.10 or later. The tests are deterministic, offline and use only the standard library. A failure exits with a nonzero status. The unbounded assertions rely on the paper's proofs.

The checker regenerates all five [CSV tables](../data/README.md) in memory and compares them with the tracked files. A missing table or a difference of even one byte fails the check. To update the files intentionally, run `make data` and inspect `git diff -- data/`. The Python scripts, Makefile and CSV data are covered by the [MIT License](../LICENSE).

| Check | Inputs | Quantity tested |
| --- | --- | --- |
| Trace criterion | Exact fractions | Both the printed decimal comparisons and an independent elimination of the square roots. Also checks the squared condition number 397/3. |
| Local degree | Every nonempty set of size at most (p+1)/2 at p = 5, 13, 17 | Every admissible dimension in Proposition 5. The near-clique test includes exactly the eligible sets in Theorem 1. |
| Direction counts | All sets with at least two elements and size squared below p at the same three primes | All admissible integers k in the appendix. |
| Real signs | p = 13 for sizes 2 to 7 and p = 17 for sizes 2 to 5, after translating a vertex to zero and fixing its sign | The signed local degree inequality for every admissible dimension and the signed missing-pair inequality in the nonnegative orientation. |
| Frame | p = 5, 13, 17, 29 | Every missing point in the inversion formula, both possible Gauss signs, and all column subsets of the maximum allowed size in the full frame. |

The frame calculation builds the integer sign matrix M of the Gram deviation, including the extra column. Sylvester's criterion applied to the integer matrix

    197^2 p I - 200^2 M^2

tests the claimed strict bound without floating-point eigenvalues. Fraction-free elimination evaluates the leading principal minors. Smaller column sets are compressions. Reversing the Gauss sign amounts to negating M and switching the extra coordinate, so the norm test needs only one orientation. The input formula for M comes from the Gauss sum calculation in the paper.

The separate [historical comparison](../reviews/provenance.md) checks Git objects. The build script compiles the current manuscript with BibTeX, and can compile the two-file review archive in a fresh directory without BibTeX. The two resulting PDFs must be byte-identical on that toolchain. PDF bytes may vary between TeX installations.
