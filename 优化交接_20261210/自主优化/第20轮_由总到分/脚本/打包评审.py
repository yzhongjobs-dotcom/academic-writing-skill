"""第20轮评审打包。用法（仓库根目录）：python 打包评审.py <输出目录>
比较/原版_<次>：7 对；对齐：计入的新版 9 份分两组；回应：计入的 9 份。X1、S04 和 X3 第1次只作参考。
引用编号统一写成 [Ref-n]。对应关系在 key.json，不交给评审。"""
import json, os, random, re, shutil, sys
A = '优化交接_20261210/自主优化/'; N = A + '第20轮_由总到分/'; Q = A + '第15轮_贡献评审说明/'; out = sys.argv[1]
SRC = {'新版': N + '稿子/新版', '原版': N + '稿子/原版'}
EX = {'S03': ('ESO', 'G08', 'R13'), 'X3': ('POL', 'NAAC', 'P03'), 'D3': ('POL', 'EXO', 'ITVIC'), 'X2': ('ESO', 'G08', 'BBLF'), 'S01': ('G10', 'POL', 'AER'), 'X1': (), 'S04': ()}
CNT = [('S03', 1), ('S03', 2), ('X3', 2), ('D3', 1), ('D3', 2), ('X2', 1), ('X2', 2), ('S01', 1), ('S01', 2)]
rd = lambda f: open(f, encoding='utf-8').read()
con = {k: v.strip() for k, v in re.findall(r'## (\w+)\n(.*?)(?=\n\n## |\Z)', rd(Q + '原文贡献列表.md'), re.S)}
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
def body(v, r, p):
    t = re.split(r'## Contributions\s*\n', rd(f'{SRC[v]}/第{r}次/{p}.md'))[1].split('\n## ')[0].strip()
    return re.sub(r'\[(\d+)\]', r'[Ref-\1]', t)
mat = lambda p: rd(f'{N}材料/{p}_材料.md')
intro = lambda p: rd(f'{N}引言前文/{p}.md').strip()
rng = random.Random(2020); key = {}
sets = {f'原版_第{r}次': [(p, r, '原版') for p in EX] for r in (1, 2)}
for name, P in sets.items():
    P = P[:]; rng.shuffle(P); side = [i % 2 for i in range(len(P))]; rng.shuffle(side)
    for j in (1, 2):
        s = ''
        for n, ((p, r, o), f) in enumerate(zip(P, side), 1):
            new_a = bool(f) ^ (j == 2); a, b = ('新版', o) if new_a else (o, '新版'); key[f'比较 {name}_j{j}-{n}'] = [p, r, '新版=' + ('A' if new_a else 'B')]
            s += f'## 第 {n} 对\n\n**引言前文**\n\n{intro(p)}\n\n**A**\n\n{body(a, r, p)}\n\n**B**\n\n{body(b, r, p)}\n\n'
        w(f'{out}/比较/{name}_j{j}/稿件.md', s); shutil.copy(N + '中性说明.md', f'{out}/比较/{name}_j{j}')
for j in (1, 2):
    for name, o in (('甲', 0), ('乙', 1)):
        L = CNT[o::2]; rng.shuffle(L)
        for k, (p, r) in enumerate(L, 1):
            d = f'{out}/对齐/{name}_j{j}/稿{k}'; key[f'对齐 {name}_j{j}-{k}'] = [p, r]
            w(d + '/稿件.md', '# 稿件（贡献列表）\n\n' + body('新版', r, p) + '\n')
            w(d + '/材料.md', '# 引言前文\n\n' + intro(p) + '\n\n# 事实材料\n\n' + mat(p))
            w(d + '/范文.md', '# 三篇范文原文\n\n' + ''.join(f'## 范文 {i}\n\n{con[e]}\n\n' for i, e in enumerate(EX[p], 1)))
        shutil.copy(Q + '评审说明_贡献列表.md', f'{out}/对齐/{name}_j{j}/评审说明.md')
need = re.sub(r'## (S04|X1 不足).*?(?=\n## (?:X3|D3)|\Z)', '', rd(N + '要回应的不足.md'), flags=re.S)
s = '# 核对贡献列表是否逐项回应引言提出的不足\n\n' + need + '\n\n'
for p in ('S03', 'X3', 'D3', 'X2', 'S01'):
    s += f'# {p}\n\n## 引言前文\n\n{intro(p)}\n\n' + ''.join(f'## {p} 稿 {r}\n\n{body("新版", r, p)}\n\n' for r in (1, 2) if (p, r) in CNT)
for j in (1, 2): w(f'{out}/回应/j{j}/材料与稿件.md', s)
w(out + '/key.json', json.dumps(key, ensure_ascii=False, indent=1))

wc = lambda t: sum(len(x.split()) for x in re.findall(r'^(?:\d+[.)]|\(?\d+\)|[-*])\s*(.*(?:\n(?!\s*\n|\d+[.)]).*)*)', t, re.M))
import statistics
for v in SRC: L = {(p, r): wc(body(v, r, p)) for p in EX for r in (1, 2)}; print(v, '全部', statistics.median(L.values()), '计入', statistics.median(L[c] for c in CNT), L)
