# Verification record · 31 December 2026

The V9 review package passed the checks below. The November records retain their original dates and scope.

| Check | Observed result |
|---|---|
| [Joint build](EZPR.lean) | Lake completed 3,733 jobs including cached results. Both modules loaded together. |
| [Interval verifier](CM_RH_Dyad_01.py) | The surviving set was {2, 3, 5, 7, 11}. Contrast, slope and residual checks used 5,340, 2,320 and 3,160 leaves respectively. All 1,023 rivals were excluded in the specified comparison. |
| Out-of-band control | At heights 12.31 and 12.32 the real contrast has opposite signs. Both readings remain positive throughout the bracket. |
| [Manuscript](EZPR_V9.pdf) | The 32-page pdfLaTeX build has a dedicated contents page, separate V9 and V8 tables on page 31 and version history on page 32. The embedded programs are unchanged. |
| [Copy checks](check.py) | Both programs match their embedded TeX copies. All seven dated files and both instrument directories match their reviewer copies. |
| Local Chromium | RE6B recorded four history entries and exported JSON. Its reference opened. The sniffer found three candidates between heights 0 and 30 and exported JSON. |

## Reproduction limits

Git TLS errors prevented a clean network installation. The build used Lean 4.34.0-rc2 with local copies of the pinned dependencies, a temporary path manifest and cached mathlib artifacts. Lake warned about the dependency source change. The published Git manifest remains unchanged.

The build checks formal statements in the two Lean modules. The numerical tests and browser runs have separate scopes. Neither the bounded exclusion nor the critical-line search establishes universal matching.

[Return to the reviewer guide](README.md)
