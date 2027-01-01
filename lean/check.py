"""Run from a repository checkout or a standalone copy of lean/."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
REV = HERE.parent / "revisions" / "2026-12-31-v9"
FILES = ("EZPR_V9.pdf", "EZPR_V9.tex", "EZPR_V9_Figures.pdf", "EZPR_V9.lean",
         "CM_RH_Dyad_01.py", "CM_RH_Dyad_01.md", "Prime_Crease_MATHIC_V9.md")


def verify_files():
    for name in (*FILES, "tools/re6b/index.html", "tools/re6b/app.js",
                 "tools/re6b/phase.js", "tools/re6b/3E6B_REFERENCE.html",
                 "tools/re6b/3E6B_RESPONSIVE.html", "tools/zeta-sniffer/index.html", "tools/zeta-sniffer/engine.js"):
        if not (HERE / name).is_file():
            raise SystemExit(f"Missing reviewer file: {name}")
    ref = HERE / "tools" / "re6b"
    responsive = (ref / "3E6B_RESPONSIVE.html").read_bytes()
    before, marker, rest = responsive.partition(b'<style id="mobile-layout">')
    _, end, after = rest.partition(b"</style>\n")
    if not marker or not end or before + after != (ref / "3E6B_REFERENCE.html").read_bytes():
        raise SystemExit("3E6B editions differ beyond the responsive stylesheet")
    tex = (HERE / "EZPR_V9.tex").read_text(encoding="utf-8")
    for label, name in [("PYTHON", "CM_RH_Dyad_01.py"), ("LEAN", "EZPR_V9.lean")]:
        start, end = f"% BEGIN {label}\n", f"% END {label}"
        if tex.count(start) != 1 or tex.count(end) != 1:
            raise SystemExit(f"Missing or duplicate {label} block")
        if tex.split(start)[1].split(end)[0] != (HERE / name).read_text(encoding="utf-8"):
            raise SystemExit(f"Embedded copy differs: {name}")
    if not REV.is_dir():
        print("Standalone folder. Repository mirror comparison skipped.", flush=True)
        return
    pairs = [(REV / n, HERE / n) for n in FILES]
    tools = HERE.parent / "tools"
    for root, other in ((tools, HERE / "tools"), (HERE / "tools", tools)):
        pairs.extend((p, other / p.relative_to(root)) for p in root.rglob("*") if p.is_file())
    for a, b in pairs:
        if not b.is_file() or a.read_bytes() != b.read_bytes():
            raise SystemExit(f"Missing or different reviewer copy: {b}")
    print("V9 files and tool copies match.", flush=True)


if __name__ == "__main__":
    verify_files()
    subprocess.run(["lake", "build"], cwd=HERE, check=True)
    subprocess.run([sys.executable, "-I", "CM_RH_Dyad_01.py"], cwd=HERE, check=True)
