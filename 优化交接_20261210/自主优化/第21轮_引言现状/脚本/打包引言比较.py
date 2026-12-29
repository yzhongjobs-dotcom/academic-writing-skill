"""引言稿件与原文匿名比较打包。用法（仓库根目录）：python 打包引言比较.py <输出目录>。key.json 不交给评审。
每名评审 4 对，每篇论文只出现一次；j1、j2 看同样的稿子，A、B 互换。"""
import json, os, random, re, shutil, sys
R = '优化交接_20261210/自主优化/第21轮_引言现状/'; out = sys.argv[1]
rd = lambda f: open(f, encoding='utf-8').read()
def body(r, p):
    t = re.split(r'## Introduction\s*\n', rd(f'{R}稿子/第{r}次/{p}.md'))[1].split('\n## ')[0].strip()
    return re.sub(r'\[(\d+)\]', r'[Ref-\1]', t)
orig = lambda p: re.sub(r'\A(#[^\n]*\n+)+', '', rd(f'{R}材料/{p}_原文.md').strip()).strip()
rng = random.Random(121); key = {}; P = ['D3', 'X2', 'S01', 'S09']
for g in (0, 1):
    L = [(p, 1 + (i + g) % 2) for i, p in enumerate(P)]; side = [0, 1, 0, 1]
    rng.shuffle(L); rng.shuffle(side)
    for j in (1, 2):
        s = ''; F = f'{out}/j{j}{"甲乙"[g]}'; os.makedirs(F, exist_ok=True)
        for n, ((p, r), f) in enumerate(zip(L, side), 1):
            na = bool(f) ^ (j == 2); a, b = (body(r, p), orig(p)) if na else (orig(p), body(r, p))
            key[f'j{j}{"甲乙"[g]}-{n}'] = [p, r, '稿=' + 'BA'[na]]
            s += f'# 第 {n} 对\n\n## A\n\n{a}\n\n## B\n\n{b}\n\n'
        open(F + '/稿件.md', 'w', encoding='utf-8').write(s); shutil.copy(R + '中性说明_引言.md', F + '/中性说明.md')
open(out + '/key.json', 'w', encoding='utf-8').write(json.dumps(key, ensure_ascii=False, indent=1))
