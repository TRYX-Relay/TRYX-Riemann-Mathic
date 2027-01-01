# Prime Crease · Lean reviewer package

Virgil Lee Gattenby · 31 December 2026 · V9 review revision

[Read the 31-page manuscript](EZPR_V9.pdf) · [Master MATHIC candidate](Prime_Crease_MATHIC_V9.md) · [Verification record](VERIFICATION.md)

## Run the checks

Keep this folder intact. From here, run the following command with Python 3.10 or later and Lake available on your path.

```sh
python3 -I check.py
```

The script compares the embedded programs with the source files, builds both Lean modules and runs the interval calculation. In a full checkout it also compares the manuscript files against the dated revision and both instruments against the repository copies. A standalone folder skips that comparison.

- **Formal checks** — Run `lake build` to load [November’s proof](PrimeCrease.lean) and [the V9 companion](EZPR_V9.lean) together through [EZPR.lean](EZPR.lean). [Lean 4.34.0-rc2](lean-toolchain) and the [Lake manifest](lake-manifest.json) pin the environment. Allow network access for initial dependency installation.
- **Interval checks** — Run `python3 -I CM_RH_Dyad_01.py` for the [standard-library verifier](CM_RH_Dyad_01.py) alone. Compare the output with [the derivation](CM_RH_Dyad_01.md) and pages 19–22. The V9 Lean declarations cover the product criterion and supporting implications. The analytic bounds also require the written arguments and interval calculation.
- **Manuscript** — Copy [the source](EZPR_V9.tex) and [figure file](EZPR_V9_Figures.pdf) into a separate directory and run `pdflatex -halt-on-error EZPR_V9.tex` twice.

## Explore the instruments

Open each index.html locally in a browser with its neighboring files intact. GitHub displays the source. These instruments are exploratory. The interval verifier above checks the V9 bounds.

| Instrument | What to inspect |
|---|---|
| [RE6B V3](tools/re6b/index.html) · [Guide](tools/re6b/README.md) | Phase history, reference instrument and JSON export |
| [Zeta sniffer](tools/zeta-sniffer/index.html) · [Guide](tools/zeta-sniffer/README.md) | Critical-line candidates and numerical residuals |

The finite comparison uses bases 2–11, a fixed tail and a known height in [14, 15]. Universal matching remains open. This package does not establish the Riemann hypothesis.

[November snapshot](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/tree/ead43c7bf06d5032e9779375bb83b6ace9969234) · [License and exclusions](LICENSE.md)
