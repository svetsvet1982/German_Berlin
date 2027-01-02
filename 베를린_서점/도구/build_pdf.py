import glob,re,subprocess,sys,html,os,tempfile
# 필요: pandoc, node + playwright(Chromium), Noto CJK KR 글꼴
S=tempfile.mkdtemp(); B=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.makedirs(B+'/PDF',exist_ok=True)
css='''body{font-family:"Noto Serif CJK KR",serif;font-size:10.5pt;line-height:1.65;color:#1a1a1a;word-break:keep-all;overflow-wrap:anywhere}
h1,h2,h3,th,.cover{font-family:"Noto Sans CJK KR",sans-serif}
.cover{height:240mm;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;break-after:page}
.cover h1{font-size:28pt;break-before:auto}
.toc{break-after:auto}.toc li{margin:4pt 0}
h1{font-size:17pt;break-before:page;border-bottom:2px solid #333;padding-bottom:4pt}
h2{font-size:13.5pt;margin-top:18pt}h3{font-size:11.5pt}h1,h2,h3{break-after:avoid}
p{margin:6pt 0;orphans:2;widows:2}
table{border-collapse:collapse;width:100%;font-size:9.5pt}th,td{border:1px solid #bbb;padding:3pt 6pt;vertical-align:top;text-align:left}th{background:#eee}
tr{break-inside:avoid}hr{border:0;border-top:1px solid #ccc}'''
js=r'''const {chromium}=require('playwright');(async()=>{const [i,o,t]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+i);await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:o,format:'A4',printBackground:true,outline:true,tagged:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:'<div style="width:100%;text-align:center;font-size:8px;color:#666"><span class="pageNumber"></span></div>',
margin:{top:'18mm',bottom:'18mm',left:'18mm',right:'18mm'}});await b.close();})();'''
open(S+'/r.js','w').write(js)
for n in range(1,5):
    fs=sorted(glob.glob(f'{B}/{n}부/*.md'),key=lambda p:int(re.search(r'_(\d+)화',p).group(1)))
    assert len(fs)==12
    ts=[open(f,encoding='utf-8').read() for f in fs]
    ts=[re.sub(r'\n(\*\*(?:배경|인물|난이도|이전 줄거리|1부 줄거리 요약):\*\*)',r'\n\n\1',t) for t in ts]
    body=subprocess.run(['pandoc','-f','markdown+pipe_tables-smart','-t','html5'],input='\n\n'.join(ts),capture_output=True,text=True,check=True).stdout
    body=re.sub(r'<colgroup>.*?</colgroup>','',body,flags=re.S)
    toc=''.join(f'<li>{html.escape(re.search(r"^# (.+)$",t,re.M).group(1))}</li>' for t in ts)
    title=f'베를린 서점 {n}부 (1화-12화)'
    doc=f'<!doctype html><html lang="ko"><meta charset="utf-8"><title>{title}</title><style>{css}</style><div class="cover"><h1>베를린 서점 {n}부</h1><p>Berliner Buchhandlung · 독일어 대화문 + 한국어 해설</p></div><div class="toc"><h2>목차</h2><ul>{toc}</ul></div>{body}</html>'
    h=f'{S}/{n}.html'; open(h,'w',encoding='utf-8').write(doc)
    subprocess.run(['node',S+'/r.js',h,f'{B}/PDF/{title}.pdf',title],check=True)
