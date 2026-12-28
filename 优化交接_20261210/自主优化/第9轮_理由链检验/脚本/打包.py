"""把每份稿子、事实材料和 3 篇范文原文放进各自的评审文件夹（两名评审各一份），并附上“设计的理由链”附加判断。
用法（仓库根目录）：python 打包.py <稿子目录，含 第1次、第2次> <输出目录> [论文 ...]（不写论文则全部打包）"""
import os, re, shutil, sys

src, out, *papers = sys.argv[1:]
BASE = '优化交接_20261210/'
EX = {'D1': (16, 34, 15), 'D2': (18, 43, 40), 'D3': (31, 16, 7), 'D4': (34, 43, 59), 'X2': (10, 3, 16)}
text = open(BASE + '范文精读/摘要/原文摘要.md', encoding='utf-8').read()

def exemplar(n):
    return re.search(rf'^## {n}\. (.*?)\n\s*(.*?)(?=^## |\Z)', text, re.S | re.M).groups()

for run in ('1', '2'):
    for p in papers or EX:
        nums = EX[p]
        draft = open(f'{src}/第{run}次/{p}.md', encoding='utf-8').read()
        body = re.split(r'## Abstract\s*\n', draft)[1].split('\n## ')[0].strip()
        for j in ('j1', 'j2'):
            d = f'{out}/{p}_{run}_{j}'
            os.makedirs(d, exist_ok=True)
            shutil.copy(BASE + '评审校准/评审说明_范文对齐.md', f'{d}/评审说明.md')
            shutil.copy(BASE + '自主优化/第9轮_理由链检验/附加判断_设计的理由链.md', f'{d}/附加判断.md')
            shutil.copy(BASE + f'自主优化/第3轮_摘要/材料/{p}_材料.md', f'{d}/材料.md')
            open(f'{d}/稿件.md', 'w', encoding='utf-8').write('# 稿件（摘要）\n\n' + body + '\n')
            with open(f'{d}/范文.md', 'w', encoding='utf-8') as f:
                f.write('# 三篇范文的摘要原文\n\n')
                for k, n in enumerate(nums, 1):
                    title, abstract = exemplar(n)
                    f.write(f'## 范文 {k}：{title}\n\n{abstract.strip()}\n\n')
