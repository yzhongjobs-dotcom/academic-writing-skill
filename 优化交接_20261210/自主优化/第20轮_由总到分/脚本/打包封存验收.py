"""封存验收打包。用法（仓库根目录）：python 打包封存验收.py <输出目录>。对应关系在 key.json，不交给评审。"""
import json, os, random, re, shutil, sys
A = '优化交接_20261210/自主优化/'; N = A + '第20轮_由总到分/'; S = N + '封存验收/'; Q = A + '第15轮_贡献评审说明/'; out = sys.argv[1]
EX = {'S13': ('G10', 'R13', 'L03'), 'S06': ('EXO', 'PHYS', 'POL'), 'S08': ('EXO', 'ITVIC', 'PHYS'), 'S09': ('ESO', 'R13', 'BBLF'), 'S10': ('ITVIC', 'BBLF', 'EXO')}
rd = lambda f: open(f, encoding='utf-8').read()
con = {k: v.strip() for k, v in re.findall(r'## (\w+)\n(.*?)(?=\n\n## |\Z)', rd(Q + '原文贡献列表.md'), re.S)}
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
ref = lambda t: re.sub(r'\[(\d+)\]', r'[Ref-\1]', t)
def body(p): return ref(re.split(r'## Contributions\s*\n', rd(f'{S}稿子/{p}.md'))[1].split('\n## ')[0].strip())
def orig(p): return ref(re.sub(r'^#.*\n', '', rd(f'{S}材料/{p}_原文.md')).strip())
intro = lambda p: rd(f'{S}材料/{p}_引言前文.md').strip()
rng = random.Random(77); key = {}; P = list(EX); rng.shuffle(P); side = [0, 1, 0, 1, rng.randint(0, 1)]; rng.shuffle(side)
for j in (1, 2):
    s = ''
    for n, (p, f) in enumerate(zip(P, side), 1):
        na = bool(f) ^ (j == 2); a, b = (body(p), orig(p)) if na else (orig(p), body(p)); key[f'原文比较 j{j}-{n}'] = [p, '稿=' + ('A' if na else 'B')]
        s += f'## 第 {n} 对\n\n**引言前文**\n\n{intro(p)}\n\n**A**\n\n{a}\n\n**B**\n\n{b}\n\n'
    w(f'{out}/比较/j{j}/稿件.md', s); shutil.copy(N + '中性说明.md', f'{out}/比较/j{j}')
    L = list(EX); rng.shuffle(L)
    for k, p in enumerate(L, 1):
        d = f'{out}/对齐/j{j}/稿{k}'; key[f'对齐 j{j}-{k}'] = p
        w(d + '/稿件.md', '# 稿件（贡献列表）\n\n' + body(p) + '\n'); w(d + '/材料.md', '# 引言前文\n\n' + intro(p) + '\n\n# 事实材料\n\n' + rd(f'{S}材料/{p}_材料.md'))
        w(d + '/范文.md', '# 三篇范文原文\n\n' + ''.join(f'## 范文 {i}\n\n{con[e]}\n\n' for i, e in enumerate(EX[p], 1)))
    shutil.copy(Q + '评审说明_贡献列表.md', f'{out}/对齐/j{j}/评审说明.md')
w(out + '/key.json', json.dumps(key, ensure_ascii=False, indent=1))
