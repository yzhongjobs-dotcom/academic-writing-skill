"""把 D1–D4、X2 的原文摘要写成 打包对照.py 能读的格式。用法（仓库根目录）：python 准备原文.py <输出目录>"""
import os, re, sys
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
t = open('优化交接_20261210/自主优化/第12轮_尺度检验与复判/范文补充/摘要原文.md', encoding='utf-8').read()
for p in ('D1', 'D2', 'D3', 'D4', 'X2'):
    a = re.search(rf'^## {p}\. .*?\n\s*(.*?)(?=^## |\Z)', t, re.S | re.M).group(1).strip()
    open(f'{out}/{p}.md', 'w', encoding='utf-8').write('## Abstract\n\n' + a.replace('timerelated', 'time-related') + '\n')
