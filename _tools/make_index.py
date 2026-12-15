import os, json, re, html
def size(p):
    n=os.path.getsize(p); return f"{n/1024:.0f} KB" if n<1024*1024 else f"{n/1048576:.1f} MB"
def slides(p):
    t=open(p,encoding='utf-8').read(); m=re.search(r'window\.DECK=(\{.*?\});</script>',t,re.S)
    return len(json.loads(m.group(1))['slides']) if m else None
def f(p,label,kind,verb='Download',ext=None,openit=False):
    return dict(path=p,label=label,kind=kind,size=size(p),verb=verb,open=openit,ext=ext or os.path.splitext(p)[1][1:].upper())
L1='week-08/lecture-1-fri/'; L2='week-08/lecture-2-tue/'
lectures=[
 dict(n=1,day='FRI',date='11 Dec 2026',title='Databases and SQL basics',desc='From Excel to a database: tables, keys and relationships, then SELECT, WHERE, GROUP BY and HAVING on the Medora Clinics data.',
  tags=['Tables & keys','SELECT','WHERE','GROUP BY','HAVING'],pres=L1+'index.html',slides=slides(L1+'index.html'),
  groups=[('Dataset',[f(L1+'Medora_Clinics_Data.zip','Medora Clinics data pack','Data'),f(L1+'medora.db','medora.db (SQLite)','Database')]),
          ('Lab',[f(L1+'Lab-Practice.html','Practice Lab: 20 topics with solutions','Slides',openit=True),f(L1+'medora_pharmacy.db','medora_pharmacy.db (SQLite)','Database')]),
          ('Task',[f(L1+'Task.html','SQL Task: questions Q01 to Q16','Slides',openit=True),f(L1+'medora_labs.db','medora_labs.db (SQLite)','Database')])]),
 dict(n=2,day='TUE',date='15 Dec 2026',title='SQL JOINs',desc='Linking tables with INNER, LEFT, RIGHT, FULL, CROSS and SELF JOIN, then answering sales questions: best branch, seller, product and category.',
  tags=['INNER','LEFT / RIGHT','FULL','CROSS','SELF','JOIN + GROUP BY'],pres=L2+'index.html',slides=slides(L2+'index.html'),
  groups=[('Dataset',[f(L2+'sales_lab.db','sales_lab.db (SQLite): 7 tables','Database'),f(L2+'sales_lab_mysql.sql','sales_lab_mysql.sql (MySQL script)','Script')]),
          ('Lab',[f(L2+'Lab_Questions_Sales_DB.md','Lab sheet: 20 questions, expected results','Sheet')]),
          ('Task',[None])]),
]
def row(r):
    if r is None: return '<li class="row soon"><span class="ico">⏳</span><div class="rt"><b>Task</b><small>Published after the lecture</small></div><span class="pill">Coming soon</span></li>'
    ic={'Data':'🗂','Database':'🗄','Script':'📜','Sheet':'📝','Slides':'🖥'}[r['kind']]
    btns=''
    if r['open']: btns+=f'<a class="btn ghost" href="{r["path"]}" target="_blank" rel="noopener">Open</a>'
    else: btns+=f'<a class="btn dl" href="{r["path"]}" download>Download</a>'
    return f'<li class="row"><span class="ico">{ic}</span><div class="rt"><b>{html.escape(r["label"])}</b><small>{r["ext"]} · {r["size"]}</small></div><div class="acts">{btns}</div></li>'
def card(l):
    g=''
    for name,rows in l['groups']:
        g+=f'<div class="grp"><h4>{name}</h4><ul>'+''.join(row(r) for r in rows)+'</ul></div>'
    tags=''.join(f'<span class="tag">{t}</span>' for t in l['tags'])
    return f'''<article class="lec"><div class="top"><div class="day"><b>{l['day']}</b><span>{l['date']}</span></div><div><div class="kick">Lecture {l['n']}</div><h3>{l['title']}</h3></div></div>
<p class="desc">{l['desc']}</p><div class="tags">{tags}</div>
<a class="cta" href="{l['pres']}" target="_blank" rel="noopener"><span>Open the presentation</span><small>{l['slides']} slides · arrows to move · F fullscreen</small><i>→</i></a>
<div class="dls">{g}</div></article>'''
def week_block(num,title,sub,rng,days,cards,first=False):
    return f'<section class="week{" first" if first else ""}" id="week-{num:02d}"><div class="wh"><div class="wn"><small>WEEK</small><b>{num:02d}</b></div><div class="wt"><h2>{title}</h2><p>{sub}</p></div><div class="wr"><b>{rng}</b>{days}</div></div><div class="lecs">{cards}</div></section>'
def soon_card(n,day,date):
    return f'<article class="lec soonlec"><div class="top"><div class="day"><b>{day}</b><span>{date}</span></div><div><div class="kick">Lecture {n}</div><h3>Coming soon</h3></div></div><p class="desc">The presentation, dataset, lab and task will appear here after the lecture.</p></article>'
