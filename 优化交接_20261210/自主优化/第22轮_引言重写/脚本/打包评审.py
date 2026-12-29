"""第22轮新旧比较与逐层对齐打包。用法（仓库根目录）：python 打包评审.py <输出目录> [种子]（第1稿 2227，第2稿 2229）。key.json 不交给评审。
每名评审 4 篇（对），每篇论文只出现一次；比较中 j1、j2 看同样的稿子，A、B 互换。"""
import json, os, random, re, shutil, statistics, sys
A = '优化交接_20261210/自主优化/'; R = A + '第22轮_引言重写/'; O = A + '第21轮_引言现状/'; out = sys.argv[1]
rd = lambda f: open(f, encoding='utf-8').read()
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
strip = lambda t: re.sub(r'\A(#[^\n]*\n+)+', '', t.strip()).strip()
def body(v, r, p):
    t = re.split(r'## Introduction\s*\n', rd(f'{R}稿子/{v}/第{r}次/{p}.md'))[1].split('\n## ')[0].strip()
    return re.sub(r'\[(\d+)\]', r'[Ref-\1]', t)
P = ['D3', 'S01', 'S03', 'S07']; rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 2227); key = {}
for v in ('旧版', '新版'):
    n = {f'{p}{r}': len(body(v, r, p).split()) for p in P for r in (1, 2)}; print(v, n, '中位数', statistics.median(n.values()))
ex = '# 三篇范文的引言\n\n' + ''.join(f'## 范文 {i}\n\n{strip(rd(f"{O}检验/材料/{e}_原文.md"))}\n\n' for i, e in enumerate(('P05', 'G10', 'L03'), 1))
for g in (0, 1):
    L = [(p, 1 + (i + g) % 2) for i, p in enumerate(P)]; side = [0, 1, 0, 1]; rng.shuffle(L); rng.shuffle(side)
    for j in (1, 2):
        s = ''; F = f'{out}/比较/j{j}{"甲乙"[g]}'; os.makedirs(F, exist_ok=True)
        for n, ((p, r), f) in enumerate(zip(L, side), 1):
            na = bool(f) ^ (j == 2); a, b = [body(v, r, p) for v in (('新版', '旧版') if na else ('旧版', '新版'))]
            key[f'比较 j{j}{"甲乙"[g]}-{n}'] = [p, r, '新=' + 'BA'[na]]; s += f'# 第 {n} 对\n\n## A\n\n{a}\n\n## B\n\n{b}\n\n'
        w(F + '/稿件.md', s); shutil.copy(O + '中性说明_引言.md', F + '/中性说明.md')
        M = L[:]; rng.shuffle(M); F = f'{out}/对齐/j{j}{"甲乙"[g]}'
        for k, (p, r) in enumerate(M, 1):
            key[f'对齐 j{j}{"甲乙"[g]}-{k}'] = [p, r]; w(f'{F}/稿{k}/稿件.md', '# 引言\n\n' + body('新版', r, p) + '\n')
            w(f'{F}/稿{k}/材料.md', '# 事实材料\n\n' + strip(rd(f'{R}材料/{p}_事实材料.md')) + '\n\n# 文献材料\n\n' + strip(rd(f'{R}材料/{p}_文献材料.md')) + '\n')
        w(F + '/范文.md', ex); shutil.copy(O + '评审说明_引言.md', F + '/评审说明.md')
w(out + '/key.json', json.dumps(key, ensure_ascii=False, indent=1))
