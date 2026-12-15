#!/usr/bin/env python3
"""부별 PDF 생성: python3 build_pdf.py N [N ...]
필요: pandoc, playwright(chromium), Noto Sans KR 웹폰트 CSS 경로(FONT_DIR)."""
import glob, os, re, subprocess, sys, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.environ.get("FONT_DIR", "/tmp/claude-0/s/251403768315/scratchpad/font/package")
TMP = os.environ.get("PDF_TMP", "/tmp/claude-0/s/251403768315/scratchpad/pdf")
TITLES = {1:"Die fehlende Akte",2:"Die Sieben",3:"Gasleitung",4:"Die Planer",5:"Wahlnacht",
          6:"Dicke Verträge",7:"Die Rattenlinie",8:"Das schwarze Archiv",9:"Glashaus",
          10:"Rote Linie",11:"Der Kordon"}
CSS = f"""
@import url("file://{FONT_DIR}/400.css");
@import url("file://{FONT_DIR}/700.css");
@page {{ size: A4; margin: 18mm 17mm 20mm 17mm; }}
html {{ font-family: 'Noto Sans KR', sans-serif; font-size: 10pt; line-height: 1.55; color: #1b1b1b; }}
h1 {{ font-size: 19pt; margin: 0 0 6mm; border-bottom: 2px solid #333; padding-bottom: 2mm; page-break-before: always; }}
h1.first {{ page-break-before: avoid; }}
h2 {{ font-size: 12.5pt; margin: 7mm 0 3mm; color: #234; border-left: 4px solid #6a8; padding-left: 3mm; page-break-after: avoid; }}
h3 {{ font-size: 11pt; margin: 5mm 0 2mm; page-break-after: avoid; }}
p {{ margin: 0 0 0.3mm; orphans: 2; widows: 2; }}
blockquote {{ margin: 0 0 3.2mm 0; padding: 0 0 0 3mm; border-left: 2px solid #bbb; color: #555; font-size: 9.2pt; }}
blockquote p {{ margin: 0; }}
strong {{ color: #0b3d6b; }}
ul {{ margin: 1mm 0 3mm 5mm; padding-left: 3mm; }}
table {{ border-collapse: collapse; width: 100%; margin: 2mm 0 4mm; font-size: 9pt; page-break-inside: auto; }}
tr {{ page-break-inside: avoid; }}
th, td {{ border: 1px solid #bbb; padding: 1.2mm 2mm; vertical-align: top; text-align: left; }}
th {{ background: #eef2f5; }}
.cover {{ text-align: center; padding-top: 70mm; }}
.cover .s {{ font-size: 13pt; letter-spacing: 0.3em; color: #666; }}
.cover .t {{ font-size: 32pt; font-weight: 700; margin: 8mm 0 4mm; }}
.cover .n {{ font-size: 18pt; }}
.cover .k {{ margin-top: 25mm; color: #666; font-size: 10pt; }}
"""
def md2html(path):
    r = subprocess.run(["pandoc","-f","gfm","-t","html",path],capture_output=True,text=True,check=True)
    return r.stdout
def build_html(n):
    d = os.path.join(ROOT, f"{n}부")
    eps = sorted(glob.glob(os.path.join(d, f"{n}부_[0-9][0-9]화_*.md")))
    idx = os.path.join(d, f"{n}부_A-Z_색인.md")
    parts = [f'<div class="cover"><div class="s">DER KORDON</div><div class="t">{n}부<br>«{html.escape(TITLES[n])}»</div>'
             f'<div class="n">표준 독일어 대화문 · 15화</div><div class="k">독일어 원문 + 한국어 번역 · 핵심 표현 · A–Z 색인</div></div>']
    for p in eps: parts.append(md2html(p))
    if os.path.exists(idx): parts.append(md2html(idx))
    return f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>DER KORDON {n}부</title><style>{CSS}</style></head><body>" + "\n".join(parts) + "</body></html>"
def render(ns):
    os.makedirs(TMP, exist_ok=True); os.makedirs(os.path.join(ROOT,"PDF"), exist_ok=True)
    for n in ns:
        hp = os.path.join(TMP, f"{n}.html")
        open(hp,"w",encoding="utf-8").write(build_html(n))
        out = os.path.join(ROOT,"PDF",f"DER_KORDON_{n:02d}부_{TITLES[n].replace(' ','_')}.pdf")
        subprocess.run(["node", os.path.join(ROOT,"_도구","render_pdf.js"), hp, out, f"DER KORDON · {n}부"], check=True)
        print("OK", out, os.path.getsize(out)//1024, "KB")
if __name__ == "__main__":
    render([int(x) for x in sys.argv[1:]])
