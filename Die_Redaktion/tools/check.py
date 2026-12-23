"""대본 규격 검사: python3 check.py 원고/S1/*.md"""
import sys

for path in sys.argv[1:]:
    text = open(path, encoding="utf-8").read()
    body, _, expr = text.partition("@expressions")
    turns, prev, scenes, bad = 0, None, [], []
    for line in body.splitlines():
        if line.startswith("## "):
            scenes.append(set())
            prev = None
            continue
        if not scenes or not line.strip():
            continue
        speaker, sep, rest = line.partition(": ")
        if not sep or "||" not in rest:
            bad.append(("format", line))
            continue
        turns += 1
        if speaker == prev:
            bad.append(("same speaker twice", line))
        prev = speaker
        scenes[-1].add(speaker)
        if len(rest.split("||")[0].split()) > 35:
            bad.append(("over 35 words", line))
    n_expr = len(expr.strip().splitlines())
    if not 130 <= turns <= 150:
        bad.append(("turns", turns))
    if not 8 <= len(scenes) <= 12:
        bad.append(("scenes", len(scenes)))
    if any(len(s) < 2 for s in scenes):
        bad.append(("scene with one speaker", ""))
    if n_expr < 12:
        bad.append(("expressions", n_expr))
    print(path, f"turns={turns} scenes={len(scenes)} expr={n_expr}", "OK" if not bad else bad)
