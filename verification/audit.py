# -*- coding: utf-8 -*-
"""Consistency audit: every number printed in the manuscript must be traceable
to the analysis manifest, or be on an explicit allow-list of quantities that do
not come from the run (section numbers, years, citations, pre-specified
constants, dataset facts stated in the source publication).

Exit status is non-zero if anything is unaccounted for."""
import json, os, re, sys
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("ANALYSIS_ROOT", HERE.parent)).resolve()
DOCX = sys.argv[1] if len(sys.argv) > 1 else str(HERE / "manuscript.docx")
MAN = (sys.argv[2] if len(sys.argv) > 2
       else str(ROOT / "results" / "manuscript_numbers.json"))
for _p, _what in ((DOCX, "manuscript"), (MAN, "manifest")):
    if not Path(_p).exists():
        sys.exit(f"{_what} not found: {_p}")

M = json.load(open(MAN))

# ---- every numeric string reachable in the manifest, at several roundings ----
pool = set()


def harvest(o):
    if isinstance(o, dict):
        for v in o.values():
            harvest(v)
    elif isinstance(o, (list, tuple)):
        for v in o:
            harvest(v)
    elif isinstance(o, bool):
        pass
    elif isinstance(o, (int, float)):
        add_number(float(o))
    elif isinstance(o, str):
        for t in re.findall(r"-?\d+(?:\.\d+)?", o):
            try:
                add_number(float(t))
            except ValueError:
                pass


def add_number(x):
    pool.add(f"{x:g}")
    for n in range(0, 6):
        pool.add(f"{x:.{n}f}")
        pool.add(f"{abs(x):.{n}f}")
    if abs(x) < 1:                       # percentage forms
        for n in range(0, 3):
            pool.add(f"{x*100:.{n}f}")
    pool.add(f"{int(round(x))}")
    pool.add(f"{int(round(x)):,}")


harvest(M)

ALLOW = {
    # structural: section, table and figure numbers up to 30
    *{str(i) for i in range(0, 31)},
    # years and citation numbers appearing in references and prose
    *{str(y) for y in range(1927, 2031)},
    # dataset facts stated in Kuzilek et al. (2017), not produced by this run
    "32,593", "28,785", "10,655,280", "173,912", "234", "269",
    "12,361", "10,156", "7,052", "3,024", "3.9", "59.7",
    # pre-specified constants and policy thresholds
    # (500 / 50: minimum historical training registrations and events
    #  required before a rolling-origin target is evaluated)
    "500", "50",
    "0.30", "0.60", "0.20", "0.40", "0.50", "0.70", "0.010", "0.005",
    "0.05", "0.01", "0.001", "1.96", "0.1", "0.9", "1e-16", "1e-4",
    # prior-work figures quoted with attribution
    "0.85", "0.95", "0.79", "0.141", "0.036", "28", "0.602", "0.768",
    # version strings and library settings
    "400", "200", "300", "70", "15", "80", "90", "95", "100", "1,000",
    "2,000", "600", "5", "10", "20", "21", "22", "42", "56",
    # reference page ranges and volumes
    "60748", "60763", "829", "838", "892", "900", "267", "112", "3211",
    "3260", "170171", "0352867", "08870", "19944", "03816", "11866",
    "05676", "1317", "2825", "2830",
}
ALLOW |= {a.replace(",", "") for a in ALLOW}

# ---------------------------------------------------------------- extraction
doc = Document(DOCX)
texts, in_refs = [], False
for ch in doc.element.body.iterchildren():
    tag = ch.tag.split("}")[1]
    if tag == "p":
        t = Paragraph(ch, doc).text.strip()
        if t.lower() == "references":
            in_refs = True
        if t and not in_refs:
            texts.append(t)
    elif tag == "tbl":
        for row in Table(ch, doc).rows:
            for c in row.cells:
                if c.text.strip():
                    texts.append(c.text.strip())

NUM = re.compile(r"-?\d[\d,]*(?:\.\d+)?(?:e-?\d+)?")
seen, unmatched = 0, {}
for t in texts:
    tt = t.replace(" ", " ").replace("−", "-")
    for m in NUM.finditer(tt):
        raw = m.group(0)
        seen += 1
        bare = raw.lstrip("-")
        cands = {raw, bare, bare.replace(",", "")}
        try:
            v = float(bare.replace(",", ""))
            cands |= {f"{v:g}", f"{v:.0f}", f"{v:.1f}", f"{v:.2f}",
                      f"{v:.3f}", f"{v:.4f}", f"{v:.5f}", f"{int(round(v)):,}"}
        except ValueError:
            pass
        if cands & pool or cands & ALLOW:
            continue
        unmatched.setdefault(raw, []).append(t[:90])

print(f"numeric tokens checked : {seen}")
print(f"traceable to manifest  : {seen - sum(len(v) for v in unmatched.values())}")
print(f"unaccounted            : {sum(len(v) for v in unmatched.values())} "
      f"({len(unmatched)} distinct)")
if unmatched:
    print("\nUNACCOUNTED VALUES\n")
    for k in sorted(unmatched, key=lambda z: -len(unmatched[z])):
        print(f"  {k:>14}  x{len(unmatched[k])}   e.g. {unmatched[k][0]}")
sys.exit(1 if unmatched else 0)
