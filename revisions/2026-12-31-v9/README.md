# Euler-Zeno in Prime Relatives · V9 review revision

Virgil Lee Gattenby · 31 December 2026

[Read the paper](EZPR_V9.pdf) · [Read the master MATHIC](Prime_Crease_MATHIC_V9.md) · [Return to the November edition](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/tree/ead43c7bf06d5032e9779375bb83b6ace9969234)

[Complete Lean package](../../lean/README.md) · [RE6B](../../lean/tools/re6b/index.html) · [Zeta sniffer](../../lean/tools/zeta-sniffer/index.html) · [Cite V9](CITATION.cff)

The 32-page revision gives the contents and version history separate pages (2 and 32). The original paper’s sections A–Q, eight figures and dated references are retained. The abstract and cross-references point to four new questions in Section P.

| Page | Question | Result |
|---|---|---|
| 19 | Q19 · Matching | Strict increase forces matching at the original zeta zero on the stated band. |
| 20 | Q20 · Recovery | The prime subset is separated from all 1,023 rival subsets by more than 1/30 in the complex derivative contrast. |
| 21 | Q21 · Same zero | Each rival function has modulus greater than 1/100 at that zero. |
| 21 | Q22 · Limits | A real-signal collision outside the band and a cutoff-dependent upper bound limit extrapolation. |
| 22 | Reproduction | Interval calculations and recorded coverage. |

The generator comparison fixes the tail, the divisor-power rule, the cutoff of 11 and a known height in [14, 15]. Ordinary logarithms also give the reference weights. This test recovers a set of bases collectively. It does not identify individual primes with zeros or prove the Riemann hypothesis.

## Reproduce the revision

Download the files into one folder. Use the raw download option on GitHub. Run the following commands from that folder.

```sh
python3 -I CM_RH_Dyad_01.py
lean -DwarningAsError=true EZPR_V9.lean
pdflatex -halt-on-error EZPR_V9.tex
pdflatex -halt-on-error EZPR_V9.tex
```

- [Python verifier](CM_RH_Dyad_01.py) and [derivation](CM_RH_Dyad_01.md). Use Python 3.10 or later with assertions enabled. The expected leaf counts are 5,340 for the contrast, 2,320 for the slope and 3,160 for the residual.
- [Lean companion](EZPR_V9.lean). Lean 4.34.0-rc2 with Std checks five declarations including the finite product criterion. The analytic inequalities rely on the interval program and written arguments. The [joint build](../../lean/VERIFICATION.md) also loads the November module.
- [LaTeX source](EZPR_V9.tex) and [eight figures](EZPR_V9_Figures.pdf). Preserve both filenames. The source also includes copies of both verification programs after the typeset article. Build in a separate working folder to preserve the distributed PDF.
- [V8.1 lock](../../mathic/LOCK.json) and [contour replay](../../evidence/contour/README.md). The historical 290 controls remain a reported count. The current replay checked all 128 contour enclosures.

The [repository license](../../LICENSE.md) and its exclusions remain unchanged. This is a research review copy.
