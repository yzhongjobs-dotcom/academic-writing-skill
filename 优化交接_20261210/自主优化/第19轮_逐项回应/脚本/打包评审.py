"""第19轮评审打包。用法（仓库根目录）：python 打包评审.py <输出目录>
比较/原版_<次>：5 对；比较/上版：D1、X2 对第18轮 4 对；对齐：新版 10 份分两组；回应：S07、S01、D3 共 6 份。
引用编号统一写成 [Ref-n]。对应关系在 key.json，不交给评审。"""
import json, os, random, re, shutil, sys
A = '优化交接_20261210/自主优化/'; N = A + '第19轮_逐项回应/'; Q = A + '第15轮_贡献评审说明/'; out = sys.argv[1]
SRC = {'新版': N + '稿子/新版', '原版': A + '第17轮_贡献再重写/稿子/旧版', '上版': A + '第18轮_篇幅偏向与收紧/稿子/新版'}
EX = {'D1': ('POL', 'ITVIC', 'G08'), 'X2': ('ESO', 'G08', 'BBLF'), 'S01': ('G10', 'POL', 'AER'), 'S07': ('G07', 'G08', 'P03'), 'D3': ('POL', 'EXO', 'ITVIC')}
rd = lambda f: open(f, encoding='utf-8').read()
con = {k: v.strip() for k, v in re.findall(r'## (\w+)\n(.*?)(?=\n\n## |\Z)', rd(Q + '原文贡献列表.md'), re.S)}
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
def body(v, r, p):
    t = re.split(r'## Contributions\s*\n', rd(f'{SRC[v]}/第{r}次/{p}.md'))[1].split('\n## ')[0].strip()
    return re.sub(r'\[(\d+)\]', r'[Ref-\1]', t)
def mat(p):
    f = f'{A}第3轮_摘要/材料/{p}_材料.md'
    return rd(f if os.path.exists(f) else f'{A}第14轮_第五次修改/封存验收/材料/{p}_材料.md')
intro = lambda p: rd(f'{A}第17轮_贡献再重写/引言前文/{p}.md').strip()
rng = random.Random(1921); key = {}
sets = {f'原版_第{r}次': [(p, r, '原版') for p in EX] for r in (1, 2)}
sets['上版'] = [(p, r, '上版') for p in ('D1', 'X2') for r in (1, 2)]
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
        L = [(p, 1 + (i + o) % 2) for i, p in enumerate(EX)]; rng.shuffle(L)
        for k, (p, r) in enumerate(L, 1):
            d = f'{out}/对齐/{name}_j{j}/稿{k}'; key[f'对齐 {name}_j{j}-{k}'] = [p, r]
            w(d + '/稿件.md', '# 稿件（贡献列表）\n\n' + body('新版', r, p) + '\n')
            w(d + '/材料.md', '# 引言前文\n\n' + intro(p) + '\n\n# 事实材料\n\n' + mat(p))
            w(d + '/范文.md', '# 三篇范文原文\n\n' + ''.join(f'## 范文 {i}\n\n{con[e]}\n\n' for i, e in enumerate(EX[p], 1)))
        shutil.copy(Q + '评审说明_贡献列表.md', f'{out}/对齐/{name}_j{j}/评审说明.md')
need = rd(N + '要回应的不足.md')
s = '# 核对贡献列表是否逐项回应引言提出的不足\n\n' + need + '\n\n'
for p in ('S07', 'S01', 'D3'):
    s += f'# {p}\n\n## 引言前文\n\n{intro(p)}\n\n' + ''.join(f'## {p} 稿 {r}\n\n{body("新版", r, p)}\n\n' for r in (1, 2))
for j in (1, 2): w(f'{out}/回应/j{j}/材料与稿件.md', s)
w(out + '/key.json', json.dumps(key, ensure_ascii=False, indent=1))
