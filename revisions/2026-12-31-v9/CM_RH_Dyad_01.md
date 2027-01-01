# CM.RH.Dyad.01 · Prime recovery and matching on one wire

**TRYX research candidate · 31 December 2026 · Virgil Lee Gattenby**  
Built with ChatGPT from the earlier TRYX wire verifier. Standalone experiment. No change to the locked collective. The T labels below index local operations. This run does not execute the ENIAD dependency checkers or Lean.

**Decision — bounded pass.** The measurement identifies one set of generators among 1,024. The same set uniquely reproduces an actual zeta zero in the stated band. The matching proof uses analytic separation independently of this decoding. Research novelty and universal placement remain open.

## Circuit contract

Hold the height parameter $14\le Y\le15$ fixed on each run. The only position is $0\le X\le1$. Write $s=X+iY$. Complex measurements have two scalar components at the same address. The dyad endpoints remain 0 and 1. Never replace an input address by its midpoint.

### T1–T3 · Recover the generators

For any subset $S$ of the integers 2 through 11, define
$$
w_S(n)=\sum_{j\in S}\log j\ \#\{k\ge1:j^k\mid n\},\qquad
F_S(s)=\zeta(s)+\sum_{n=2}^{11}\left(\frac{w_S(n)}{\log n}-1\right)n^{-s}.
$$
Equivalently each candidate uses the same constant 1 and analytically continued tail beginning at 12, with the displayed weights divided by $\log n$ on the intervening terms. This is a proposed family of alternatives. Its common tail is external information. All bases, including composites, obey exactly the same power rule.

Let $P=\{2,3,5,7,11\}$. Unique factorization gives $w_P(n)=\log n$, so $F_P=\zeta$. At the smallest base where a candidate differs from $P$, the coefficient changes by exactly one in absolute value. This gives elementary uniqueness with access to all coefficients. The harder numerical test observes only one complex endpoint contrast.

Write $C_S(Y)=F'_S(iY)-F'_S(1+iY)$. Subtracting the ordinary zeta contrast cancels the entire common tail. The program certifies, for every $S\ne P$ and every allowed $Y$,
$$
|C_S(Y)-C_P(Y)|=
\left|\sum_{n=2}^{11}(w_S(n)-\log n)(1-1/n)e^{-iY\log n}\right|>1/30.
$$
Hence an observation within $1/60$ of the zeta contrast identifies $P$ uniquely by nearest contrast, by the triangle inequality. This assumes the comparison values are exact or the total error budget includes their errors. No separation between two wrong candidates is claimed.

The decoder iterates all masks before checking the winner by trial division. It detects exact coefficient equality by integer products. For each remaining mask it covers the full height interval by subdivision. For a complex sum enclosed in $[a,b]+i[c,d]$, its squared modulus is at least $\max(a,-b,0)^2+\max(c,-d,0)^2$. A leaf passes only when this exceeds the squared threshold. Both children of every split are checked. Reaching the depth limit without success raises an error.

### T4–T8 · Force matching at original addresses

The interval verifier below establishes $\operatorname{Re}\zeta'(X+iY)>2/5$ on the full family. Therefore $H_Y(X)=\operatorname{Re}\zeta(X+iY)$ obeys
$$
|H_Y(X)-H_Y(1-X)|\ge (2/5)|2X-1|.
$$
For any actual nontrivial zero in the band, reflection and conjugation give a zero at the reflected address on that same wire. Both signal readings vanish. Thus $X=1-X=1/2$ without an equal-reading admission rule. The derivative bound ensures simplicity. Along the center, the height derivative of the imaginary part equals $\operatorname{Re}\zeta'>2/5$, so there can be at most one zero in the band.

**Existence without a supplied zero.** For each height from 14.125 through 14.145 the real part is strictly negative at 0.49 and strictly positive at 0.51. There is exactly one real-signal root on that segment. It varies continuously with height by the slope bound and implicit function theorem. At the starting height the imaginary part is negative throughout the segment, and at the ending height it is positive throughout. Along the continuous root it therefore vanishes somewhere. The computation uses 16, 16, 8 and 8 subintervals respectively. The four certified absolute sign margins are at least 0.001679, 0.001829, 0.000832 and 0.001178.

### T9 · Test the alternatives at the zero

