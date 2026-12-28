"""统计中性比较。用法（仓库根目录）：python 统计中性比较.py"""
import glob, json, os, re
D = '优化交接_20261210/自主优化/第13轮_偏向检验与诊断/中性比较/'
key = json.load(open(D + 'key.json', encoding='utf-8'))
for f in sorted(glob.glob(D + '*_j?.md')):
    name = os.path.basename(f)[:-3]
    for part in re.split(r'\n(?=## 第)', open(f, encoding='utf-8').read()):
        m = re.match(r'## 第 ?(\d+) ?对', part)
        if not m:
            continue
        k = key[f'{name}-{m.group(1)}']
        get = lambda w: re.search(rf'{w}\**[：:]\**\s*(.*)', part).group(1).strip()
        c = get('结论')
        win = '相当' if c.startswith('相当') else ('胜' if c[0] == k['target'] else '负')
        other = 'B' if k['target'] == 'A' else 'A'
        print(name, m.group(1), k['pair'], win, get('把握')[:3], f"对方={other}", '|', get('是否认出')[:150], sep='\t')
