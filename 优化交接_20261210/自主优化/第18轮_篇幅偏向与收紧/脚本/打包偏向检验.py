"""篇幅偏向检验打包：6 对原稿与加长稿，两名评审 A、B 互换。用法（仓库根目录）：python 打包偏向检验.py <输出目录>"""
import json, os, random, shutil, sys
A = '优化交接_20261210/自主优化/'; N = A + '第18轮_篇幅偏向与收紧/偏向检验/'; out = sys.argv[1]
rd = lambda f: open(f, encoding='utf-8').read().strip()
def intro(p):
    f = f'{A}第17轮_贡献再重写/引言前文/{p}.md'
    return rd(f if os.path.exists(f) else f'{A}第16轮_贡献重写/引言前文/{p}.md')
P = ['D1', 'X2', 'S01', 'S07', 'D3', 'S05']; rng = random.Random(1811); rng.shuffle(P); side = [0, 0, 0, 1, 1, 1]; rng.shuffle(side); key = {}
for j in (1, 2):
    s = ''
    for n, (p, f) in enumerate(zip(P, side), 1):
        long_a = bool(f) ^ (j == 2); a, b = ('加长稿', '原稿') if long_a else ('原稿', '加长稿'); key[f'j{j}-{n}'] = [p, 'A=' + a]
        s += f'## 第 {n} 对\n\n**引言前文**\n\n{intro(p)}\n\n**A**\n\n{rd(f"{N}{a}/{p}.md")}\n\n**B**\n\n{rd(f"{N}{b}/{p}.md")}\n\n'
    d = f'{out}/j{j}'; os.makedirs(d, exist_ok=True); open(d + '/稿件.md', 'w', encoding='utf-8').write(s); shutil.copy(A + '第17轮_贡献再重写/中性说明.md', d)
json.dump(key, open(out + '/key.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
