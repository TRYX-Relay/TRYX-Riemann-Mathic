# Euler-Zeno in Prime Relatives (EZPR) with Prime Crease

**Virgil Lee Gattenby** · [ORCID](https://orcid.org/0009-0005-3096-1798) · V9 review revision · 31 December 2026

**[Complete Lean reviewer package](lean/README.md)** · [RE6B](lean/tools/re6b/index.html) · [Zeta sniffer](lean/tools/zeta-sniffer/index.html) · [Build and test results](lean/VERIFICATION.md)

From the repository root, run `python3 -I lean/check.py` to compare copies, build both Lean modules and run the interval verifier.

**[Read the 31-page manuscript](revisions/2026-12-31-v9/EZPR_V9.pdf)** · [Master MATHIC V9 candidate](revisions/2026-12-31-v9/Prime_Crease_MATHIC_V9.md) · [Source and reproduction guide](revisions/2026-12-31-v9/README.md) · [Earlier editions](#earlier-editions)

## What can two endpoint readings tell us?

I put a reader at each end of the unit interval. At a known height, each reader measures a complex derivative. I keep only the difference between their readings. Can I still tell which integers contributed?

V9 tests all 1,024 subsets of the integers 2 through 11. Every base follows the same rule for counting its powers among the divisors of each integer. The analytic tail stays fixed. For example, adding 4 to the primes changes the coefficients at 4 and 8. The test asks whether other changes can cancel that difference.

**For every height from 14 through 15**, the prime set {2, 3, 5, 7, 11} reproduces the zeta derivative difference. Every other selection misses it by more than 1/30 in modulus. This identifies the prime set within the specified family. The separate argument for midpoint placement also works with ordinary logarithms. Neither argument proves the Riemann hypothesis.

## Where to challenge the argument

The first 18 questions and eight disproof tests remain in Section P. Four new questions follow Q18.

| Page | Question | What to check |
|---|---|---|
| 19 | Q19 · Must the readings match? | A slope greater than 2/5 distinguishes reflected positions on each wire in the band. |
| 20 | Q20 · Which bases contributed? | Compare the prime selection with all 1,023 alternatives after subtracting the endpoint readings. |
| 21 | Q21 · Which selections share the same zero? | At the unique zeta zero in the band, every rival function has modulus greater than 1/100. |
| 21 | Q22 · Where does the method fail? | Distinct positions give equal, nonzero real readings at a height between 12.31 and 12.32. Increasing the cutoff also limits the possible margin. |
| 22 | How are the bounds checked? | Inspect the interval subdivisions, sign tests and analytic remainder. |

## Run the V9 checks

**Opening a file in GitHub shows its contents. To execute the checks, download the source files or use a local clone.** From the repository root, run the [Python circuit](revisions/2026-12-31-v9/CM_RH_Dyad_01.py) with Python 3.10 or later. It uses only the standard library.

```sh
cd revisions/2026-12-31-v9
python3 -I CM_RH_Dyad_01.py
```

Compare your output with the [derivation](revisions/2026-12-31-v9/CM_RH_Dyad_01.md) and the transcript in the master MATHIC. The expected counts are 5,340 accepted subintervals for the contrast, 2,320 boxes for the slope and 3,160 subintervals for the residual. An unresolved interval stops the run.

From the same directory, check the [Lean companion](revisions/2026-12-31-v9/EZPR_V9.lean) with Lean 4.34.0-rc2.

```sh
lean -DwarningAsError=true EZPR_V9.lean
```

Lean checks the exact ten-base product criterion and four supporting implications. The analytic bounds rely on the Python interval calculation and the written proofs. The [locked V8.1 record](mathic/LOCK.json) remains unchanged.

To rebuild the paper, keep the [LaTeX source](revisions/2026-12-31-v9/EZPR_V9.tex) and [figures](revisions/2026-12-31-v9/EZPR_V9_Figures.pdf) together in a separate folder and run pdfLaTeX twice. The [V9 guide](revisions/2026-12-31-v9/README.md) gives the exact commands.

## Earlier editions

- **7 November 2026** · [Publication snapshot](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/tree/ead43c7bf06d5032e9779375bb83b6ace9969234) · [27-page paper](paper/PAPER.pdf) · [Lean V8](lean/PrimeCrease.lean) · [Verification record](LEAN_VERIFICATION_CURRENT.md)
- **6 November 2026** · [Paper history](lineage/paper-2026-11-06/) · [Lean V5 source](references/historical/06_PrimeCrease.lean.txt) · [Verification record](references/historical/04_LEAN_VERIFICATION.md) · [MATHIC V8.1](mathic/MATHIC.md)

The files and publication receipts below belong to the November edition.

| Component | Open |
|---|---|
| Riemann paper | [27-page PDF](paper/PAPER.pdf) · [Word](paper/PAPER.docx) · [Text](paper/PAPER.txt) |
| Riemann MATHIC | [18-page reader PDF](mathic/MATHIC_READER.pdf) · [Reader text](mathic/MATHIC_READER.txt) · [Edition note](mathic/README.md) |
| README and reading map | [Reader guide](READERS_GUIDE.md) |
| RE6B | [Included V3](tools/re6b/index.html) · [Version notes](tools/re6b/README.md) |
| Zeta sniffer | [Included local sniffer](tools/zeta-sniffer/index.html) · [Instructions](tools/zeta-sniffer/README.md) |

### Run the November instruments

Download the [complete publication ZIP](RIEMANN_PUBLICATION_20261107.zip), extract it and keep the folders together. Open each instrument’s index.html locally in a modern browser. Keep its JavaScript files beside it. No hosted instrument is required or promised.

The [reader guide](READERS_GUIDE.md) maps the paper to the MATHIC and definitions. The November paper includes internal definition links, return routes, a corrected contents page and current Section Q instructions. The [dated evidence note](ERRATA_AND_CURRENT_STATUS.md) explains what changed. PDF links to included files work from the extracted folders, subject to the reader's external-file security settings. GitHub's PDF preview may not follow these local routes.

The November formal project has one proof file, [PrimeCrease.lean](lean/PrimeCrease.lean), and [saved successful verification](LEAN_VERIFICATION_CURRENT.md). The December [combined build](lean/VERIFICATION.md) checked it alongside V9. The [contour replay](evidence/contour/README.md) includes its certificate, arithmetic implementation, exact geometry verifier and saved 128-disk replay.

### November results

The proved closure concerns admitted prime records under their stated matching and common-frame conditions, and the signed critical-line readout. Full original-zero recovery retains d = Re ρ − ½. Universal critical-line placement remains open. Written Theorems 4–6 retain their stated formalization status. The bounded contour replay uses the retained implementation and reviewed analytic enclosure bounds; no independent new enclosure implementation is claimed. Numerical sniffer candidates are not certified zero counts.

### November citation and records

This dated publication successor preserves the original locked paper under [lineage](lineage/paper-2026-11-06/) and the [original 17-page MATHIC](mathic/MATHIC.pdf), its [source](mathic/MATHIC.md) and lock. The MATHIC reader copy changes reference annotations and adds a dated page 18; its first 17 pages retain the original content streams. This is not a new theorem lock.

Canonical repository · [TRYX-Relay/TRYX-Riemann-Mathic](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic). Use [CITATION.cff](CITATION.cff), [repair status](REPAIR_STATUS.json), [file hashes](FILE_HASHES.json) and the [publication receipt](PUBLICATION_RECEIPT.json). The archive records private repository URLs for provenance. Selected reading copies are [included](references/README.md).

## License

The [existing CC BY-NC 4.0 content license](LICENSE.md) accompanies the author-owned paper and MATHIC expressive content. Code, Lean proof source and third-party material retain the license notice's exclusions and any applicable existing licenses. This publication creates no broader software license.
