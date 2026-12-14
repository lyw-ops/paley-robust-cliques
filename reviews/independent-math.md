# Independent mathematical referee report on draft-0

| Item | Reviewed object |
| --- | --- |
| Source | draft-0, paper/main.tex |
| Commit | 89a2819d780237eac27d820ecae4eb1b99fa014a |
| Git blob | ee275d0ba3d52ccd0a2bda13c2f0e7926dd806de |
| SHA-256 of the source bytes | bb111fd08a6852914c19dc2a00bd346ad71d1b7e98660c3791ac1496f8db4ab3 |
| Referee | Independent AI reviewer, 14 December 2026 |

## Assessment

I found no blocking or major mathematical error. The argument gives the stated near-clique inequality, the uniform spectral bound and the full-frame conclusion under the stated hypotheses. I also checked the separate signed-vector theorem and the alternative proof for $m^2<p$. The suggestions at the end concern clarity.

I reviewed the tagged TeX source directly and reconstructed the proofs independently. This is AI review. Human mathematical review and formal certification remain outstanding. My scope excludes the accuracy of the bibliography, the account of earlier drafts, literature comparisons, priority and attribution. The conclusions apply to the source identified above.

## The local inequality and the rounding term

In the ordinary Wronskian, a product of derivatives has degree at most $\sum_j n_j-\binom R2$. At that degree the determinant of falling factorials is Vandermonde. Distinct degrees in $[0,p-1]$ remain distinct modulo $p$. The determinant itself may have degree at least $p$, which does not affect the polynomial root count. Eliminating lowest powers at $x$ gives distinct orders. The kernel of reduction has a basis consisting precisely of the resulting vectors of order at least $\kappa$. If its dimension is at least $r$, summing the smallest possible orders of the top $r$ and the remaining $R-r$, then deducting $\binom R2$, gives $r(\kappa-R+r)$. Taking the maximum with zero is valid.

For the unsigned family, $m-1\le d\le N\le d+m-1\le p-1$. Interpolation annihilates every moment up to $m-2$ and gives one at $m-1$. Thus the first nonzero term in the expansion indexed by $i$ occurs at $i=m-1-j$, with nonzero binomial factor. The constant correction affects only the polynomial of degree $d>0$. The degrees run from $d-R+1$ to $d$, giving Wronskian degree $R(d-R+1)$.

For $i<\kappa$, the factor $(x-y)^{\kappa-i}$ kills the diagonal even after replacing the character by one. The only moment of degree $m-1$ occurs at $(i,j)=(0,R-1)$ with leading coefficient $(-1)^\kappa$. On an exceptional pair the true summand minus its replacement equals twice the true summand. Every Taylor image therefore belongs to a common span of at most $\delta_x$ vectors at that vertex. All required factorials are units. This proves the claimed rank loss. At $R=m$, reduction modulo one is vacuous and the local left side is zero. The cases $m=1$ and $m=d+1$ also satisfy the degree bounds.

With $\gamma^2=\varepsilon(1-\varepsilon)$, the chosen integer $R$ lies in $[1,m]$ and dominates $\varepsilon m$. On the nonnegative axis the positive part of $z^2+(\kappa-R)z$ is convex and nondecreasing, including when $2R>m$. Jensen's inequality followed by dropping the positive part gives
\[
 m^2-mR-\gamma^2m^3/R\le d-R+1.
\]
Completing the square now gives the full chain
\[
 m^2(1-2\gamma)
 \le d-R+1+(m/R)(R-\gamma m)^2
 \le d-R+1+m/R
 \le d+m.
\]
Here $0\le R-\gamma m\le1$, with difference one when $\varepsilon=0$. In that case $R=1$ and the result is exactly $m(m-1)\le d$. A clique automatically has $m\le d+1$ by regularity. At $\varepsilon=1/2$ the inequality is valid and gives no restriction.

The density corollary follows by solving the quadratic with positive leading coefficient. When $b=d+1<m$, the expected normalized error is scaled by $(b-1)m/[b(m-1)]<1$. A subset meeting the same threshold would force $b=O_{\varepsilon_0}(\sqrt p)$, impossible for large $p$. Numerically $c(0.05)$ is approximately $0.941463$. For $m\sim\sqrt p$ the smaller root of $\varepsilon(1-\varepsilon)=1/16$ is approximately $0.0669873$. The distinct-pair normalization, the eventual $6.69\%$ lower bound and its nonsquare dilation counterpart all follow.

