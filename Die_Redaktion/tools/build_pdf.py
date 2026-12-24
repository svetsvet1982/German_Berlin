#!/usr/bin/env python3
"""원고/S*/*.md 를 시즌별 PDF로 만든다. 필요: playwright(node)+chromium, Noto Sans CJK 글꼴.
사용: python3 tools/build_pdf.py  → PDF/Die_Redaktion_S{1..6}.pdf"""
import glob, html, os, re, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITLES = {}
for s, t in [(int(re.search(r'S(\d)_', f).group(1)), f) for f in glob.glob(f'{ROOT}/S*_연속성.md')]:
    m = re.search(r'연속성 메모 \(([^,)]+),', open(t, encoding='utf-8').readline())
    if m: TITLES[s] = m.group(1)

e = html.escape

def parse(path):
    meta, scenes, expr, mode = {}, [], [], 'head'
    for line in open(path, encoding='utf-8').read().splitlines():
        if not line.strip(): continue
        if line.startswith('@expressions'): mode = 'expr'; continue
        if line.startswith('## '): mode = 'body'; scenes.append([line[3:], []]); continue
        if mode == 'head' and line.startswith('@'):
            k, _, v = line[1:].partition(' '); meta[k] = v
        elif mode == 'expr':
            p = [x.strip() for x in line.split('|')]
            if len(p) != 4: raise SystemExit(f'{path}: 표현 형식 오류: {line}')
            expr.append(p)
        elif mode == 'body':
            scenes[-1][1].append(line)
        else:
            raise SystemExit(f'{path}: 알 수 없는 줄: {line}')
    return meta, scenes, expr

def stage(s):
    return re.sub(r'\(([^()]*)\)', r'<span class="st">(\1)</span>', e(s))

def body(lines):
    out = []
    for line in lines:
        if line.startswith('>'):
            de, _, ko = line[1:].strip().partition('||')
            out.append(f'<div class="dir">{e(de.strip())}<span class="ko"> {e(ko.strip())}</span></div>')
            continue
        m = re.match(r'([^:]+):\s*(.*?)\s*\|\|\s*(.*)$', line)
        if not m: raise SystemExit(f'대사 형식 오류: {line}')
        who, de, ko = m.groups()
        de = re.sub(r'^>\s*(\([^)]*\))', r'\1', de)
        out.append(f'<div class="turn"><div class="who">{e(who)}</div><div><div class="de" lang="de">{stage(de)}</div>'
                   f'<div class="ko">{stage(ko)}</div></div></div>')
    return '\n'.join(out)

CSS = '''
@page { size: A4; margin: 16mm 15mm 17mm; }
body { font-family: "Noto Sans", "Noto Sans CJK KR", sans-serif; font-size: 10pt; line-height: 1.45; color: #1a1a1a; word-break: keep-all; }
h1 { font-size: 30pt; margin: 70mm 0 4mm; } .sub { font-size: 16pt; color: #555; }
.toc { break-before: page; } .toc li { margin: 2mm 0; font-size: 11pt; }
a { color: inherit; text-decoration: none; }
.ep { break-before: page; }
h2 { font-size: 16pt; margin: 0 0 2mm; border-bottom: 2px solid #222; padding-bottom: 2mm; }
.meta { font-size: 9pt; color: #444; margin-bottom: 4mm; }
h3 { font-size: 11pt; margin: 5mm 0 2mm; background: #eee; padding: 1.2mm 2mm; break-after: avoid; }
.turn { display: grid; grid-template-columns: 27mm 1fr; gap: 3mm; margin-bottom: 1.6mm; break-inside: avoid; }
.who { font-weight: 700; font-size: 9pt; overflow-wrap: anywhere; }
.ko { color: #666; font-size: 8.8pt; } .st { color: #888; font-style: italic; }
.dir { color: #888; font-style: italic; margin: 1mm 0 1.6mm 30mm; }
table { width: 100%; border-collapse: collapse; font-size: 8.8pt; }
th, td { border: 1px solid #bbb; padding: 1mm 1.6mm; text-align: left; vertical-align: top; }
tr { break-inside: avoid; }
'''

def season_html(s):
    files = sorted(glob.glob(f'{ROOT}/원고/S{s}/*.md'))
    if len(files) != 12: raise SystemExit(f'S{s}: 12화가 아님 ({len(files)})')
    eps = [parse(f) for f in files]
    name = f'Staffel {s}' + (f' «{TITLES[s]}»' if s in TITLES else '')
    h = [f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>Die Redaktion {e(name)}</title><style>{CSS}</style></head><body>',
         f'<h1>Die Redaktion</h1><div class="sub">{e(name)} · {e(eps[0][0].get("level",""))}</div>',
         '<div class="toc"><h2>차례</h2><ol>']
    h += [f'<li><a href="#e{i}">{e(m["title"])}</a></li>' for i, (m, _, _) in enumerate(eps, 1)]
    h.append('</ol></div>')
    for i, (m, scenes, expr) in enumerate(eps, 1):
        h.append(f'<section class="ep" id="e{i}"><h2>{i}화 · {e(m["title"])}</h2><div class="meta">'
                 f'장소: {e(m["place"])} · 말하기: {e(m["skill"])} · 일상: {e(m["daily"])} · 수준: {e(m["level"])}<br>{e(m["summary"])}</div>')
        for title, lines in scenes:
            h.append(f'<h3>{e(title)}</h3>{body(lines)}')
        h.append('<h3>주요 표현</h3><table><tr><th>표현</th><th>수준</th><th>뜻</th><th>장면</th></tr>')
        h += ['<tr>' + ''.join(f'<td>{e(c)}</td>' for c in row) + '</tr>' for row in expr]
        h.append('</table></section>')
    h.append('</body></html>')
    return ''.join(h)

JS = '''const {chromium} = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
for (let i = 2; i < process.argv.length; i += 2) {
  await p.goto('file://' + process.argv[i]);
  await p.pdf({path: process.argv[i+1], format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>', outline: true, tagged: true,
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#888"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'});
}
await b.close(); })().catch(e => { console.error(e); process.exit(1); });'''

os.makedirs(f'{ROOT}/PDF', exist_ok=True)
with tempfile.TemporaryDirectory() as d:
    args = []
    for s in range(1, 7):
        p = f'{d}/S{s}.html'; open(p, 'w', encoding='utf-8').write(season_html(s))
        args += [p, f'{ROOT}/PDF/Die_Redaktion_S{s}.pdf']
    open(f'{d}/print.js', 'w').write(JS)
    subprocess.run(['node', f'{d}/print.js', *args], check=True)
