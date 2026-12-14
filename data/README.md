# Verification data

These five tables summarize the finite checks for [the working paper](../paper/main.pdf). The [Python program](../verification/check.py) generates all inputs from the primes, support sizes and rational constants in the paper. No external dataset is needed. The tables contain counts and extrema, with one row per parameter choice.

Run `make check` at the repository root to repeat the enumeration and compare all five tables byte for byte. Run `make data` to deliberately regenerate the CSV files. Each file has an ASCII header, a comma separator, integer measurements and LF line endings.

## [Near-cliques](near-cliques.csv)

For each prime `p` and size `m`, `sets` counts all $m$-element subsets of $\mathbb F_p$. A missing edge contributes two ordered pairs to $E$. The column `eligible` counts sets with $2E\le m^2$, while `min_ordered_missing` is the minimum $E$ over **all** sets in the row. The column `local_checks` counts checks of Proposition 5 for every set and dimension $1\le r\le m$.

For example, at $p=13$ and $m=4$ there are 715 sets, of which 676 are eligible. The minimum is two ordered missing pairs, or one missing edge. All 715 sets enter the 2,860 local checks.

## [Directions](directions.csv)

Each row fixes `p`, `m` and the appendix parameter $0\le k<m(m-1)/2$. The column `sets` counts all sets tested at that value of `k`. The same set occurs at several thresholds. For $j_u=m^2-\lvert A-uA\rvert$, `min_slack` is the minimum over those sets of

$$
(k+1)(p-m(m-1)+k-1)-\sum_{u\in\mathbb F_p}\max(0,k+1-j_u).
$$

A zero minimum means that equality occurs for at least one set.

## [Real signs](signed.csv)

At each `p` and `m` the support contains zero and its sign there is positive. The column `configurations` counts the $\binom{p-1}{m-1}2^{m-1}$ choices after these restrictions. The column `local_checks` counts the $m-1$ dimension checks per configuration. The column `max_abs_sum` gives the largest absolute value of the unnormalized sum $\sum_{x,y\in A}s_x s_y\chi(x-y)$, where $\chi$ is the quadratic character.

## [Full frame](frame.csv)

Each row uses the largest allowed size $k=\lfloor1.03\sqrt p\rfloor$. The `subsets` column counts all $\binom{p+1}{k}$ choices. The columns `with_extra` and `without_extra` partition them according to whether the column at infinity is present. The [verification notes](../verification/README.md) describe the integer test and the separate inversion checks for both signs.

## [Trace comparisons](trace.csv)

Each margin is the exact fraction `numerator` divided by `denominator`. Set $c=103/100$, $\alpha=197/200$, $t=928/1000$ and $u=302/1000$.

| `comparison` | Margin | Exact decimal |
| --- | --- | --- |
| `trace` | $t^2-c^2(c^2-1/4)$ | 0.00090019 |
| `remainder` | $u^2-(c^2-\alpha^2)$ | 0.000529 |
| `cubic` | $\alpha^3-u^3-t$ | 0.000128017 |

The three positive margins check the numerical substitutions in the proof. The finite enumerations alone cannot prove a bound for all primes.

The five CSV files are available under the [MIT License](../LICENSE).
