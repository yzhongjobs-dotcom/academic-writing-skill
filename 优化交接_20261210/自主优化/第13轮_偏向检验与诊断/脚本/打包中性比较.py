"""用中性说明比较 v9 稿与原文，并混入 6 对已发表摘要。用法（仓库根目录）：python 打包中性比较.py <输出目录>
4 组稿子，每组两名评审（j1、j2），A、B 互换。每组放入 1 至 2 对已发表摘要。对应关系在 key.json，不交给评审。"""
import json, os, random, re, shutil, sys

out = sys.argv[1]
BASE = '优化交接_20261210/'
AUTO = BASE + '自主优化/'
exemplars = open(BASE + '范文精读/摘要/原文摘要.md', encoding='utf-8').read()
originals = open(AUTO + '第12轮_尺度检验与复判/范文补充/摘要原文.md', encoding='utf-8').read()
GROUPS = {'八1': (AUTO + '第8轮_摘要对齐/稿子/第1次', ['D1', 'D2', 'D3', 'D4', 'X2']),
          '八2': (AUTO + '第8轮_摘要对齐/稿子/第2次', ['D1', 'D2', 'D3', 'D4', 'X2']),
          '九1': (AUTO + '第9轮_理由链检验/稿子/第1次', ['D1', 'D3', 'X2']),
          '九2': (AUTO + '第9轮_理由链检验/稿子/第2次', ['D1', 'D3', 'X2'])}
# 每对已发表摘要：（写到关键思想的一篇，只写到作用或性质的一篇），层次取自 逐句记录.md
PUBLISHED = {'八1': [(18, 40)], '八2': [(8, 29)], '九1': [(3, 10), (15, 21)], '九2': [(1, 31), (42, 20)]}

def clean(s):
    return re.sub(r'\s+', ' ', s).strip().replace('timerelated', 'time-related')

def entry(text, n):
    return clean(re.search(rf'^## {n}\. .*?\n\s*(.*?)(?=^## |\Z)', text, re.S | re.M).group(1))

def draft(folder, p):
    t = open(f'{folder}/{p}.md', encoding='utf-8').read()
    return clean(re.split(r'## Abstract\s*\n', t)[1].split('\n## ')[0])

rng = random.Random(1301)
key = {}
for g, (folder, papers) in GROUPS.items():
    pairs = [(f'{p}：v9 对原文', draft(folder, p), entry(originals, p)) for p in papers]
    pairs += [(f'{a} 对 {b}', entry(exemplars, a), entry(exemplars, b)) for a, b in PUBLISHED[g]]
    rng.shuffle(pairs)
    side = [i % 2 == 0 for i in range(len(pairs))]
    rng.shuffle(side)
    for j in ('j1', 'j2'):
        d = f'{out}/{g}_{j}'
        os.makedirs(d, exist_ok=True)
        shutil.copy(AUTO + '第13轮_偏向检验与诊断/中性说明.md', d)
        body = ''
        for n, ((name, x, y), s) in enumerate(zip(pairs, side), 1):
            first = s if j == 'j1' else not s
            key[f'{g}_{j}-{n}'] = {'pair': name, 'target': 'A' if first else 'B'}  # target：v9 稿，或写到关键思想的一篇
            A, B = (x, y) if first else (y, x)
            body += f'## 第 {n} 对\n\n**A**\n\n{A}\n\n**B**\n\n{B}\n\n'
        open(f'{d}/稿件.md', 'w', encoding='utf-8').write(body)
json.dump(key, open(f'{out}/key.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
