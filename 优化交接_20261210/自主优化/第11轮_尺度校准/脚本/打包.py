"""把范文摘要匿名打包成评审稿。用法（仓库根目录）：python 打包.py <输出目录>
<输出目录>/chain/j1|j2：检验修订口径，每名评审 6 篇，顺序不同；<输出目录>/align/稿N_j1|j2：七层对齐，每篇每名评审一个文件夹。
稿件和对照范文都不给标题与期刊；对应关系在 key.json，不交给评审。"""
import json, os, random, re, sys

out = sys.argv[1]
BASE = '优化交接_20261210/'
text = open(BASE + '范文精读/摘要/原文摘要.md', encoding='utf-8').read()
CHAIN = {6: (38, 4, 26), 39: (31, 1, 24), 46: (34, 12, 13), 49: (34, 3, 16), 51: (31, 1, 7), 57: (44, 14, 45)}
ALIGN = {22: (15, 16, 18), 27: (12, 13, 26), 32: (34, 19, 31), 35: (16, 34, 15), 41: (2, 10, 43), 52: (44, 14, 58)}
FIX = {'standardimpedancecontrollerareadjustedinreal-timebyaneural': 'standard impedance controller are adjusted in real-time by a neural',
       'datadriven': 'data-driven', 'springdamper': 'spring-damper'}  # PDF 提取时丢失的空格与连字符

def abstract(n):
    a = re.search(rf'^## {n}\. .*?\n\s*(.*?)(?=^## |\Z)', text, re.S | re.M).group(1)
    a = re.sub(r'\s+', ' ', a).strip()
    for x, y in FIX.items():
        a = a.replace(x, y)
    return a

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)

def package(d, n, refs):
    write(f'{d}/稿件.md', '# 稿件（摘要）\n\n' + abstract(n) + '\n')
    write(f'{d}/范文.md', '# 三篇范文的摘要原文\n\n' + ''.join(f'## 范文 {i}\n\n{abstract(r)}\n\n' for i, r in enumerate(refs, 1)))

key = {'chain': {}, 'align': {}}
rule = open(BASE + '自主优化/第10轮_口径校准/理由链口径_修订稿.md', encoding='utf-8').read()
rule = rule.replace('（修订稿，待负责人决定）', '')
rule = re.sub(r'（第[\d、]+篇）', '', rule)
rule = re.sub(r'（第\d+篇 ', '（', rule)
rule = re.sub(r'；第\d+篇 ', '；', rule)
for j, seed in (('j1', 1101), ('j2', 1102)):
    order = list(CHAIN); random.Random(seed).shuffle(order)
    write(f'{out}/chain/{j}/判断要求.md', rule)
    for k, n in enumerate(order, 1):
        key['chain'][f'{j}-{k}'] = n
        package(f'{out}/chain/{j}/稿{k}', n, CHAIN[n])
order = list(ALIGN); random.Random(1103).shuffle(order)
guide = open(BASE + '评审校准/评审说明_范文对齐.md', encoding='utf-8').read()
for k, n in enumerate(order, 1):
    key['align'][f'稿{k}'] = n
    for j in ('j1', 'j2'):
        package(f'{out}/align/稿{k}_{j}', n, ALIGN[n])
        write(f'{out}/align/稿{k}_{j}/评审说明.md', guide)
write(f'{out}/key.json', json.dumps(key, ensure_ascii=False, indent=1))