For every $S\ne P$ the second exhaustive test certifies
$$
\left|\sum_{n=2}^{11}\left(\frac{w_S(n)}{\log n}-1\right)n^{-1/2}e^{-iY\log n}\right|>1/100
$$
throughout the band. Substitution at the actual zero $\rho$ now gives $|F_S(\rho)|>1/100$, while $F_P(\rho)=0$. The centered input to this test is justified by the preceding proof. This result concerns sharing the original zero. It does not rule out different zeros of other candidates.

**Scope challenge.** On a wire with height between 12.31 and 12.32 the real signals at 1/4 and 3/4 coincide and are positive. The script encloses their difference with opposite signs at the two heights and checks positivity throughout. This defeats universal use of the real-signal separation rule. It gives no counterexample to RH.

## Reproduction

Run `python3 -I CM_RH_Dyad_01.py` with Python 3.10+ and assertions enabled. Only the standard library is used. The fixed constants and the proof bounds belong together. Changing the cutoff or band requires new bounds.

| Verification | Accepted leaves | Finest width |
|---|---:|---:|
| Endpoint contrast, 1,023 alternatives | 5,340 | 1/2,048 |
| Slope, full parameter coverage | 2,320 | 1/64 |
| Zero residual, 1,023 alternatives | 3,160 | 1/4,096 |

The minimum slope enclosure rounded down was 0.400036. The analytic deductions are written proofs conditional on the interval code being correct. This is a reproducible computer-assisted calculation awaiting independent review.

## Verification formula

Let $s=X+iY$, $P_j(s)=\prod_{r=0}^{j-1}(s+r)$, $P_0=1$. Use
$$
A(s)=N^{-s}\left(\frac{N}{s-1}+\frac12+
\sum_{k=1}^{4}\frac{B_{2k}P_{2k-1}(s)}{(2k)!N^{2k-1}}\right).
$$
Euler–Maclaurin applied to the tail starting at $N$ gives
$$
\zeta'(s)=-\sum_{n=2}^{11}w_n n^{-s}+A'(s)+R'(s),
\qquad
R(s)=-\frac{P_8(s)}{8!}\int_N^\infty B_8(\{u\})u^{-s-8}\,du .
$$
The finite sum begins at 2 because the derivative of 1 vanishes. The script differentiates the product by $P'_{j+1}=(s+j)P'_j+P_j$. The periodic Bernoulli function has absolute value at most $1/30$ by its absolutely convergent cosine expansion. Throughout $0\le X\le1$, $|Y|\le15$, the eight factors have respective upper bounds $M=(16,16,16,16,16,17,17,17)$. Thus $|P_8|\le\prod M_j$ and the product rule gives $|P'_8|\le(8/14)\prod M_j$, even if a factor vanishes. The integrable bound by a constant times $(1+\log u)u^{-8}$ justifies differentiation. Since $\log 12<5/2$,
$$
|R'(s)|\le \frac{\prod M_j}{30\cdot8!\cdot7\cdot12^7}
\left(\frac8{14}+\frac52+\frac17\right)<0.000054579.
$$

For the value signs use $1+\sum_{n=2}^{11}n^{-s}+A(s)+R(s)$ with $|R|\le\prod M_j/(30\cdot8!\cdot7\cdot12^7)$. The out-of-band test uses this value bound only.

The grid spacing is $10^{-24}$ with outward integer rounding. Logs use the odd atanh series through degree 53 with geometric tail after range reduction. The complex exponential is evaluated at 1/64 scale through degree 22, widened by $3/23!$ per component, then squared six times. Each trigonometric component is enclosed by its midpoint value widened by the phase half-width. Radial bounds use monotonicity.

## What remains for the reviewer

The finite generator class has a quantitative identification guarantee. Ordinary logarithms can still produce the same zeta signal directly. The slope proof alone cannot make primes necessary to placement. The construction does not identify one prime per zero or cover all heights. The circuit establishes neither the novelty of this finite test nor a resolution of the full moderation objection. Keep the paper unchanged pending independent reproduction, comparison with prior work and a decision on the intended scope.

[Original 1D construction](https://github.com/TRYX-Relay/TRYX-MATHIC/blob/ledger-rw/archive/riemann/local-closure/261030-v1/MATHIC.txt) · [Euler–Maclaurin](https://dlmf.nist.gov/25.11) · [Bernoulli expansion](https://dlmf.nist.gov/24.8) · [Reflection](https://dlmf.nist.gov/25.4)
