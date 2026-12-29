"""第18轮评审打包（旧版沿用第17轮的稿子；对齐每组混入一份第17轮长稿作对照）。用法（仓库根目录）：python 打包评审.py <输出目录>
比较/<次>_j1|j2：5 对，A、B 互换；对齐/<组>_j1|j2：新版 10 份分两组。对应关系在 key.json，不交给评审。"""
import json, os, random, re, shutil, sys
A = '优化交接_20261210/自主优化/'; R = A + '第18轮_篇幅偏向与收紧/'; R17 = A + '第17轮_贡献再重写/'; Q = A + '第15轮_贡献评审说明/'; out = sys.argv[1]
con = {k: v.strip() for k, v in re.findall(r'## (\w+)\n(.*?)(?=\n\n## |\Z)', open(Q + '原文贡献列表.md', encoding='utf-8').read(), re.S)}
EX = {'D1': ('POL', 'ITVIC', 'G08'), 'X2': ('ESO', 'G08', 'BBLF'), 'S01': ('G10', 'POL', 'AER'), 'S07': ('G07', 'G08', 'P03'), 'D3': ('POL', 'EXO', 'ITVIC')}
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
def body(v, r, p):
    t = open(f"{R17 if v != '新版' else R}稿子/{'新版' if v == '长稿' else v}/第{r}次/{p}.md", encoding='utf-8').read()
    return re.split(r'## Contributions\s*\n', t)[1].split('\n## ')[0].strip()
def mat(p):
    f = f'{A}第3轮_摘要/材料/{p}_材料.md'
    return open(f if os.path.exists(f) else f'{A}第14轮_第五次修改/封存验收/材料/{p}_材料.md', encoding='utf-8').read()
def intro(p): return open(f'{R17}引言前文/{p}.md', encoding='utf-8').read().strip()
rng = random.Random(1821); key = {}
for r in (1, 2):
    P = list(EX); rng.shuffle(P); side = [i % 2 == r % 2 for i in range(5)]; rng.shuffle(side)
    for j in ('j1', 'j2'):
        s = ''
        for n, (p, f) in enumerate(zip(P, side), 1):
            f = f if j == 'j1' else not f; key[f'比较 第{r}次_{j}-{n}'] = [p, 'A' if f else 'B']
            a, b = (body('新版', r, p), body('旧版', r, p)) if f else (body('旧版', r, p), body('新版', r, p))
            s += f'## 第 {n} 对\n\n**引言前文**\n\n{intro(p)}\n\n**A**\n\n{a}\n\n**B**\n\n{b}\n\n'
        w(f'{out}/比较/第{r}次_{j}/稿件.md', s); shutil.copy(R + '中性说明.md', f'{out}/比较/第{r}次_{j}')
items = [(p, r) for p in EX for r in (1, 2)]
for j in ('j1', 'j2'):
    g = {'甲': [(p, 1 if i % 2 else 2) for i, p in enumerate(EX)], '乙': [(p, 2 if i % 2 else 1) for i, p in enumerate(EX)]}
    for name, L in g.items():
        L = [(p, r, '新版') for p, r in L] + [{'甲': ('S01', 2, '长稿'), '乙': ('D1', 1, '长稿')}[name]]; rng.shuffle(L)
        for k, (p, r, v) in enumerate(L, 1):
            d = f'{out}/对齐/{name}_{j}/稿{k}'; key[f'对齐 {name}_{j}-{k}'] = [p, r, v]
            w(d + '/稿件.md', '# 稿件（贡献列表）\n\n' + body(v, r, p) + '\n')
            w(d + '/材料.md', '# 引言前文\n\n' + intro(p) + '\n\n# 事实材料\n\n' + mat(p))
            w(d + '/范文.md', '# 三篇范文原文\n\n' + ''.join(f'## 范文 {i}\n\n{con[e]}\n\n' for i, e in enumerate(EX[p], 1)))
        shutil.copy(Q + '评审说明_贡献列表.md', f'{out}/对齐/{name}_{j}/评审说明.md')
w(f'{out}/key.json', json.dumps(key, ensure_ascii=False, indent=1))
