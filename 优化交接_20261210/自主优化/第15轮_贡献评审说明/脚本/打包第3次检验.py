"""贡献评审说明第 3 次检验打包。用法（仓库根目录）：python 打包第3次检验.py <输出目录>"""
import json, os, random, re, shutil, sys
R = '优化交接_20261210/自主优化/第15轮_贡献评审说明/'; out = sys.argv[1]; key = {}
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
con = {k: v.strip() for k, v in re.findall(r'## (\w+)\n(.*?)(?=\n\n## |\Z)', open(R + '原文贡献列表.md', encoding='utf-8').read(), re.S)}
EX = {'NEFT': ('FTNN', 'BBLF', 'ADC'), 'S07': ('G10', 'G07', 'R13'), 'DMP': ('G07', 'P03', 'G10'), 'AER': ('R13', 'P03', 'POL'),
      'G08': ('G10', 'ADC', 'FTFL'), 'MULTI': ('P03', 'G07', 'FTNN'), 'FING': ('P03', 'G10', 'R13'), 'TP': ('G07', 'R13', 'POL'),
      'COOP': ('BBLF', 'FTNN', 'G10'), 'ITVIC': ('G10', 'R13', 'G07'), 'DTW': ('G07', 'G10', 'P03'), 'EXO': ('ADC', 'FTFL', 'G07')}
good, bad = ['NEFT', 'S07', 'DMP', 'AER', 'G08', 'MULTI'], ['FING', 'TP', 'COOP', 'ITVIC', 'DTW', 'EXO']
for j, seed in (('甲', 1521), ('乙', 1522)):
    r = random.Random(seed); g, b = good[:], bad[:]; r.shuffle(g); r.shuffle(b)
    for i, name in enumerate('一二三'):
        batch = g[2*i:2*i+2] + b[2*i:2*i+2]; r.shuffle(batch); f = f'{out}/{j}{name}'
        for k, n in enumerate(batch, 1):
            d = f'{f}/稿{k}'; key[f'{j}{name}-{k}'] = [n, '改坏' if n in bad else '原文']
            body = open(f'{R}改坏/贡献_第3批/{n}.md', encoding='utf-8').read().strip() if n in bad else con[n]
            w(d + '/稿件.md', f'# 稿件（贡献列表）\n\n{body}\n')
            w(d + '/范文.md', '# 三篇范文原文\n\n' + ''.join(f'## 范文 {x}\n\n{con[e]}\n\n' for x, e in enumerate(EX[n], 1)))
            shutil.copy(f'{R}材料/{n}.md', d + '/材料.md')
        shutil.copy(R + '评审说明_贡献列表.md', f + '/评审说明.md')
os.makedirs(R + '检验/第三次', exist_ok=True)
json.dump(key, open(R + '检验/第三次/key.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
