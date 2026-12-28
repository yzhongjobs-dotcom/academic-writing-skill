"""Build blind A/B judging packages for two versions of drafts.

Usage (run from the repository root):
  python 优化交接_20261210/评审校准/打包对照.py NEW_DIR OLD_DIR OUT_DIR SEED MATERIAL_DIR PAPER [PAPER ...]

NEW_DIR / OLD_DIR hold drafts named <PAPER>.md with a "## Abstract" section
(for another part, pass --section "<heading>"). Each judge folder OUT_DIR/j1, j2 receives
评审说明.md, 稿件.md (pairs in random order, A/B swapped between judges) and the
material files. The answer key is written to OUT_DIR/key.json; never give it to a judge.
"""
import argparse, json, os, random, re, shutil

ap = argparse.ArgumentParser()
ap.add_argument('new'); ap.add_argument('old'); ap.add_argument('out')
ap.add_argument('seed', type=int); ap.add_argument('materials')
ap.add_argument('papers', nargs='+')
ap.add_argument('--section', default='Abstract')
ap.add_argument('--instructions', default='优化交接_20261210/评审校准/评审说明_v5_摘要取舍.md')
a = ap.parse_args()

def part(d, p):
    t = open(os.path.join(d, p + '.md'), encoding='utf-8').read()
    body = re.split(r'## ' + re.escape(a.section) + r'\s*\n', t)[1].split('\n## ')[0]
    return re.sub(r'\s+', ' ', body).strip()

random.seed(a.seed)
order = list(a.papers); random.shuffle(order)
key = {}
for j in (1, 2):
    d = os.path.join(a.out, f'j{j}'); os.makedirs(d, exist_ok=True)
    shutil.copy(a.instructions, os.path.join(d, '评审说明.md'))
    out = ''
    for n, p in enumerate(order, 1):
        new, old = part(a.new, p), part(a.old, p)
        first = (n % 2 == 1) == (j == 1)
        A, B = (new, old) if first else (old, new)
        key[f'j{j}-{n}'] = {'paper': p, 'new': 'A' if first else 'B'}
        out += f'## 第 {n} 对（事实材料：材料_{p}.md）\n\n**A**\n\n{A}\n\n**B**\n\n{B}\n\n'
        shutil.copy(os.path.join(a.materials, f'{p}_材料.md'), os.path.join(d, f'材料_{p}.md'))
    open(os.path.join(d, '稿件.md'), 'w', encoding='utf-8').write(out)
json.dump(key, open(os.path.join(a.out, 'key.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for p in a.papers:
    print(p, 'words new/old:', len(part(a.new, p).split()), len(part(a.old, p).split()))
