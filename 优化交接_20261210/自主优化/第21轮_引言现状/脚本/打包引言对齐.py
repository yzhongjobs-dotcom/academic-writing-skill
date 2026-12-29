"""引言稿件逐层对齐打包。用法（仓库根目录）：python 打包引言对齐.py <输出目录>。key.json 不交给评审。"""
import json, os, random, re, shutil, sys
R = '优化交接_20261210/自主优化/第21轮_引言现状/'; out = sys.argv[1]
rd = lambda f: open(f, encoding='utf-8').read()
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
strip = lambda t: re.sub(r'\A(#[^\n]*\n+)+', '', t.strip()).strip()
def body(r, p):
    t = re.split(r'## Introduction\s*\n', rd(f'{R}稿子/第{r}次/{p}.md'))[1].split('\n## ')[0].strip()
    return re.sub(r'\[(\d+)\]', r'[Ref-\1]', t)
ex = '# 三篇范文的引言\n\n' + ''.join(f'## 范文 {i}\n\n{strip(rd(f"{R}检验/材料/{e}_原文.md"))}\n\n' for i, e in enumerate(('P05', 'G10', 'L03'), 1))
rng = random.Random(88); key = {}; P = ['D3', 'X2', 'S01', 'S09']
for j in (1, 2):
    for g in (0, 1):
        L = [(p, 1 + (i + g) % 2) for i, p in enumerate(P)]; rng.shuffle(L); F = f'{out}/j{j}{"甲乙"[g]}'
        for k, (p, r) in enumerate(L, 1):
            key[f'j{j}{"甲乙"[g]}-{k}'] = [p, r]
            w(f'{F}/稿{k}/稿件.md', '# 引言\n\n' + body(r, p) + '\n')
            w(f'{F}/稿{k}/材料.md', '# 事实材料\n\n' + strip(rd(f'{R}材料/{p}_事实材料.md')) + '\n\n# 文献材料\n\n' + strip(rd(f'{R}材料/{p}_文献材料.md')) + '\n')
        w(F + '/范文.md', ex); shutil.copy(R + '评审说明_引言.md', F + '/评审说明.md')
w(out + '/key.json', json.dumps(key, ensure_ascii=False, indent=1))