## The uniform norm bound

Write $S$ for the nonnegative sum after dilation. The empty set is trivial. For $p\ge5$, $(p+1)^2-6p=p^2-4p+1>0$, so $m+1\le C\sqrt p$ ensures the near-clique size condition. Squaring only the positive part and using $S+m=m^2-2E$ gives
\[
 (S+m)^2+(m^2-m-d)_+^2\le m^4.
\]
For $D=p/2+m$ and $m^2\le D$, the two inequalities in the draft add to $3m^2\le(1+C^2)p$. The uniform comparison $5/6<\sqrt3/2$ suffices. For $m^2>D$, replacing $m+d$ by the larger $D$ weakens the bound safely. Hence
\[
 S^2\le pm^2-p^2/4+2m^3-pm-m^2
 \le (C^2-1/4)p^2+(2C^2-3)pm-m^2.
\]
The term $-2pm$ needed in the last step comes from $m^2\le C^2p-2m-1$ in $pm^2$. This is where removing one vertex matters. The residual coefficient $2C^2-3$ is nonpositive throughout the stated interval.

The inverted difference is $(y-x)/((x-a)(y-a))$. Taking its character gives exactly the three factors in the trace, with repeated indices contributing zero. The sum is over ordered triples, so no additional factor of six occurs. Each inverted set has size $v-1$, giving $|\operatorname{tr} T_A^3|\le C\sqrt{C^2-1/4}$. If $u$ is the modulus of a largest-modulus eigenvalue, the other absolute cubes sum to at most $(v(v-1)/p-u^2)^{3/2}$ by the comparison of the $\ell^3$ and $\ell^2$ norms. The reverse triangle inequality covers both signs. For $u\ge\alpha$, replacing $u$ by $\alpha$ and the trace of the square by $C^2$ weakens the lower bound.

I recomputed the following exact rational differences at $C=103/100$ and $\alpha=197/200$.

| Difference | Value |
| --- | ---: |
| $0.928^2-C^2(C^2-1/4)$ | $0.00090019$ |
| $0.302^2-(C^2-\alpha^2)$ | $0.000529$ |
| $\alpha^3-0.302^3-0.928$ | $0.000128017$ |

All three are strictly positive. The criterion proves even the strict norm inequality, without a small-prime exception. Empty and singleton supports have zero norm. Real symmetry supplies the complex quadratic form statement.

## The full frame

The finite columns have squared norm $(1+2d)/p=1$. The extra column raises the squared norm of row zero from one to two. All other rows have squared norm two and the rows are mutually orthogonal. Conjugation preserves the Gauss sum since $\chi(-1)=1$. In its squared modulus the inner sum is $p-1$ at $u=1$ and $-1$ otherwise, yielding $p$. The finite Gram deviation is $\sigma T$ for a real sign $\sigma$, and the off-block column is $\mathbf 1/\sqrt p$. Squaring the deviation proves the stated identity for $T^2$.

For a support containing infinity, a pole outside the finite indices exists since $1.03\sqrt p<p$. Inversion maps the finite indices to distinct nonzero elements. The two diagonal signs cancel the denominator characters on finite pairs. On an infinity pair the product reduces to $\sigma^2\chi(x-a)^2=1$. The switch works for either Gauss sum sign, including a singleton at infinity. The Gram interval $[3/200,397/200]$ gives full column rank and condition number at most $\sqrt{397/3}$.

## Real signs

Transporting signs by a nonsquare changes the sign of the form. For $m\ge2$ the chosen $R$ is at most $\lceil m/2\rceil\le m-1$. With $\kappa=m-1-R$, the top $m$ coefficients of the shifted powers give an invertible scaled Vandermonde since $m-1\le N<p$. The coefficient vectors of the signed family are independent by evaluation of polynomials of degree below $R$ at $m$ distinct points with nonzero weights. Distinct degrees at most $N$ give Wronskian degree at most $R(N-R+1)=R(d+m-2R)$.

