"""从没被认出的 v9 稿中为 D1、X2、D3 各随机取一份，与原文摘要配成 A/B。用法（仓库根目录）：python 作者盲选.py"""
import json, random, re
AUTO = '优化交接_20261210/自主优化/'
OUT = AUTO + '第8轮_摘要对齐/'
BACK = {'D1': '机器人与人的上肢交互，要给使用者提供指定的助力或阻力；使用者的运动和手臂刚度未知，手抖会给力信号带来噪声。',
        'X2': '机械臂（如手术机器人）接触刚度未知的软组织，不装力传感器，需要估计交互力。',
        'D3': '绳驱的踝部柔性外骨骼服，要在不同地面上为行走提供合适的助力。'}
originals = open(AUTO + '第12轮_尺度检验与复判/范文补充/摘要原文.md', encoding='utf-8').read()
clean = lambda s: re.sub(r'\s+', ' ', s).strip().replace('timerelated', 'time-related')
rng = random.Random(1313)
key, body = {}, ''
papers = list(BACK); rng.shuffle(papers)
sides = [True, False, rng.random() < 0.5]; rng.shuffle(sides)
for n, (p, first) in enumerate(zip(papers, sides), 1):
    src = rng.choice([f'第8轮_摘要对齐/稿子/第{r}次' for r in (1, 2)] + [f'第9轮_理由链检验/稿子/第{r}次' for r in (1, 2)]) + f'/{p}.md'
    draft = clean(re.split(r'## Abstract\s*\n', open(AUTO + src, encoding='utf-8').read())[1].split('\n## ')[0])
    orig = clean(re.search(rf'^## {p}\. .*?\n\s*(.*?)(?=^## |\Z)', originals, re.S | re.M).group(1))
    A, B = (draft, orig) if first else (orig, draft)
    key[f'第{n}对'] = {'论文': p, 'v9稿': 'A' if first else 'B', '稿子来源': src}
    body += f'## 第 {n} 对\n\n背景：{BACK[p]}\n\n**A**\n\n{A}\n\n**B**\n\n{B}\n\n'
open(OUT + '作者盲选/三对摘要.md', 'w', encoding='utf-8', newline='\n').write(body)
json.dump(key, open(OUT + '作者盲选_答案键.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
