"""v13 对 v9 的三项评审。用法（仓库根目录）：python 打包.py <输出目录>
比较/<次>_j1|j2：中性说明，5 对，A、B 互换；单项/<组>_j1|j2：每篇 4 份稿子（v9、v13 各两份）随机排列；七层/<次>_j1|j2：v13 的 5 份稿子。
对应关系在 key.json，不交给评审。"""
import json, os, random, re, shutil, sys

out = sys.argv[1]
BASE = '优化交接_20261210/'
AUTO = BASE + '自主优化/'
R = AUTO + '第14轮_第五次修改/'
EX = {'D1': (16, 34, 15), 'D2': (18, 43, 40), 'D3': (31, 16, 7), 'D4': (34, 43, 59), 'X2': (10, 3, 16)}
text = open(BASE + '范文精读/摘要/原文摘要.md', encoding='utf-8').read()
rng = random.Random(1401)
key = {}

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)

def body(path):
    t = open(path, encoding='utf-8').read()
    return re.sub(r'\s+', ' ', re.split(r'## Abstract\s*\n', t)[1].split('\n## ')[0]).strip()

def v13(p, r):
    return body(f'{R}v13稿/第{r}次/{p}.md')

def v9(p, r):
    folder = '第9轮_理由链检验' if p in ('D1', 'D3', 'X2') else '第8轮_摘要对齐'
    return body(f'{AUTO}{folder}/稿子/第{r}次/{p}.md')

for r in (1, 2):
    papers = list(EX); rng.shuffle(papers)
    side = [i % 2 == 0 for i in range(5)]; rng.shuffle(side)
    for j in ('j1', 'j2'):
        d = f'{out}/比较/第{r}次_{j}'
        s = ''
        for n, (p, first) in enumerate(zip(papers, side), 1):
            first = first if j == 'j1' else not first
            key[f'比较 第{r}次_{j}-{n}'] = {'pair': p, 'target': 'A' if first else 'B'}
            a, b = (v13(p, r), v9(p, r)) if first else (v9(p, r), v13(p, r))
            s += f'## 第 {n} 对\n\n**A**\n\n{a}\n\n**B**\n\n{b}\n\n'
        write(f'{d}/稿件.md', s)
        shutil.copy(AUTO + '第13轮_偏向检验与诊断/中性说明.md', d)
        d = f'{out}/七层/第{r}次_{j}'
        for p in EX:
            write(f'{d}/{p}/稿件.md', '# 稿件（摘要）\n\n' + v13(p, r) + '\n')
            shutil.copy(AUTO + f'第3轮_摘要/材料/{p}_材料.md', f'{d}/{p}/材料.md')
            refs = [re.search(rf'^## {n}\. .*?\n\s*(.*?)(?=^## |\Z)', text, re.S | re.M).group(1).strip() for n in EX[p]]
            write(f'{d}/{p}/范文.md', '# 三篇范文的摘要原文\n\n' + ''.join(f'## 范文 {i}\n\n{a}\n\n' for i, a in enumerate(refs, 1)))
        shutil.copy(AUTO + '第12轮_尺度检验与复判/评审说明_第2次检验稿.md', f'{d}/评审说明.md')
        shutil.copy(BASE + '评审校准/设计理由_判断口径.md', d)
for g, papers in (('甲', ('D1', 'D3', 'X2')), ('乙', ('D2', 'D4'))):
    for j in ('j1', 'j2'):
        d = f'{out}/单项/{g}_{j}'
        for p in papers:
            items = [(f'{v}第{r}次', f(p, r)) for v, f in (('v9', v9), ('v13', v13)) for r in (1, 2)]
            rng.shuffle(items)
            for n, (name, s) in enumerate(items, 1):
                key[f'单项 {g}_{j} {p}-{n}'] = name
                write(f'{d}/{p}/稿{n}.md', s + '\n')
            shutil.copy(AUTO + f'第3轮_摘要/材料/{p}_材料.md', f'{d}/{p}/材料.md')
        shutil.copy(R + '单项检查说明.md', d)
write(f'{out}/key.json', json.dumps(key, ensure_ascii=False, indent=1))
