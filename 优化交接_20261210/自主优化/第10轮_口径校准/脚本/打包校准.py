"""把 6 篇范文摘要当作稿件，按同一口径判理由链。两名评审各一个文件夹，篇目顺序不同。
用法（仓库根目录）：python 打包校准.py <输出目录>；对应关系写入 <输出目录>/key.json，不交给评审。"""
import json, os, re, sys

out = sys.argv[1]
BASE = '优化交接_20261210/'
text = open(BASE + '范文精读/摘要/原文摘要.md', encoding='utf-8').read()
REF = {'D1': (16, 34, 15), 'D3': (31, 16, 7), 'X2': (10, 3, 16)}  # 与判 D1、D3、X2 时相同
PAPERS = {33: 'D1', 50: 'D1', 5: 'D3', 23: 'D3', 11: 'X2', 30: 'X2'}
ORDER = {'j1': [5, 50, 11, 33, 30, 23], 'j2': [30, 23, 33, 5, 50, 11]}

def paper(n):
    t, a = re.search(rf'^## {n}\. (.*?)\n\s*(.*?)(?=^## |\Z)', text, re.S | re.M).groups()
    return t, re.sub(r'\s+', ' ', a).strip()

rule = open(BASE + '自主优化/第9轮_理由链检验/附加判断_设计的理由链.md', encoding='utf-8').read()
old = '先完成《评审说明》要求的七层对齐并写出全部结果，再做这一项。这一项单独记录，不回头改动七层的判定。'
assert old in rule
rule = rule.replace(old, '本次只做这一项。稿件没有附事实材料，只凭文字判断。').replace('（接在七层结果之后）', '')
key = {}
for j, order in ORDER.items():
    for k, n in enumerate(order, 1):
        d = f'{out}/{j}/稿{k}'
        os.makedirs(d, exist_ok=True)
        key[f'{j}-{k}'] = n
        open(f'{d}/稿件.md', 'w', encoding='utf-8').write('# 稿件（摘要）\n\n' + paper(n)[1] + '\n')
        with open(f'{d}/范文.md', 'w', encoding='utf-8') as f:
            f.write('# 三篇范文的摘要原文\n\n')
            for i, r in enumerate(REF[PAPERS[n]], 1):
                f.write('## 范文 {}：{}\n\n{}\n\n'.format(i, *paper(r)))
    open(f'{out}/{j}/判断要求.md', 'w', encoding='utf-8').write(rule)
    open(f'{out}/{j}/评审说明.md', 'w', encoding='utf-8').write(open(BASE + '评审校准/评审说明_范文对齐.md', encoding='utf-8').read())
json.dump(key, open(f'{out}/key.json', 'w'), indent=1)
