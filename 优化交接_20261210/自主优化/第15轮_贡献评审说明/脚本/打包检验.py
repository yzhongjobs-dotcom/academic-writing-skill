"""第15轮区分力检验打包。用法（仓库根目录）：python 打包检验.py <输出目录>
贡献/<评审>、摘要/<评审>：每名评审 4 份，2 份原文、2 份改坏的，次序随机；中性/<j1|j2>：改坏的摘要与原文 6 对。对应关系写入 检验/key.json。"""
import json, os, random, re, shutil, sys
A = '优化交接_20261210/自主优化/'; R = A + '第15轮_贡献评审说明/'; out = sys.argv[1]; key = {}
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
con = {k: v.strip() for k, v in re.findall(r'## (\w+)\n(.*?)(?=\n\n## |\Z)', open(R + '原文贡献列表.md', encoding='utf-8').read(), re.S)}
t = open('优化交接_20261210/范文精读/摘要/原文摘要.md', encoding='utf-8').read()
FIX = {'forcetracking': 'force-tracking', 'Then,an': 'Then, an', 'sevenDoF': 'seven-DoF', 'threedimensional': 'three-dimensional',
       'repetitiveandnonrepetitivetasks:first,identifyandcompensatefor the interaction, second,': 'repetitive and nonrepetitive tasks: first, identify and compensate for the interaction, second,'}
def ab(n):
    s = re.sub(r'\s+', ' ', re.search(rf'^## {n}\. .*?\n\s*(.*?)(?=^## |\Z)', t, re.S | re.M).group(1)).strip()
    for a, b in FIX.items(): s = s.replace(a, b)
    return s
bad = lambda kind, k: open(f'{R}改坏/{kind}/{k}.md', encoding='utf-8').read().strip()
CR = {'R13': ('PHYS', 'EISP', 'NEFT'), 'G10': ('PHYS', 'L03', 'NEFT'), 'HEX': ('ESO', 'NEFT', 'EISP'), 'FVIC': ('MULTI', 'L03', 'NAAC'),
      'FTNN': ('NEFT', 'ESO', 'NAAC'), 'FTFL': ('NEFT', 'MULTI', 'ESO'), 'P03': ('L03', 'NAAC', 'MULTI'), 'ADC': ('NAAC', 'L03', 'ESO'),
      'ETANIC': ('L03', 'ESO', 'MULTI'), 'POL': ('EISP', 'PHYS', 'L03'), 'BBLF': ('NAAC', 'NEFT', 'ESO'), 'G07': ('MULTI', 'NAAC', 'NEFT')}
AR = {8: (4, 11, 26), 13: (12, 27, 2), 14: (43, 42, 57), 24: (39, 31, 42), 28: (16, 55, 33), 38: (15, 5, 43),
      3: (8, 11, 17), 10: (2, 36, 12), 16: (35, 33, 15), 20: (21, 50, 18), 34: (35, 50, 21), 45: (40, 12, 4)}
SETS = {'贡献': (['R13', 'G10', 'HEX', 'FVIC', 'FTNN', 'FTFL'], ['P03', 'ADC', 'ETANIC', 'POL', 'BBLF', 'G07']),
        '摘要': ([8, 13, 14, 24, 28, 38], [3, 10, 16, 20, 34, 45])}
for kind, (good, badl) in SETS.items():
    for j, seed in (('甲', 1501), ('乙', 1502)):
        r = random.Random(f'{seed}{kind}'); g, b = good[:], badl[:]; r.shuffle(g); r.shuffle(b)
        for i, name in enumerate('一二三'):
            batch = g[2*i:2*i+2] + b[2*i:2*i+2]; r.shuffle(batch)
            for k, n in enumerate(batch, 1):
                d = f'{out}/{kind}/{j}{name}/稿{k}'; key[f'{kind} {j}{name}-{k}'] = [n, '改坏' if n in badl else '原文']
                body = bad(kind, n) if n in badl else (con[n] if kind == '贡献' else ab(n))
                w(d + '/稿件.md', f'# 稿件（{"贡献列表" if kind == "贡献" else "摘要"}）\n\n{body}\n')
                ex = [con[m] for m in CR[n]] if kind == '贡献' else [ab(m) for m in AR[n]]
                w(d + '/范文.md', '# 三篇范文原文\n\n' + ''.join(f'## 范文 {x}\n\n{e}\n\n' for x, e in enumerate(ex, 1)))
                if kind == '贡献': shutil.copy(f'{R}材料/{n}.md', d + '/材料.md')
            d = f'{out}/{kind}/{j}{name}'
            if kind == '贡献': shutil.copy(R + '评审说明_贡献列表.md', d + '/评审说明.md')
            else:
                shutil.copy(A + '第12轮_尺度检验与复判/评审说明_第2次检验稿.md', d + '/评审说明.md')
                shutil.copy('优化交接_20261210/评审校准/设计理由_判断口径.md', d)
r = random.Random(1503); P = SETS['摘要'][1][:]; r.shuffle(P); side = [True, False] * 3; r.shuffle(side)
for j in ('j1', 'j2'):
    s = ''
    for n, (p, f) in enumerate(zip(P, side), 1):
        f = f if j == 'j1' else not f
        key[f'中性 {j}-{n}'] = [p, '原文=' + ('A' if f else 'B')]
        a, b = (ab(p), bad('摘要', p)) if f else (bad('摘要', p), ab(p))
        s += f'## 第 {n} 对\n\n**A**\n\n{re.sub(chr(8217), chr(39), a)}\n\n**B**\n\n{re.sub(chr(8217), chr(39), b)}\n\n'
    w(f'{out}/中性/{j}/稿件.md', s); shutil.copy(A + '第13轮_偏向检验与诊断/中性说明.md', f'{out}/中性/{j}')
json.dump(key, open(R + '检验/key.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
