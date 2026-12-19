#!/usr/bin/env python3
"""에피소드 md 파일 검증: 턴 수(>=130), 번역 줄, 장면 수, 핵심 표현 수, 짧은 턴 수."""
import re
import statistics
import sys

SPEAK = '--speak' in sys.argv  # 말하기 개편 규격(§7) 검증 모드
PART = re.compile(r'\b(ja|doch|mal|eben|halt|ach|na|also|naja|tja|schon|wohl|eigentlich|denn|übrigens|genau|klar|echt|ehrlich|stimmt|moment|gut|okay|ok|hm+|aha|oh)\b', re.I)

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
    if turns < (200 if SPEAK else 130):
        errs.append(f'턴 수 {turns} < {200 if SPEAK else 130}')
    if not 8 <= scenes <= 12:
        errs.append(f'장면 수 {scenes} (8~12 필요)')
    if expr < 12:
        errs.append(f'핵심 표현 {expr} < 12')
    if short > (24 if SPEAK else 8):
        errs.append(f'2단어 이하 턴 {short} > {24 if SPEAK else 8}')
    if not lines or not re.match(r'^# \d+부 \d+화 — ', lines[0]):
        errs.append('첫 줄 제목 형식 오류')
    for key in ('- 첩보 기술:', '- 일상 대화 장면:', '- 난이도:', '## 등장인물', '## 화 끝 한 줄'):
        if not any(l.startswith(key) for l in lines):
            errs.append(f'누락: {key}')
    if SPEAK:
        errs += speak_check(lines)
    return turns, scenes, expr, short, errs


def speak_check(lines):
    errs = []
    texts = [m.group(2) for l in lines for m in [TURN.match(l)] if m]
    wc = [len(t.split()) for t in texts]
    if not wc:
        return errs
    if max(wc) > 30:
        errs.append(f'가장 긴 턴 {max(wc)}단어 > 30')
    if sum(1 for w in wc if w > 25) / len(wc) > 0.03:
        errs.append('26단어 이상 턴이 3% 초과')
    med = statistics.median(wc)
    if med > 13:
        errs.append(f'턴 길이 중간값 {med} > 13단어')
    if sum(1 for w in wc if w <= 6) / len(wc) < 0.25:
        errs.append('6단어 이하 짧은 턴이 25% 미만')
    run = 0
    for w in wc:
        run = run + 1 if w <= 2 else 0
        if run >= 3:
            errs.append('2단어 이하 턴이 3연속')
            break
    share = sum(1 for t in texts if PART.search(t)) / len(texts)
    if share < 0.35:
        errs.append('구어 표지(ja/doch/mal/halt/also…) 포함 턴이 35% 미만')
    if share > 0.60:
        errs.append(f'구어 표지 포함 턴 {share:.0%} > 60% (과다: 다양하게, ja 남발 금지)')
    body = '\n'.join(texts)
    idx = [i for i, l in enumerate(lines) if l.startswith('## Sprechübung')]
    if not idx:
        errs.append('누락: ## Sprechübung')
        return errs
    sec = lines[idx[0]:]
    nach = [l for l in sec if re.match(r'^\d+\. ', l)]
    if len(nach) < 10:
        errs.append(f'Nachsprechen 문장 {len(nach)} < 10')
    for l in nach:
        sent = re.sub(r'^\d+\. ', '', l).strip()
        if sent and sent not in body:
            errs.append(f'Nachsprechen 문장이 대화에 없음: {sent[:40]}')
            break
    rows = [l for l in sec if l.startswith('|') and not re.match(r'^\|[ \-:|]+\|$', l)]
    if len(rows) - 1 < 5:
        errs.append('Antworten 표 행 < 5')
    return errs


if __name__ == '__main__':
    bad = 0
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        t, s, e, sh, errs = check(p)
        status = 'OK ' if not errs else 'ERR'
        print(f'{status} {p}  turns={t} scenes={s} expr={e} short={sh}')
        for er in errs:
            print('    -', er)
        bad += bool(errs)
    sys.exit(1 if bad else 0)
