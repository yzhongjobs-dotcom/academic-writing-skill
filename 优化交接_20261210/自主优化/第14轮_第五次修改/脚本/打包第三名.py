"""两名评审不一致的三对（D1、D2、D3 第1次）交第三名评审。用法（仓库根目录）：python 打包第三名.py <输出目录>"""
import json, os, random, re, shutil, sys
A = '优化交接_20261210/自主优化/'
def body(f):
    return re.sub(r'\s+', ' ', re.split(r'## Abstract\s*\n', open(f, encoding='utf-8').read())[1].split('\n## ')[0]).strip()
rng = random.Random(1403); key = {}; s = ''; out = sys.argv[1]
P = ['D1', 'D2', 'D3']; rng.shuffle(P)
for n, p in enumerate(P, 1):
    new = body(f'{A}第14轮_第五次修改/v13稿/第1次/{p}.md')
    old = body(f"{A}{'第8轮_摘要对齐' if p == 'D2' else '第9轮_理由链检验'}/稿子/第1次/{p}.md")
    first = rng.random() < .5
    key[f'第1次_j3-{n}'] = {'pair': p, 'target': 'A' if first else 'B'}
    a, b = (new, old) if first else (old, new)
    s += f'## 第 {n} 对\n\n**A**\n\n{a}\n\n**B**\n\n{b}\n\n'
os.makedirs(out); open(out + '/稿件.md', 'w', encoding='utf-8').write(s)
shutil.copy(A + '第13轮_偏向检验与诊断/中性说明.md', out)
json.dump(key, open(A + '第14轮_第五次修改/评审/key_第三名.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
