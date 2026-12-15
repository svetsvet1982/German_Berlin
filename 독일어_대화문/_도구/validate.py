#!/usr/bin/env python3
"""에피소드 md 파일 검증: 턴 수(>=130), 번역 줄, 장면 수, 핵심 표현 수, 짧은 턴 수."""
import re
import sys

TURN = re.compile(r'^\*\*([A-ZÄÖÜ][A-ZÄÖÜ0-9 .\-]*):\*\* (.+)$')
SCENE = re.compile(r'^## Szene \d+ — ')
ROW = re.compile(r'^\| *(\d+) *\| *(.+?) *\| *(.+?) *\|$')


def check(path):
    errs = []
    lines = open(path, encoding='utf8').read().split('\n')
    turns = 0
    short = 0
    scenes = 0
    expr = 0
    speakers = set()
    in_expr = False
    for i, ln in enumerate(lines):
        if SCENE.match(ln):
            scenes += 1
        if ln.startswith('## Schlüsselausdrücke'):
            in_expr = True
        elif ln.startswith('## ') and in_expr:
            in_expr = False
        if in_expr and ROW.match(ln):
            expr += 1
        m = TURN.match(ln)
        if m:
            turns += 1
            speakers.add(m.group(1))
            if len(m.group(2).split()) <= 2:
                short += 1
            nxt = lines[i + 1] if i + 1 < len(lines) else ''
            if not nxt.startswith('> ') or len(nxt) < 4:
                errs.append(f'L{i+1}: 번역 줄(> )이 바로 다음 줄에 없음')
    if turns < 130:
        errs.append(f'턴 수 {turns} < 130')
    if not 8 <= scenes <= 12:
        errs.append(f'장면 수 {scenes} (8~12 필요)')
    if expr < 12:
        errs.append(f'핵심 표현 {expr} < 12')
    if short > 8:
        errs.append(f'2단어 이하 턴 {short} > 8')
    if not lines or not re.match(r'^# \d+부 \d+화 — ', lines[0]):
        errs.append('첫 줄 제목 형식 오류')
    for key in ('- 첩보 기술:', '- 일상 대화 장면:', '- 난이도:', '## 등장인물', '## 화 끝 한 줄'):
        if not any(l.startswith(key) for l in lines):
            errs.append(f'누락: {key}')
    return turns, scenes, expr, short, errs


if __name__ == '__main__':
    bad = 0
    for p in sys.argv[1:]:
        t, s, e, sh, errs = check(p)
        status = 'OK ' if not errs else 'ERR'
        print(f'{status} {p}  turns={t} scenes={s} expr={e} short={sh}')
        for er in errs:
            print('    -', er)
        bad += bool(errs)
    sys.exit(1 if bad else 0)
