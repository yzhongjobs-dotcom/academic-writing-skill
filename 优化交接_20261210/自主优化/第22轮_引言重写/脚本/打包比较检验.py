"""引言中性比较说明的区分力检验：原文对改坏稿，两名评审互换 A、B。用法（仓库根目录）：python 打包比较检验.py <输出目录>。key.json 不交给评审。"""
import json, os, random, re, shutil, sys
O = '优化交接_20261210/自主优化/第21轮_引言现状/'; out = sys.argv[1]
strip = lambda f: re.sub(r'\A(#[^\n]*\n+)+', '', open(f, encoding='utf-8').read().strip()).strip()
rng = random.Random(2222); P = ['HG', 'FIT', 'NB', 'IMP', 'RLI', 'MOD']; side = [0, 1] * 3; rng.shuffle(P); rng.shuffle(side); key = {}
for j in (1, 2):
    s = ''; F = f'{out}/j{j}'; os.makedirs(F, exist_ok=True)
    for n, (p, f) in enumerate(zip(P, side), 1):
        oa = bool(f) ^ (j == 2); o, b = strip(f'{O}检验/材料/{p}_原文.md'), strip(f'{O}检验/改坏/{p}_改坏.md')
        key[f'j{j}-{n}'] = [p, '原文=' + ('A' if oa else 'B')]
        s += f'# 第 {n} 对\n\n## A\n\n{o if oa else b}\n\n## B\n\n{b if oa else o}\n\n'
    open(F + '/稿件.md', 'w', encoding='utf-8').write(s); shutil.copy(O + '中性说明_引言.md', F + '/中性说明.md')
open(out + '/key.json', 'w', encoding='utf-8').write(json.dumps(key, ensure_ascii=False, indent=1))
