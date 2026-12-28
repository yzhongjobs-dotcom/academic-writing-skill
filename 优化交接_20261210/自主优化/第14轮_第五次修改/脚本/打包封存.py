"""封存验收打包。用法（仓库根目录）：python 打包封存.py <输出目录>"""
import json, os, random, re, shutil, sys
A = '优化交接_20261210/自主优化/'; R = A + '第14轮_第五次修改/封存验收/'; out = sys.argv[1]
EX = {'S01': (57, 14, 43), 'S07': (33, 16, 14), 'S03': (16, 10, 3), 'S04': (34, 46, 50), 'S05': (34, 43, 16)}
FIX = {'forcetracking': 'force-tracking'}
refs = open('优化交接_20261210/范文精读/摘要/原文摘要.md', encoding='utf-8').read()
orig = dict(re.findall(r'## (S\d+)\n(.*?)\n(?=\n## |\Z)', open(R + '原文摘要.md', encoding='utf-8').read(), re.S))
rng = random.Random(1410); key = {}
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
def draft(p):
    return re.sub(r'\s+', ' ', re.split(r'## Abstract\s*\n', open(f'{R}稿子/{p}.md', encoding='utf-8').read())[1].split('\n## ')[0]).strip()
def ref(n):
    s = re.search(rf'^## {n}\. .*?\n\s*(.*?)(?=^## |\Z)', refs, re.S | re.M).group(1).strip()
    for a, b in FIX.items(): s = s.replace(a, b)
    return s
P = list(EX); rng.shuffle(P); side = [i % 2 == 0 for i in range(5)]; rng.shuffle(side)
for j in ('j1', 'j2'):
    s = ''
    for n, (p, f) in enumerate(zip(P, side), 1):
        f = f if j == 'j1' else not f
        key[f'{j}-{n}'] = {'pair': p, 'target': 'A' if f else 'B'}
        a, b = (draft(p), orig[p]) if f else (orig[p], draft(p))
        s += f'## 第 {n} 对\n\n**A**\n\n{a}\n\n**B**\n\n{b}\n\n'
    w(f'{out}/比较/{j}/稿件.md', s); shutil.copy(A + '第13轮_偏向检验与诊断/中性说明.md', f'{out}/比较/{j}')
    for p in EX:
        d = f'{out}/七层/{j}/{p}'
        w(d + '/稿件.md', '# 稿件（摘要）\n\n' + draft(p) + '\n'); shutil.copy(f'{R}材料/{p}_材料.md', d + '/材料.md')
        w(d + '/范文.md', '# 三篇范文的摘要原文\n\n' + ''.join(f'## 范文 {i}\n\n{ref(n)}\n\n' for i, n in enumerate(EX[p], 1)))
    shutil.copy(A + '第12轮_尺度检验与复判/评审说明_第2次检验稿.md', f'{out}/七层/{j}/评审说明.md')
    shutil.copy('优化交接_20261210/评审校准/设计理由_判断口径.md', f'{out}/七层/{j}')
json.dump(key, open(R + '评审/key.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
