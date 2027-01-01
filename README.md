# Euler-Zeno in Prime Relatives with Prime Crease

Virgil Lee Gattenby · Palomar Lean package · 31 December 2026

[Read V9, 32 pages](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/blob/7c3e9711c7e64c3e87b59754a9a6cc286b86bbe2/revisions/2026-12-31-v9/EZPR_V9.pdf) · [V9 Lean companion](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/blob/7c3e9711c7e64c3e87b59754a9a6cc286b86bbe2/revisions/2026-12-31-v9/EZPR_V9.lean) · [Circuit MATHIC](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/blob/7c3e9711c7e64c3e87b59754a9a6cc286b86bbe2/revisions/2026-12-31-v9/Prime_Crease_MATHIC_V9.md) · [Python verification](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/blob/7c3e9711c7e64c3e87b59754a9a6cc286b86bbe2/revisions/2026-12-31-v9/CM_RH_Dyad_01.py)

## What Lean checks

The [comparison list](lean/comparator.json) contains five new statements in `EZPR.V9` and 35 retained statements from the December 7 package.

| V9 declaration | Conclusion and scope |
|---|---|
| `exact_generator_test` | The ten product equations at indices 2 through 11 hold exactly when the enabled bases are 2, 3, 5, 7 and 11. |
| `match_of_separation` | Equal signals identify the same input if distinct inputs give distinct signals. |
| `center` | Equal reflected integer readings imply twice the reading equals the span. |
| `nearest` | A triangle bound and strict margin imply the correct candidate is closer. |
| `stable` | Two signed inequalities and bounded errors imply a bound on the doubled offset. |

The analytic estimates in P1–P3 and the numerical enclosures require separate review. These statements do not establish the Riemann hypothesis.

## Reproduce the Lean build

```sh
cd lean
lake build PrimeCrease TryxChallenge
```

[PrimeCrease.lean](lean/PrimeCrease.lean) contains the proofs. [TryxChallenge.lean](lean/TryxChallenge.lean) deliberately leaves the corresponding proofs as placeholders for Comparator. See [formalization metadata](lean/formalization.yaml) for assumptions and coverage. The Palomar workflow runs the comparison separately.

## Historical edition and December 7 submission

The links and counts below describe the earlier edition. The two Lean modules on this branch now include the five additions listed above.

Virgil Lee Gattenby · Publication successor · 7 November 2026

A paper, MATHIC and reproducible research packet for admitted prime-record closure, exact signed critical-line readout and bounded contour evidence. Universal Riemann-hypothesis placement remains open.

| Component | Open |
|---|---|
| Riemann paper | [27-page PDF](paper/PAPER.pdf) · [Word](paper/PAPER.docx) · [Text](paper/PAPER.txt) |
| Riemann MATHIC | [18-page reader PDF](mathic/MATHIC_READER.pdf) · [Reader text](mathic/MATHIC_READER.txt) · [Edition note](mathic/README.md) |
| README and reading map | [Reader guide](READERS_GUIDE.md) |
| RE6B | [Included V3](tools/re6b/index.html) · [Version notes](tools/re6b/README.md) |
| Zeta sniffer | [Included local sniffer](tools/zeta-sniffer/index.html) · [Instructions](tools/zeta-sniffer/README.md) |

## Read and reproduce

Download the [complete publication ZIP](RIEMANN_PUBLICATION_20261107.zip), extract it and keep the folders together. Open the instrument HTML files in a modern browser; GitHub's file viewer displays their source. No hosted instrument is required or promised.

The [reader guide](READERS_GUIDE.md) maps the paper to the MATHIC and definitions. The paper now includes internal definition links, return routes, a corrected contents page and current Section Q instructions. The [dated evidence note](ERRATA_AND_CURRENT_STATUS.md) explains what changed. PDF links to included files work from the extracted folders, subject to the reader's external-file security settings. GitHub's PDF preview may not follow these local routes.

The formal project has one proof file, [PrimeCrease.lean](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/blob/3b368421ca72d697d7add9c54f8c95b765626709/lean/PrimeCrease.lean), and [saved successful verification](LEAN_VERIFICATION_CURRENT.md). The source and pinned environment match that verification; Lean was not rerun for publication. The [contour replay](evidence/contour/README.md) includes its certificate, arithmetic implementation, exact geometry verifier and saved 128-disk replay.

## Mathematical scope

The proved closure concerns admitted prime records under their stated matching and common-frame conditions, and the signed critical-line readout. Full original-zero recovery retains d = Re ρ − ½. Universal critical-line placement remains open. Written Theorems 4–6 retain their stated formalization status. The bounded contour replay uses the retained implementation and reviewed analytic enclosure bounds; no independent new enclosure implementation is claimed. Numerical sniffer candidates are not certified zero counts.

## Edition and citation

This dated publication successor preserves the original locked paper under [lineage](lineage/paper-2026-11-06/) and the [original 17-page MATHIC](mathic/MATHIC.pdf), its [source](mathic/MATHIC.md) and lock. The MATHIC reader copy changes reference annotations and adds a dated page 18; its first 17 pages retain the original content streams. This is not a new theorem lock.

Canonical repository: [TRYX-Relay/TRYX-Riemann-Mathic](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic). Use [CITATION.cff](CITATION.cff), [repair status](REPAIR_STATUS.json), [file hashes](FILE_HASHES.json) and the [publication receipt](PUBLICATION_RECEIPT.json). Historical private-repository URLs are provenance; the selected reading copies are [included](references/README.md).

## Palomar submission snapshot — 7 December 2026

The selected project is `lean/`, with `TryxChallenge.lean` as the statement module and `PrimeCrease.lean` as the proof module. `lean/comparator.json` selects 35 declarations. Both Lean files use the module system. The pinned toolchain is Lean 4.35.0-rc2; the committed manifest fixes dependencies. `LEAN_VERIFICATION_CURRENT.md` records the historical November 6 environment, not this submission environment. The prepared base commit passed the [November 24 repository verification](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/actions/runs/45318002802), including Comparator and NanoDa. The full current Palomar workflow runs separately for this snapshot.

Structured source, automation, scope and review information is in [formalization.yaml](https://github.com/TRYX-Relay/TRYX-Riemann-Mathic/blob/3b368421ca72d697d7add9c54f8c95b765626709/lean/formalization.yaml). The submission concerns the precise selected statements, not an assertion that the entire paper or the Riemann Hypothesis has been proved. Run `cd lean && lake build PrimeCrease` for the ordinary build; the pinned Palomar workflow supplies the full mechanical preflight.

## License

The complete CC BY-NC 4.0 text is in [LICENSE.md](LICENSE.md). [Scope and attribution](RIGHTS_AND_ATTRIBUTION.md) preserves the existing content license and exclusions and records the author-approved extension to the two Riemann Lean files, Comparator configuration, and submission metadata/documentation. Third-party dependencies retain their own licenses.
