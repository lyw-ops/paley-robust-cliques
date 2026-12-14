# Review record for 0.1.0-rc.1

Two independent AI reviewers examined [the frozen manuscript](https://github.com/lyw-ops/paley-robust-cliques/tree/89a2819d780237eac27d820ecae4eb1b99fa014a/paper). One reconstructed the arguments and one checked prior work. Both reviews concern `draft-0`. [The revised manuscript](https://github.com/lyw-ops/paley-robust-cliques/tree/6db547bfc7debbab139b9148e9f5f57b67bcbf6b/paper) incorporates the responses below. The revision has not undergone a second independent review. No human referee or journal decision is recorded.

| Review | Main finding | Response in this revision |
| --- | --- | --- |
| [Mathematics](independent-math.md) | No blocking or major error identified. The reviewer obtained the bound $d+m$, the three strictly positive margins for $197/200$, and the full-frame switch including the extra column. | Section 2.3 displays the rounding inequality through the endpoint. Section 3 distinguishes the eigenvalue from its modulus. Appendix A handles the zero numerator and bounds both reduced degrees. |
| [Prior work](independent-literature.md) | The search found no independent match for the two central bounds. Classical Wronskian, switching and resultant arguments overlap individual steps. | Section 1.2 compares exact cliques, conditional Paley RIP and other explicit matrices. Sections 2 and 3 now credit the classical tools. The last paragraph of Appendix A explains the threshold where the older resultant estimate is sharper. |
| [Source history](provenance.md) | The earlier project already disclosed the constructions and weaker estimates. | The paper identifies the earlier account and distinguishes its statements from the analytic refinements. |

### Checks reproduced on 14 December 2026

The local checks used Python 3.15.2 and TeX Live 2025. [The scripts and limitations](../verification/README.md) give the exact ranges.

- Two exact comparisons established the numerical trace threshold. The smallest of the three displayed decimal margins in the proof is 0.000128017.
- The unsigned enumeration covered 89,165 eligible near-clique sets at 5, 13 and 17. The direction tests covered 17,402 combinations of a set and a parameter.
- The signed enumeration covered 128,560 configurations after symmetry reduction, with 649,960 local inequalities.
- All 145,945 maximum-order column sets at 5, 13, 17 and 29 passed the integer positive-definiteness test. Both signs in the switching identity passed for every possible pole.
- The standalone archive produced the same nine-page PDF as the BibTeX build. Citation metadata passed CFF 1.2.0 validation. Five historical file digests matched the pinned Git objects.

The mathematical proof in the paper does not depend on these enumerations.

### Questions for specialist review

1. Does the Taylor coefficient space satisfy the claimed dimension bound for every exceptional set, including the signed construction and the boundary cases?
2. Does the passage from the one-point loss after inversion to the uniform trace criterion preserve the constants at both spectral endpoints?
3. Is the unrestricted choice of threshold in the direction lemma already covered by a more general resultant argument? Is there prior work on the signed estimate using different terminology?

The literature review is a scoped search. It does not establish priority. The public working draft retains the manuscript from `v0.1.0-rc.1`. The [verification tables](../data/README.md) summarize the same finite checks. Human review remains pending.

The author reserves all rights in the [review reports and records](../LICENSE).
