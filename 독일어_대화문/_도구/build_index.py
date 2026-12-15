#!/usr/bin/env python3
"""시즌별 A–Z 색인 생성. 사용: build_index.py <부 번호>"""
import glob
import re
import sys
import unicodedata

n = sys.argv[1]
root = '독일어_대화문'
rows = {}
for p in sorted(glob.glob(f'{root}/{n}부/{n}부_*화_*.md')):
    ep = re.search(rf'{n}부_(\d+)화', p).group(1)
    in_expr = False
    for ln in open(p, encoding='utf8'):
        ln = ln.rstrip('\n')
        if ln.startswith('## Schlüsselausdrücke'):
            in_expr = True
            continue
        if ln.startswith('## '):
            in_expr = False
        m = re.match(r'^\| *\d+ *\| *(.+?) *\| *(.+?) *\|$', ln)
        if in_expr and m:
            rows.setdefault(m.group(1), (m.group(2), set()))[1].add(int(ep))


def key(s):
    s = s.lower().replace('ä', 'a').replace('ö', 'o').replace('ü', 'u').replace('ß', 'ss')
    s = unicodedata.normalize('NFKD', s)
    s = re.sub(r'^(der|die|das|ein|eine|sich|jdm\.|jdn\.|etw\.)\s+', '', s)
    return re.sub(r'[^a-z0-9 ]', '', s)


out = [f'# {n}부 A–Z 색인 (Schlüsselausdrücke)', '', f'총 {len(rows)}개 표현 · 알파벳순', '']
cur = ''
for de, (ko, eps) in sorted(rows.items(), key=lambda kv: key(kv[0])):
    k = key(de)[:1].upper() or '#'
    if k != cur:
        cur = k
        out += ['', f'## {k}', '', '| Deutsch | 한국어 | 화 |', '|---|---|---|']
    out.append(f'| {de} | {ko} | {",".join(str(e) for e in sorted(eps))} |')
open(f'{root}/{n}부/{n}부_A-Z_색인.md', 'w', encoding='utf8').write('\n'.join(out) + '\n')
print(f'{n}부 색인: {len(rows)}개')
