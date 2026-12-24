# Proofreading brief (shared by all parts)

You are proofreading the German reading-textbook series «MANDAT» in /home/user/German_Berlin/MANDAT.
Sources: MANDAT/원고/<N>부/*.txt (format documented in MANDAT/tools/build_episode.py docstring).
Each turn = `SPEAKER: German` line followed by `> Korean` line. 120 turns per episode.

## What to fix
1. German grammar errors: case/gender/article, adjective endings, verb position (V2, verb-final in subordinate clauses), separable verbs, Konjunktiv forms, prepositions + case, agreement, comma rules (Komma vor Nebensatz/Infinitivgruppe where required), capitalization (Sie/Ihr formal), spelling (neue Rechtschreibung, ß/ss).
2. Unidiomatic or awkward German: calques from English/Korean, wrong collocations (e.g. "eine Entscheidung machen" → "treffen"), unnatural register for the speaker (business Sie vs du), wrong technical terms (Aufsichtsrat vs Vorstand, Betriebsrat, Tarifvertrag, Hauptversammlung, legal terms). Prefer what an educated native speaker would actually say in that situation. Keep the level (1부 B1+, 2부 B2, 3부 B2+/C1, 4부 C1) — do not make sentences much longer or harder.
3. du/Sie consistency within a scene (a speaker must not switch without a reason that the plot gives).
4. Korean translation: must match the (corrected) German meaning; fix mistranslations, omissions, wrong 존댓말/반말 relative to du/Sie, unnatural Korean, name transliteration inconsistencies.
5. Header `note:` lines: fix factual mistakes about German institutions if clearly wrong.

## What NOT to change
- Plot, characters, speaker order, number of turns, section titles' structure, header field names.
- Don't rewrite lines that are already correct and natural just for style. Minimal, targeted edits.
- Don't touch other parts' files. Do NOT run git.

## Process (per episode, in order 01→16)
- Read the whole file carefully, line by line.
- Apply fixes (Edit tool or a small python replace).
- Run: python3 /home/user/German_Berlin/MANDAT/tools/build_episode.py <file>   → must print 120턴, no warning.
- Append to MANDAT/교정/교정내역_<N>부.md a section `## <N>부 <ep>화 «Title»` listing every change as a row:
  `| 화자 | 수정 전 | 수정 후 | 이유(한국어, 짧게) |` (markdown table). If an episode needed no changes, write "수정 없음".
At the end, report: number of changes per episode and the 3–5 most common error types you found.
