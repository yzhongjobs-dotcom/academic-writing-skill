"""第 2 次检验：把 8 篇范文和 4 份改坏的摘要混在一起，匿名打包成七层对齐的评审稿。
用法（仓库根目录）：python 打包检验.py <改坏稿目录，含 5.md 等> <输出目录>
每名评审一个文件夹（甲一 … 乙四），各 3 篇：2 篇范文、1 份改坏的。对应关系在 key.json，不交给评审。"""
import json, os, random, re, shutil, sys

bad, out = sys.argv[1:]
BASE = '优化交接_20261210/'
ROUND = BASE + '自主优化/第12轮_尺度检验与复判/'
text = open(BASE + '范文精读/摘要/原文摘要.md', encoding='utf-8').read()
text += open(ROUND + '范文补充/摘要原文.md', encoding='utf-8').read()
REFS = {'D1': (16, 34, 15), 'D2': (18, 43, 20), 'D3': (31, 16, 7), 'D4': (34, 43, 59), 'X2': (10, 3, 16), 'M1': (20, 15, 43),
        33: (16, 15, 43), 40: (18, 43, 20),
        5: (29, 4, 27), 11: (8, 26, 12), 23: (24, 43, 14), 30: (17, 3, 10)}
BAD = [5, 11, 23, 30]
GOOD = [n for n in REFS if n not in BAD]
FIX = {'hlexplicit': 'explicit', 'threedimensional': 'three-dimensional', 'visualtactile': 'visual-tactile',
       'MassSpring': 'Mass-Spring', 'standardimpedancecontrollerareadjustedinreal-timebyaneural':
       'standard impedance controller are adjusted in real-time by a neural', 'springdamper': 'spring-damper', 'timerelated': 'time-related'}

def abstract(n):
    a = re.search(rf'^## {n}\. .*?\n\s*(.*?)(?=^## |\Z)', text, re.S | re.M).group(1)
    a = re.sub(r'\s+', ' ', a).strip()
    a = re.split(r' These experimental results can be seen on the website| Code and videos are available', a)[0]
    for x, y in FIX.items():
        a = a.replace(x, y)
    return a

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)

key = {}
for j, seed in (('甲', 1203), ('乙', 1204)):
    r = random.Random(seed)
    g, b = GOOD[:], BAD[:]
    r.shuffle(g); r.shuffle(b)
    for i, name in enumerate('一二三四'):
        d = f'{out}/{j}{name}'
        batch = [g[2 * i], g[2 * i + 1], b[i]]
        r.shuffle(batch)
        os.makedirs(d, exist_ok=True)
        shutil.copy(ROUND + '评审说明_第2次检验稿.md', f'{d}/评审说明.md')
        shutil.copy(BASE + '评审校准/设计理由_判断口径.md', f'{d}/设计理由_判断口径.md')
        for k, n in enumerate(batch, 1):
            key[f'{j}{name}-{k}'] = n
            body = abstract(n) if n in GOOD else re.sub(r'\s+', ' ', open(f'{bad}/{n}.md', encoding='utf-8').read()).strip()
            write(f'{d}/稿{k}/稿件.md', '# 稿件（摘要）\n\n' + body + '\n')
            write(f'{d}/稿{k}/范文.md', '# 三篇范文的摘要原文\n\n' + ''.join(
                f'## 范文 {i}\n\n{abstract(m)}\n\n' for i, m in enumerate(REFS[n], 1)))
write(f'{out}/key.json', json.dumps(key, ensure_ascii=False, indent=1))
