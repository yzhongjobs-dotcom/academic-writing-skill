"""Check that every English quotation in cases/<ID>.md occurs in text/<ID>.txt (whitespace, hyphenation and quote marks normalised)."""
import re, sys, glob
def norm(s, keep=False): s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"').replace("\ufb01", "fi").replace("\ufb02", "fl").replace("\u2013","-").replace("\u2014","-"); s = re.sub(r"-\s*\n\s*", "-" if keep else "", s); s = re.sub(r"=== PDF PAGE \d+ ===", " ", s); return re.sub(r"\s+", " ", s).strip().lower()
for f in sorted(glob.glob("cases/*.md")) if len(sys.argv) < 2 else ["cases/%s.md" % a for a in sys.argv[1:]]:
    i = f.split("/")[-1].split("\\")[-1][:-3]; raw = open("text/%s.txt" % i, encoding="utf-8").read(); t = norm(raw); t2 = norm(raw, True)
    Q = [q for q in re.findall(r'["“`]([A-Z][^"”`]{25,}?)["”`]', open(f, encoding="utf-8").read())]
    bad = [q for q in Q if "[符号]" not in q and not q.strip().startswith(("III-","IV-","V-")) and all(norm(q).rstrip(".") not in x for x in (t, t2))]
    print(i, "quotes", len(Q), "not found", len(bad)); [print("   ", b[:120]) for b in bad[:8]]
