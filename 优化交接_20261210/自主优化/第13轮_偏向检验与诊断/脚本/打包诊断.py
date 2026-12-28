"""用七层修订稿（诊断用）打包第 9 轮 D1、D3、X2 的 v9 稿各两份。用法（仓库根目录）：python 打包诊断.py <输出目录>"""
import os, re, shutil, sys

out = sys.argv[1]
BASE = '优化交接_20261210/'
AUTO = BASE + '自主优化/'
EX = {'D1': (16, 34, 15), 'D3': (31, 16, 7), 'X2': (10, 3, 16)}
text = open(BASE + '范文精读/摘要/原文摘要.md', encoding='utf-8').read()
for run in ('1', '2'):
    for j in ('甲', '乙'):
        d = f'{out}/{j}{run}'
        order = ['D1', 'D3', 'X2'] if j == '甲' else ['X2', 'D3', 'D1']
        os.makedirs(d, exist_ok=True)
        shutil.copy(AUTO + '第12轮_尺度检验与复判/评审说明_第2次检验稿.md', f'{d}/评审说明.md')
        shutil.copy(BASE + '评审校准/设计理由_判断口径.md', d)
        for p in order:
            e = f'{d}/{p}'
            os.makedirs(e, exist_ok=True)
            draft = open(AUTO + f'第9轮_理由链检验/稿子/第{run}次/{p}.md', encoding='utf-8').read()
            body = re.split(r'## Abstract\s*\n', draft)[1].split('\n## ')[0].strip()
            open(f'{e}/稿件.md', 'w', encoding='utf-8').write('# 稿件（摘要）\n\n' + body + '\n')
            shutil.copy(AUTO + f'第3轮_摘要/材料/{p}_材料.md', f'{e}/材料.md')
            refs = [re.search(rf'^## {n}\. .*?\n\s*(.*?)(?=^## |\Z)', text, re.S | re.M).group(1).strip() for n in EX[p]]
            open(f'{e}/范文.md', 'w', encoding='utf-8').write('# 三篇范文的摘要原文\n\n' + ''.join(f'## 范文 {i}\n\n{a}\n\n' for i, a in enumerate(refs, 1)))
