"""引言评审说明的区分力检验。用法（仓库根目录）：python 打包引言检验.py <输出目录> <第几次>。key.json 不交给评审。"""
import json, os, random, re, shutil, sys
R = '优化交接_20261210/自主优化/第21轮_引言现状/'; out = sys.argv[1]
SETS = {'1': (['HQP', 'MULTI', 'ETANIC', 'KINE', 'NAAC', 'G02'], ['FNN', 'ELM', 'TRAJ', 'DIFF', 'TELE', 'AERO']),
        '2': (['DMP', 'APE', 'FTF', 'MH', 'ADC', 'VP'], ['HG', 'FIT', 'NB', 'IMP', 'RLI', 'MOD'])}
rd = lambda f: open(f, encoding='utf-8').read()
def w(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(s)
strip = lambda t: re.sub(r'\A(#[^\n]*\n+)+', '', t.strip()).strip()
O, B = SETS[sys.argv[2]]
ex = '# 三篇范文的引言\n\n' + ''.join(f'## 范文 {i}\n\n{strip(rd(f"{R}检验/材料/{e}_原文.md"))}\n\n' for i, e in enumerate(('P05', 'G10', 'L03'), 1))
rng = random.Random(2121 + int(sys.argv[2])); key = {}
for j in (1, 2):
    o, b = O[:], B[:]; rng.shuffle(o); rng.shuffle(b)
    for g in (0, 1):
        L = o[g * 3:g * 3 + 3] + b[g * 3:g * 3 + 3]; rng.shuffle(L); F = f'{out}/j{j}{"甲乙"[g]}'
        for k, p in enumerate(L, 1):
            src = f'{R}检验/材料/{p}_原文.md' if p in O else f'{R}检验/改坏/{p}_改坏.md'
            m = re.split(r'\n## \(e\)', rd(f'{R}检验/材料/{p}_材料.md'))[0]
            key[f'j{j}{"甲乙"[g]}-{k}'] = [p, '原文' if p in O else '改坏']
            w(f'{F}/稿{k}/稿件.md', '# 引言\n\n' + strip(rd(src)) + '\n'); w(f'{F}/稿{k}/材料.md', '# 材料\n\n' + strip(m) + '\n')
        w(F + '/范文.md', ex); shutil.copy(R + '评审说明_引言.md', F + '/评审说明.md')
w(out + '/key.json', json.dumps(key, ensure_ascii=False, indent=1))
