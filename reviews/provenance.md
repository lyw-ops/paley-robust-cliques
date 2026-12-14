# Source history

The following links point to Git objects in the original Paleygraph1 repository. Dates are the recorded author dates in UTC+8. Matching hashes identify the files the project used. They cannot independently establish priority, correctness or the date a result first became public.

| Date | Record | Scope |
| --- | --- | --- |
| 10 December 2026 | [Round 341](https://github.com/lyw-ops/Paleygraph1/blob/a2983f49fdee56fbd44fca983ebe7945c5931507/research/round-341-acceptance.json) | Wronskian argument for missing edges, a separate argument counting directions and signed differences, and limitations of the conclusions. |
| 11 December 2026 | [Round 342](https://github.com/lyw-ops/Paleygraph1/blob/3d64bf0674073e92d530dad2de8f6e807e4e04e1/research/round-342-acceptance.json) | Signed Wronskians, inversion and triangle traces, including a norm bound of 199/200 with a small-prime check. |
| 12 December 2026 | [Near-cliques and spectral gaps](https://github.com/lyw-ops/Paleygraph1/blob/faba4b35e6d7d0bd83031784578d98b7cb7275f9/site/near-cliques.md) | Earlier exposition of the two methods. The near-clique inequality has the error term 2m in this version. |
| 14 December 2026 | [Original manuscript](https://github.com/lyw-ops/paley-robust-cliques/tree/89a2819d780237eac27d820ecae4eb1b99fa014a/paper) | The unsigned draft adds the exact rounding identity, the one-point estimate, 197/200 at order 1.03 times the square root of p, and the full-frame argument. |

The original manuscript files were copied unchanged into this repository as `paper/main.tex` and `paper/main.pdf`. The annotated tag `draft-0` marks those files before the byline and bibliography changes. The earlier project records describe AI reviews within their individual scopes. They do not certify later statements. The current manuscript credits the role of AI systems in developing and drafting the arguments.

## Reproducing the comparison

[The provenance checker](../verification/provenance.py) pins SHA-256 digests for the two original manuscript files and the three historical sources. It reads the named objects without checking out a revision. From a full clone run the first command. To verify all five objects, also supply a local clone containing the original project history.

```sh
python3 -B verification/provenance.py
python3 -B verification/provenance.py --history /path/to/Paleygraph1
```

The snapshot is tied to Git objects. The working copies of the original notes, reports, website and manuscript stay in their original repository. The current project's release and review decisions are separate from the research rounds.
