"""贡献评审说明第 2 次检验打包。用法（仓库根目录）：python 打包第2次检验.py <输出目录>"""
import json, os, random, re, shutil, sys
R = '优化交接_20261210/自主优化/第15轮_贡献评审说明/'; out = sys.argv[1]; key = {}
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
con = {k: v.strip() for k, v in re.findall(r'## (\w+)\n(.*?)(?=\n\n## |\Z)', open(R + '原文贡献列表.md', encoding='utf-8').read(), re.S)}
EX = {'X1': ('R13', 'G10', 'FTNN'), 'X2': ('FTFL', 'G10', 'BBLF'), 'S03': ('NEFT', 'FTFL', 'G10'), 'S05': ('G10', 'FTNN', 'POL'),
      'D3': ('P03', 'MULTI', 'G07'), 'NAAC': ('G07', 'ADC', 'FTNN'), 'S01': ('R13', 'POL', 'P03'), 'ESO': ('NEFT', 'FTNN', 'BBLF'),
      'PHYS': ('R13', 'POL', 'NEFT'), 'L03': ('P03', 'MULTI', 'ADC'), 'EISP': ('R13', 'G10', 'POL'), 'X3': ('ADC', 'MULTI', 'G07')}
good, bad = ['X1', 'X2', 'S03', 'S05', 'D3', 'NAAC'], ['S01', 'ESO', 'PHYS', 'L03', 'EISP', 'X3']
for j, seed in (('甲', 1511), ('乙', 1512)):
    r = random.Random(seed); g, b = good[:], bad[:]; r.shuffle(g); r.shuffle(b)
    for i, name in enumerate('一二三'):
        batch = g[2*i:2*i+2] + b[2*i:2*i+2]; r.shuffle(batch); f = f'{out}/{j}{name}'
        for k, n in enumerate(batch, 1):
            d = f'{f}/稿{k}'; key[f'{j}{name}-{k}'] = [n, '改坏' if n in bad else '原文']
            body = open(f'{R}改坏/贡献_第2批/{n}.md', encoding='utf-8').read().strip() if n in bad else con[n]
            w(d + '/稿件.md', f'# 稿件（贡献列表）\n\n{body}\n')
            w(d + '/范文.md', '# 三篇范文原文\n\n' + ''.join(f'## 范文 {x}\n\n{con[e]}\n\n' for x, e in enumerate(EX[n], 1)))
            shutil.copy(f'{R}材料/{n}.md', d + '/材料.md')
        shutil.copy(R + '评审说明_贡献列表.md', f + '/评审说明.md')
os.makedirs(R + '检验/第二次', exist_ok=True)
json.dump(key, open(R + '检验/第二次/key.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
