"""Extract the experiment (and simulation) sections of each paper: from the first heading that names experiments/simulations/results to the conclusion."""
import sys, re, json, pymupdf
from pathlib import Path
L = json.load(open("papers.json", encoding="utf-8")); out = Path("text"); rep = []
H = re.compile(r"\n\s*(?:[IVX]+\.|\d+\.?)\s*([A-Za-z \-–,:&/]{0,40}(?:EXPERIMENT|SIMULATION|RESULT|EVALUATION|VALIDATION|CASE STUD)[A-Za-z \-–,:&/]{0,40})\s*\n", re.I)
C = re.compile(r"\n\s*(?:[IVX]+\.|\d+\.?)\s*(CONCLUSIONS?|CONCLUDING REMARKS|DISCUSSION AND CONCLUSION|CONCLUSION AND FUTURE WORK)\b", re.I)
for p in L:
    d = pymupdf.open(p["pdf"]); t = "".join("\n=== PDF PAGE %d ===\n" % (i + 1) + pg.get_text() for i, pg in enumerate(d))
    t = re.sub(r"Authorized licensed use limited to:.*?Restrictions apply\.", "", t)
    m = H.search(t); c = C.search(t, m.end() if m else 0)
    s = t[m.start(): c.start() + 3000 if c else len(t)] if m else ""
    (out / (p["id"] + ".txt")).write_text(s, encoding="utf-8"); rep.append((p["id"], m.group(1).strip() if m else None, len(s), d.page_count))
for r in rep: print(*r, sep=" | ")