weeks=week_block(8,'Databases and SQL','Two lectures: the basics on Friday, then JOINs on Tuesday.','11 – 15 Dec 2026','Fri · Tue',card(lectures[0])+card(lectures[1]),first=True)
weeks+=week_block(9,'Next week','Materials appear here as each lecture is delivered.','18 – 22 Dec 2026','Fri · Tue',soon_card(1,'FRI','18 Dec 2026')+soon_card(2,'TUE','22 Dec 2026'))
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Data Analysis · Course Materials · EraaSoft</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>
:root{{--blue:#2C68B8;--blue-d:#1F4F94;--blue-l:#EAF1FB;--gray:#404040;--ink:#1B1F27;--mut:#6B7280;--line:#E3E8F0;--bg:#F4F7FB;--card:#fff;--gold:#C9A62B}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}
body{{font-family:'Plus Jakarta Sans','Segoe UI',system-ui,sans-serif;background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased}}
header{{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}}
.bar{{max-width:1120px;margin:0 auto;padding:12px 28px;display:flex;align-items:center;justify-content:space-between}}
.bar img{{height:40px;display:block}}.bar span{{font-size:13px;font-weight:700;color:var(--gray);letter-spacing:.02em}}.bar span b{{color:var(--blue)}}
.hero{{background:radial-gradient(900px 380px at 85% -20%,rgba(44,104,184,.55),transparent 60%),linear-gradient(135deg,#252A33 0%,#1C2027 100%);color:#fff;position:relative;overflow:hidden}}
.hero:after{{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.07) 1px,transparent 1px);background-size:22px 22px;pointer-events:none}}
.hin{{max-width:1120px;margin:0 auto;padding:56px 28px 56px;position:relative;z-index:1}}
.eyebrow{{display:inline-flex;gap:8px;align-items:center;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#9CC0F0}}.eyebrow:before{{content:"";width:28px;height:2px;background:#9CC0F0}}
h1{{font-size:clamp(34px,5vw,54px);line-height:1.08;margin:14px 0 14px;font-weight:800;letter-spacing:-.02em}}h1 em{{font-style:normal;color:#7FB0F3}}
.hin p{{max-width:620px;color:#C6CFDD;font-size:17px;line-height:1.6}}
.chips{{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}}.chip{{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:10px 16px;font-size:13px;color:#C6CFDD}}.chip b{{display:block;color:#fff;font-size:18px}}
main{{max-width:1120px;margin:0 auto;padding:0 28px 60px}}
.week{{margin-top:44px;position:relative;scroll-margin-top:120px}}.week.first{{margin-top:26px}}.wnav{{position:sticky;top:65px;z-index:9;padding:10px max(28px,calc((100% - 1064px)/2));display:flex;gap:8px;overflow-x:auto;background:rgba(244,247,251,.9);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}}.wnav a{{text-decoration:none;font-size:13px;font-weight:700;color:var(--gray);background:rgba(255,255,255,.9);border:1px solid var(--line);border-radius:999px;padding:7px 16px;backdrop-filter:blur(8px);white-space:nowrap;transition:all .2s}}.wnav a:hover,.wnav a.on{{background:var(--blue);color:#fff;border-color:var(--blue)}}.soonlec{{border-style:dashed;background:rgba(255,255,255,.6);box-shadow:none;opacity:.85}}.soonlec:hover{{transform:none;box-shadow:none}}.soonlec h3{{color:var(--mut)}}.soonlec .day{{background:#F1F4F9;color:var(--gray)}}
.wh{{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:22px 28px;display:flex;align-items:center;gap:22px;box-shadow:0 14px 40px rgba(20,34,77,.10)}}
.wn{{background:linear-gradient(135deg,var(--blue),var(--blue-d));color:#fff;border-radius:16px;padding:12px 20px;text-align:center;min-width:104px}}.wn small{{display:block;font-size:11px;font-weight:800;letter-spacing:.16em;opacity:.85}}.wn b{{font-size:34px;line-height:1}}
.wt h2{{font-size:24px;letter-spacing:-.01em}}.wt p{{color:var(--mut);font-size:14px;margin-top:4px}}
.wr{{margin-left:auto;text-align:right;font-size:13px;color:var(--mut)}}.wr b{{display:block;color:var(--ink);font-size:15px}}
.lecs{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:24px}}
.lec{{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:26px;display:flex;flex-direction:column;box-shadow:0 8px 26px rgba(20,34,77,.05);transition:transform .25s,box-shadow .25s,border-color .25s}}
.lec:hover{{transform:translateY(-4px);box-shadow:0 20px 44px rgba(20,34,77,.12);border-color:#C9D8EE}}
.top{{display:flex;gap:16px;align-items:center}}
.day{{background:var(--blue-l);color:var(--blue-d);border-radius:14px;padding:10px 14px;text-align:center;min-width:92px}}.day b{{display:block;font-size:20px;letter-spacing:.06em}}.day span{{font-size:11.5px;font-weight:700;color:var(--gray)}}
.kick{{font-size:12px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--blue)}}h3{{font-size:24px;letter-spacing:-.01em;margin-top:2px}}
.desc{{color:#4B5563;font-size:15px;line-height:1.6;margin:16px 0 12px}}
.tags{{display:flex;flex-wrap:wrap;gap:7px}}.tag{{font-family:'JetBrains Mono',monospace;font-size:11.5px;font-weight:500;background:#F1F4F9;border:1px solid var(--line);color:var(--gray);border-radius:999px;padding:4px 11px}}
.cta{{position:relative;display:grid;grid-template-columns:1fr auto;align-items:center;margin:20px 0 6px;background:linear-gradient(135deg,var(--blue),var(--blue-d));color:#fff;text-decoration:none;border-radius:16px;padding:16px 22px;box-shadow:0 12px 26px rgba(44,104,184,.32);transition:transform .2s,box-shadow .2s}}
.cta span{{font-weight:800;font-size:17px}}.cta small{{grid-column:1;opacity:.85;font-size:12.5px;margin-top:2px}}.cta i{{grid-row:1/3;grid-column:2;font-style:normal;font-size:26px;transition:transform .2s}}
.cta:hover{{transform:translateY(-2px);box-shadow:0 16px 32px rgba(44,104,184,.42)}}.cta:hover i{{transform:translateX(5px)}}
.dls{{margin-top:12px}}.grp{{margin-top:14px}}.grp h4{{font-size:11.5px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);margin-bottom:8px;display:flex;align-items:center;gap:10px}}.grp h4:after{{content:"";flex:1;height:1px;background:var(--line)}}
.grp ul{{list-style:none;display:grid;gap:8px}}
.row{{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:14px;padding:10px 12px;background:#FBFCFE;transition:border-color .2s,background .2s}}.row:hover{{border-color:#BBD0EE;background:#fff}}
.ico{{width:38px;height:38px;border-radius:11px;background:var(--blue-l);display:grid;place-items:center;font-size:18px;flex:none}}
.rt{{min-width:0;flex:1}}.rt b{{display:block;font-size:14px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.rt small{{color:var(--mut);font-size:12px}}
.btn{{display:inline-block;text-decoration:none;font-size:13px;font-weight:700;border-radius:10px;padding:8px 14px;white-space:nowrap;transition:background .2s,color .2s}}
.btn.dl{{background:var(--blue);color:#fff}}.btn.dl:hover{{background:var(--blue-d)}}.btn.ghost{{border:1.5px solid var(--blue);color:var(--blue)}}.btn.ghost:hover{{background:var(--blue);color:#fff}}
.row.soon{{border-style:dashed;background:transparent}}.row.soon .ico{{background:#F1F4F9}}.pill{{font-size:12px;font-weight:700;color:var(--gold);background:#FBF5DC;border-radius:999px;padding:5px 12px}}
footer{{text-align:center;color:var(--mut);font-size:13px;padding:6px 20px 40px}}footer img{{height:26px;opacity:.9;margin-bottom:8px}}
@media(max-width:860px){{.lecs{{grid-template-columns:1fr}}.wh{{flex-wrap:wrap}}.wr{{margin-left:0;text-align:left}}.bar span{{display:none}}}}
.lec{{min-width:0}}.lecs{{grid-template-columns:repeat(2,minmax(0,1fr))}}.rt b{{white-space:normal;overflow-wrap:anywhere}}.cta span,.cta small{{overflow-wrap:anywhere}}
@media(max-width:860px){{.lecs{{grid-template-columns:minmax(0,1fr)}}}}
@media(max-width:480px){{.lec{{padding:16px}}.top,.row{{flex-wrap:wrap}}.wh{{padding:16px}}.cta{{padding:12px}}}}
@media(prefers-reduced-motion:reduce){{*{{transition:none!important}}}}
</style></head><body>
<header><div class="bar"><img src="assets/eraasoft-logo.png" alt="EraaSoft"><span>Data Analysis · <b>Group C-63-D</b></span></div></header>
<section class="hero"><div class="hin"><div class="eyebrow">Course materials</div><h1>Data <em>Analysis</em></h1><p>Every lecture, dataset, lab and task in one place. Open the presentation, download the data and practise.</p>
<div class="chips"><div class="chip"><b>Week 8</b>latest</div><div class="chip"><b>2</b>lectures this week</div><div class="chip"><b>SQL</b>current topic</div></div></div></section>
<nav class="wnav" id="wnav"><a href="#week-08" class="on">Week 08</a><a href="#week-09">Week 09</a></nav><main>{weeks}</main>
<footer><img src="assets/eraasoft-logo.png" alt="EraaSoft"><div>© 2026 EraaSoft · Data Analysis course materials</div></footer>
<script>const links=[...document.querySelectorAll('#wnav a')];const secs=links.map(a=>document.querySelector(a.getAttribute('href')));function spy(){{let cur=0;secs.forEach((x,i)=>{{if(x.getBoundingClientRect().top<innerHeight*.45)cur=i}});if(innerHeight+scrollY>=document.body.scrollHeight-4)cur=secs.length-1;links.forEach((l,i)=>l.classList.toggle('on',i==cur))}};addEventListener('scroll',spy,{{passive:true}});spy();</script></body></html>'''
open('index.html','w',encoding='utf-8').write(page); print('ok',[l['slides'] for l in lectures])