Replacing the character by $s_xs_y$ leaves a common $s_x$ and moments of degree at most $m-2$. No vertex-dependent correction is needed. The same rank argument applies, including $\kappa=0$. Restoring the missing unit in the Jensen product costs $m(R-\varepsilon m)/R\le m$. Rounding costs at most $m/R\le m$. Thus $d+m-2R+m+m/R\le d+3m=D$.

For $D\le m^2$, the subtracted term $D^2/(m^2p)$ is at least $(1-1/p)^2/(4K^2)$. The remaining error $1/(2pK^2)$ is at most $K/\sqrt p$ because $2K^3\sqrt p\ge1$. For $D>m^2$, the squared Rayleigh quotient is at most $m^2/p<D/p\le1/2+3K/\sqrt p$. The hypothesis $K\ge1/\sqrt2$ suffices here. The gap for fixed $K$ is asymptotic and applies to the stated sign class. In a square field the subfield example works since $r-1$ divides $(r^2-1)/2$, giving quotient $(r-1)/r$.

## Appendix

There are $m+k-1\ge k+1$ available rows. At $Y=0$, a dependence gives $\deg E\le L-k$ and $E\equiv(a-X)D$ modulo $(X-a)^m$. Differentiation loses at most one order. Therefore $E'D-ED'+D^2$ has at least $L$ zeros counted with multiplicity and degree at most $\max(L-1,2k)<L$. It vanishes identically. The numerator of $(E+XD)/D$ has degree at most $\max(L-k,k+1)<p$ and the denominator has degree at most $k<p$. For a nonzero reduced fraction with zero derivative, coprimality forces each polynomial to divide its derivative. The degree bound makes both constant. The zero fraction gives $c=0$ directly. Hence $(c-a)D$ is divisible by $(X-a)^m$ for each $a$, forcing $\deg D\ge m(m-1)>k$.

Monic division does not increase total degree, so the minor degree follows by adding the column degree bounds and subtracting the smallest possible sum of distinct row indices. Specialization commutes with division. At each slope $u$, vanishing at all distinct projected values leaves dimension $j(u)$ before coefficient projection. Constant column operations chosen separately at each $u$ therefore give the claimed root multiplicity. For $k=0$ this yields at least $L+1$ finite directions, plus the vertical one.

A nonsquare slope requires two nonzero differences of opposite characters. Each ordered collision determines exactly one slope, giving $2B(L-B)$ ordered collisions. Each fibre of size $s$ contributes at least $2(s-1)$. Subtracting the bound on the total deficit from $d(k+1)$ gives $(k+1)(L-d-k)$. For $L>d$, taking $k=\lfloor(L-d)/2\rfloor$ is admissible and both factors are at least $(L-d)/2$. This proves the required inequality, even with $L-B$ in place of $m^2-B$.

## Independent finite checks

I used direct integer enumeration with the quadratic character computed by modular exponentiation. These checks supplement the proofs and do not establish uniformity.

| Prime | Nonempty sets through size $d+1$ | Unsigned local inequalities over all $R$ | Direction inequalities over all admissible sets and $k$ |
| ---: | ---: | ---: | ---: |
| 5 | 25 | 55 | 10 |
| 13 | 5,811 | 32,630 | 936 |
| 17 | 89,845 | 666,451 | 16,456 |

I also checked the squared near-clique bound under its error hypothesis, the two collision inequalities and the example at $p=17$ with total $4\cdot2+6=14$. For $p=17$ and sizes two through five, fixing the first sign positive left 121,040 signed configurations. All 458,864 signed local inequalities and all signed circle bounds passed. For $p=5,13,17,29,37,41$ I tested every pole, every ordered pair away from that pole for inversion, and every ordered pair including infinity for the switch, with both choices of $\sigma$. No counterexample occurred.

## Minor suggestions

- At lines 314-316, display the full inequality chain above to make the endpoint $\varepsilon=0$ and the precise $d+m$ explicit.
- At line 386, write "Choose an eigenvalue $\lambda$ of largest modulus and put $u=|\lambda|$." This makes the subsequent comparison with positive $\alpha$ unambiguous.
- At lines 595-599, state the numerator degree bound and explicitly include the zero quotient as $c=0$. This highlights why a nonconstant rational function with zero derivative cannot occur here.
