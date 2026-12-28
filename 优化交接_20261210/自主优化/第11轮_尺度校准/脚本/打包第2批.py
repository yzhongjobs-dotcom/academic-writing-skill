"""用另外 6 篇范文检验第二次修订的口径。用法（仓库根目录）：python 打包第2批.py <输出目录>
函数取自同目录 打包.py 的相同写法；稿件和对照范文都不给标题与期刊，key.json 不交给评审。"""
import json, os, random, re, sys

out = sys.argv[1]
BASE = '优化交接_20261210/'
text = open(BASE + '范文精读/摘要/原文摘要.md', encoding='utf-8').read()
CHAIN = {19: (34, 31, 16), 40: (12, 18, 43), 47: (38, 10, 16), 53: (58, 44, 3), 54: (43, 13, 42), 60: (45, 14, 16)}

def abstract(n):
    a = re.search(rf'^## {n}\. .*?\n\s*(.*?)(?=^## |\Z)', text, re.S | re.M).group(1)
    a = re.sub(r'\s+', ' ', a).strip()
    for x, y in (('SPbased', 'SP-based'), ('threedimensional', 'three-dimensional')):  # PDF 提取时丢失的连字符
        a = a.replace(x, y)
    return a

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)

key = {}
rule = open(BASE + '自主优化/第11轮_尺度校准/理由链口径_第二次修订.md', encoding='utf-8').read()
for j, seed in (('j1', 1111), ('j2', 1112)):
    order = list(CHAIN); random.Random(seed).shuffle(order)
    write(f'{out}/{j}/判断要求.md', rule)
    for k, n in enumerate(order, 1):
        key[f'{j}-{k}'] = n
        write(f'{out}/{j}/稿{k}/稿件.md', '# 稿件（摘要）\n\n' + abstract(n) + '\n')
        write(f'{out}/{j}/稿{k}/范文.md', '# 三篇范文的摘要原文\n\n' + ''.join(f'## 范文 {i}\n\n{abstract(r)}\n\n' for i, r in enumerate(CHAIN[n], 1)))
write(f'{out}/key.json', json.dumps(key, indent=1))
