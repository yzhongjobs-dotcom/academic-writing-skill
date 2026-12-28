"""查根因：两版第1次稿子分别与论文原文比较（X2、S01、S05、S07；D1 原文没有单列的列表）。
甲组看 原文对旧版(X2、S05)、原文对新版(S01、S07)，乙组相反；每组两名评审，A、B 互换。"""
import json, os, random, re, shutil, sys
A = '优化交接_20261210/自主优化/'; R = A + '第16轮_贡献重写/'; out = sys.argv[1]
con = {k: v.strip() for k, v in re.findall(r'## (\w+)\n(.*?)(?=\n\n## |\Z)', open(A + '第15轮_贡献评审说明/原文贡献列表.md', encoding='utf-8').read(), re.S)}
def body(v, p):
    return re.split(r'## Contributions\s*\n', open(f'{R}稿子/{v}/第1次/{p}.md', encoding='utf-8').read())[1].split('\n## ')[0].strip()
G = {'甲': [('X2', '旧版'), ('S01', '新版'), ('S05', '旧版'), ('S07', '新版')], '乙': [('X2', '新版'), ('S01', '旧版'), ('S05', '新版'), ('S07', '旧版')]}
rng = random.Random(1612); key = {}
for g, L in G.items():
    side = [0, 0, 1, 1]; rng.shuffle(side)
    for j in (1, 2):
        s = ''
        for n, ((p, v), f) in enumerate(zip(L, side), 1):
            f = f ^ (j == 2); a, b = (con[p], body(v, p)) if f else (body(v, p), con[p])
            key[f'{g}_j{j}-{n}'] = [p, v, '原文=' + ('A' if f else 'B')]
            s += f'## 第 {n} 对\n\n**引言前文**\n\n{open(f"{R}引言前文/{p}.md", encoding="utf-8").read().strip()}\n\n**A**\n\n{a}\n\n**B**\n\n{b}\n\n'
        d = f'{out}/{g}_j{j}'; os.makedirs(d, exist_ok=True)
        open(d + '/稿件.md', 'w', encoding='utf-8').write(s); shutil.copy(R + '中性说明.md', d)
json.dump(key, open(out + '/key.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
