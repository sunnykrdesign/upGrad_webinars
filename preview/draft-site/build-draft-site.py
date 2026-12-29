"""Build the review-only draft site: a shell page (index.html) with a version
switcher that shows each design in a frame, plus a locked copy of every design.
Run from the repo root: python3 preview/draft-site/build-draft-site.py"""
import re, os
OUT='preview/draft-site'
GROUPS=[('Webinar page',[('index.html','current','Current design','Live version'),('option-1d.html','option-1d','Option 1D','Photo + checklist'),('option-1e.html','option-1e','Option 1E','Serif headline hero'),('option-1g-1-speaker.html','option-1g-1-speaker','Option 1G, one speaker','Blank space with the picture size'),('option-1g-2-speakers.html','option-1g-2-speakers','Option 1G, two speakers','Blank space with the picture size'),('option-1g-3-speakers.html','option-1g-3-speakers','Option 1G, three speakers','Blank space with the picture size')]),
 ('Guidelines',[('speaker-image-guide.html','speaker-image-guide','Speaker picture guide','For the marketing team')]),
 ('After registering',[('thank-you-c.html','thank-you-c','Thank-you C','Red band, wide ticket'),('thank-you-e-2-speakers.html','thank-you-e-2-speakers','Thank-you E, two speakers','Speaker badge'),('thank-you-e-3-speakers.html','thank-you-e-3-speakers','Thank-you E, three speakers','Speaker badge')]),
 ('Webinars listing',[('webinars-b.html','webinars-b','Webinars B','Calendar'),('webinars-c.html','webinars-c','Webinars C','With side panel')]),
 ('Study Abroad page',[('study-abroad.html','study-abroad','Study Abroad A','Single webinar ticket'),('study-abroad-b.html','study-abroad-b','Study Abroad B','Webinar carousel')]),
 ('Earlier iterations',[('iteration-1.html','iteration-1','Iteration 1','First build from the PDF'),('iteration-2.html','iteration-2','Iteration 2','Serif-accent redesign'),('iteration-3.html','iteration-3','Iteration 3','Photo-led with glass hero'),('iteration-4.html','iteration-4','Iteration 4','Editorial full-bleed hero'),('iteration-5.html','iteration-5','Iteration 5','v2 on upGrad styles')])]
COLLAPSED={'Earlier iterations'}
# The designs handed to the developers, one per group. To change a pick, change the name here.
FINAL={'Webinar page':'option-1g-1-speaker','After registering':'thank-you-e-2-speakers','Webinars listing':'webinars-c','Study Abroad page':'study-abroad-b'}
# also shown under Final designs. The names here replace the usual ones there
FINAL_MORE={'option-1g-2-speakers':('Webinar page, two speakers','Option 1G'),'option-1g-3-speakers':('Webinar page, three speakers','Option 1G'),'thank-you-e-3-speakers':('After registering, three speakers','Thank-you E · Speaker badge'),'speaker-image-guide':('Speaker picture guide','Guidelines for the marketing team')}
FINAL_NAME={'option-1g-1-speaker':('Webinar page, one speaker','Option 1G'),'thank-you-e-2-speakers':('After registering, two speakers','Thank-you E · Speaker badge'),**FINAL_MORE}
isfin=lambda gl,n:FINAL.get(gl)==n or n in FINAL_MORE
# links between the final pages stay inside the final set
RELINK={'href="current.html"':f'href="{FINAL["Webinar page"]}.html"','href="webinars-b.html"':f'href="{FINAL["Webinars listing"]}.html"'}
LOCK='''<style>form :is(input,select,textarea,button)[disabled]{opacity:.55;cursor:not-allowed}</style>
<script>(function(){
function lock(){document.querySelectorAll('form').forEach(function(f){if(f.dataset.locked||'demo' in f.dataset)return;f.dataset.locked=1;
f.querySelectorAll('input,select,textarea,button[type=submit],button:not([type])').forEach(function(e){e.disabled=true});
f.querySelectorAll('button[type=submit],button:not([type])').forEach(function(b){b.textContent='Registration off in draft'});
});}
document.addEventListener('submit',function(e){e.preventDefault();if('demo' in e.target.dataset)return;e.stopImmediatePropagation();},true);
function mb(){var g=document.getElementById('register');if(g)new MutationObserver(function(){parent.postMessage({popup:!g.hidden},'*')}).observe(g,{attributes:true,attributeFilter:['hidden']});var m=document.getElementById('mbar');if(!m)return;var f=function(){parent.postMessage({mbar:!m.hidden&&!!m.offsetHeight},'*')};new MutationObserver(f).observe(m,{attributes:true,attributeFilter:['hidden']});addEventListener('resize',f);f();}
function boot(){lock();mb();var r=document.querySelector('.rp-done');if(r)r.insertAdjacentHTML('beforeend','<p style="margin:0;font-size:12px;color:#6b7480">Preview only: no seat was booked and nothing was sent.</p>');}
if(document.readyState!=='loading')boot();else document.addEventListener('DOMContentLoaded',boot);
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]'),m=a&&parent!==window&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey&&/^([a-z0-9-]+)[.]html$/.exec(a.getAttribute('href'));if(m){e.preventDefault();parent.postMessage({go:m[1]},'*')}});
document.addEventListener('keydown',function(e){if(e.target.closest&&e.target.closest('input,textarea,select,[contenteditable]'))return;if(e.key==='['||e.key===']')parent.postMessage({dsw:e.key},'*');});
})();</script>'''
BAR='<div id="draft-bar" role="note"><b>Design draft – not a live page.</b> Registration is turned off and nothing you type is sent or saved. The speaker name and photo are samples, for review only.</div>'
for _,g in GROUPS:
  for src,name,_,_ in g:
    h=open(src).read()
    h=re.sub(r'<!-- design-switcher.*?<!-- /design-switcher -->\n?','',h,flags=re.S)
    h=h.replace('href="index.html"','href="current.html"')  # index.html is the review shell here
    if name in FINAL.values() or name.startswith(('option-1g-','thank-you-e-')):
      for a,b in RELINK.items(): h=h.replace(a,b)
    if name=='speaker-image-guide': h=re.sub(r'<p class="dl">.*?</p>','',h).replace('<ul class="pl">','<p class="tf">The design team shares these templates as PNG and SVG files.</p><ul class="pl">',1)  # downloads do not work inside the review site
    h=h.replace('</head>',LOCK+'</head>',1)
    open(f'{OUT}/{name}.html','w').write(h)
import json
nav=''
for gl,g in GROUPS:
  items=''.join(f'<button type="button" class="it" data-p="{n}"><b>{ti}</b><span>{no}</span></button>' for _,n,ti,no in g)
  nav+=f'<details class="grp"{"" if gl in COLLAPSED else " open"}><summary>{gl}<i>{len(g)}</i></summary>{items}</details>'
fin=''.join(f'<button type="button" class="it" data-p="{n}"><b>{FINAL_NAME.get(n,(gl,))[0]}</b><span>{FINAL_NAME[n][1] if n in FINAL_NAME else f"{ti} · {no}"}</span></button>' for gl,g in GROUPS for _,n,ti,no in g if isfin(gl,n))
assert fin.count('<button')==len(FINAL)+len(FINAL_MORE)
pages=json.dumps([{'p':n,'t':ti,'g':gl,'f':isfin(gl,n)} for gl,g in GROUPS for _,n,ti,_ in g])
shell=f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Scholarship webinars – design review</title>
<meta name="claude:search" content="A design review site for upGrad study-abroad webinar pages. A sidebar on the left lists every design, grouped into the scholarship webinar page and its options, with the chosen one built for one, two and three speakers, a picture guide for the marketing team, two versions of the thank-you page shown after registering, one with a speaker badge for two and three speakers, two versions of the upcoming-webinars listing page, a rough Study Abroad page with a webinar card placed in it, and earlier iterations. A toggle switches between all design explorations and the final designs for developers. Controls in the sidebar switch between desktop and phone widths. Registration is turned off in every version.">
<style>
*{{box-sizing:border-box}}html,body{{margin:0;height:100%}}
body{{display:grid;grid-template-columns:272px minmax(0,1fr);height:100dvh;font:14px/1.4 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#141414;background:#E9E9EC}}
body.nav-off{{grid-template-columns:0 minmax(0,1fr)}}
#nav{{background:#141414;color:#fff;display:flex;flex-direction:column;min-width:0;overflow:hidden}}
#nav .hd{{position:relative;padding:18px 18px 14px;border-bottom:1px solid #262626}}
#nav .hd b{{display:block;font-size:15px}}#nav .hd span{{font-size:12px;color:#9a9a9a}}
.tl{{padding:12px 18px 14px;border-bottom:1px solid #262626}}.tl>span{{font-size:12px;color:#9a9a9a}}
.tl>div{{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-top:7px;padding:3px;border-radius:10px;background:#262626}}
.tl button{{height:34px;border:0;border-radius:8px;background:transparent;color:#d0d0d0;font:inherit;font-size:13px;font-weight:600;cursor:pointer}}.tl button:hover{{color:#fff}}
.tl button[aria-pressed="true"]{{background:#fff;color:#141414}}.tl button:disabled{{opacity:.35;cursor:not-allowed}}.tl button:focus-visible{{outline:2px solid #EE2C3C;outline-offset:2px}}
.tl[hidden]{{display:none}}:is(#hero,#strip) p{{margin:8px 0 0;font-size:11.5px;line-height:1.4;color:#8d8d8d}}:is(#hero,#strip) p:empty{{display:none}}
#fin,body.final #all{{display:none}}body.final #fin{{display:block}}#nav .ls{{flex:1;overflow:auto;padding:8px 10px 16px}}
.grp{{margin-top:6px}}
.grp summary{{list-style:none;display:flex;align-items:center;justify-content:space-between;padding:10px 8px 6px;font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#8d8d8d;cursor:pointer;border-radius:6px}}
.grp summary::-webkit-details-marker{{display:none}}
.grp summary::before{{content:"";width:7px;height:7px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(-45deg);margin-right:8px;transition:transform .15s}}
.grp[open] summary::before{{transform:rotate(45deg)}}
.grp summary i{{margin-left:auto;font-style:normal;font-weight:600;letter-spacing:0;background:#262626;border-radius:999px;padding:1px 7px;color:#bdbdbd}}
.grp summary:hover{{color:#fff}}
.it{{scroll-margin:72px 0;display:block;width:100%;text-align:left;border:0;background:transparent;color:#fff;padding:9px 10px 9px 14px;margin:2px 0;border-radius:8px;cursor:pointer;position:relative;font:inherit}}
.it b{{display:block;font-size:14px;font-weight:600}}.it span{{display:block;font-size:12px;color:#9a9a9a}}
.it:hover{{background:#1f1f1f}}
.it[aria-current="page"]{{background:#262626}}.it[aria-current="page"]::before{{content:"";position:absolute;left:4px;top:10px;bottom:10px;width:3px;border-radius:3px;background:#EE2C3C}}
#nav .ft{{padding:12px 18px;border-top:1px solid #262626;font-size:11.5px;color:#8d8d8d}}
#nav kbd{{font:inherit;background:#262626;border-radius:4px;padding:1px 5px;color:#ddd}}
#stage{{display:flex;flex-direction:column;min-width:0;min-height:0}}
#tog,#hide{{display:grid;place-items:center;border:0;padding:0;cursor:pointer;color:#fff}}
#tog{{position:fixed;z-index:15;left:16px;bottom:16px;width:44px;height:44px;border-radius:50%;background:rgba(20,20,20,.86);box-shadow:0 0 0 1.5px rgba(255,255,255,.4),0 4px 14px rgba(0,0,0,.16);transition:bottom .2s,background .15s}}#tog:hover{{background:#EE2C3C}}
body:not(.nav-off) #tog{{display:none}}
#hide{{position:absolute;right:10px;top:14px;width:36px;height:36px;border-radius:8px;background:transparent;color:#bdbdbd}}#hide:hover{{background:#262626;color:#fff}}
#open{{display:flex;align-items:center;justify-content:space-between;margin-top:10px;font-size:13px;color:#d0d0d0;text-decoration:none;border-radius:4px}}#open:hover{{color:#fff;text-decoration:underline}}
:is(#tog,#hide,#open,.it,.grp summary):focus-visible{{outline:2px solid #EE2C3C;outline-offset:2px}}
#wrap{{flex:1;min-height:0;display:flex;justify-content:center;overflow:auto}}
#view{{display:block;border:0;background:#fff;width:100%;height:100%}}
body[data-dev="phone"] #view{{width:390px;flex:none;margin:16px 0;height:calc(100% - 32px);border-radius:18px;box-shadow:0 20px 50px -20px rgba(0,0,0,.35)}}
#scrim{{display:none}}
@media(max-width:899px){{body,body.nav-off{{grid-template-columns:minmax(0,1fr)}}
#nav{{position:fixed;z-index:20;left:0;top:0;bottom:0;width:min(300px,86vw);transform:translateX(-100%);transition:transform .2s}}
body.nav-open #nav{{transform:none}}body.nav-open #scrim{{display:block;position:fixed;inset:0;z-index:19;background:rgba(0,0,0,.4)}}
#dev,#dev-l{{display:none!important}}body #tog{{display:grid!important}}body.nav-open #tog{{display:none!important}}body.mbar #tog{{bottom:92px}}body.pop #tog{{display:none!important}}#open{{margin-top:0;min-height:32px}}body[data-dev] #view{{width:100%;margin:0;height:100%;border-radius:0;box-shadow:none}}}}
@media(prefers-reduced-motion:reduce){{#nav,#tog,.grp summary::before{{transition:none}}}}
</style></head><body data-dev="desktop">
<nav id="nav" aria-label="Designs"><div class="hd"><b>Design review</b><span>Study abroad webinars</span><button type="button" id="hide" aria-label="Hide the design list" title="Hide the list (\\)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m11 6-6 6 6 6M19 6l-6 6 6 6"/></svg></button></div><div id="set" class="tl" role="group" aria-label="Which designs to show"><div style="margin-top:0"><button type="button" data-s="all" aria-pressed="true">Explorations</button><button type="button" data-s="final" aria-pressed="false">Final designs</button></div></div><div id="tools" class="tl"><span id="dev-l">Screen size</span><div id="dev" role="group" aria-labelledby="dev-l"><button type="button" data-d="desktop" aria-pressed="true">Desktop</button><button type="button" data-d="phone" aria-pressed="false">Phone</button></div><a id="open" href="current.html" target="_blank" rel="noopener"><span>Open this design on its own</span><span aria-hidden="true">↗</span></a></div><div id="hero" class="tl" role="group" aria-labelledby="hero-l"><span id="hero-l">Hero shows</span><div><button type="button" data-h="date" aria-pressed="true">Date</button><button type="button" data-h="countdown" aria-pressed="false">Countdown</button></div><p></p></div><div id="strip" class="tl" role="group" aria-labelledby="strip-l" hidden><span id="strip-l">Numbers strip</span><div><button type="button" data-n="slim" aria-pressed="true">Slim dark line</button><button type="button" data-n="tint" aria-pressed="false">Light red tint</button></div><p aria-live="polite"></p></div><div class="ls"><div id="all">{nav}</div><div id="fin">{fin}</div></div><div class="ft"><kbd>[</kbd> <kbd>]</kbd> previous / next &nbsp;·&nbsp; <kbd>\\</kbd> hide list</div></nav>
<button type="button" id="tog" aria-controls="nav" aria-label="Show the design list" title="Show the list (\\)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>
<div id="scrim"></div>
<section id="stage" aria-label="Design preview">
<div id="wrap"><iframe id="view" title="Design preview"></iframe></div>
</section>
<script>{{
const P={pages},v=document.getElementById('view'),B=document.body,narrow=matchMedia('(max-width:899px)');
let cur=null;const DEMO={{'thank-you-c':'?view=countdown','thank-you-e-2-speakers':'?view=countdown','thank-you-e-3-speakers':'?view=countdown'}},src=n=>n+'.html'+(DEMO[n]||'');
function store(k,x){{try{{localStorage.setItem(k,x)}}catch(e){{}}}}function load(k){{try{{return localStorage.getItem(k)}}catch(e){{return null}}}}
let fin=false;const S=()=>fin?P.filter(x=>x.f):P,tag=()=>(fin?'final-':'')+cur;
function setUI(){{B.classList.toggle('final',fin);document.querySelectorAll('#set button').forEach(b=>b.setAttribute('aria-pressed',String((b.dataset.s==='final')===fin)));store('review-set',fin?'final':'all')}}
function route(){{const h=location.hash.slice(1);if(cur&&h===tag())return;const m=/^final(?:-(.+))?$/.exec(h);fin=h?!!m:load('review-set')==='final';show(m?m[1]:h,false)}}
function pick(f){{if(f===fin)return;const open=B.classList.contains('nav-open'),c=P.find(x=>x.p===cur),g=c.g;fin=f;show(f?(c.f?c:P.find(x=>x.f&&x.g===g)||S()[0]).p:cur,true);B.classList.toggle('nav-open',open)}}
function show(n,push){{n={{'thank-you':'thank-you-c','option-1g':'option-1g-1-speaker','thank-you-e':'thank-you-e-2-speakers'}}[n]||n;/* links shared before these pages were replaced */if(fin&&P.some(x=>x.p===n&&!x.f))fin=false;const pg=S().find(x=>x.p===n)||S()[0];cur=pg.p;setUI();
 if(!v.src.endsWith('/'+src(cur))){{B.classList.remove('mbar','pop');v.src=src(cur)}}
 document.querySelectorAll('.it').forEach(b=>{{const on=b.dataset.p===cur;b.toggleAttribute('aria-current',on);if(on){{b.setAttribute('aria-current','page');const d=b.closest('details');if(d)d.open=true;if(b.offsetParent)b.scrollIntoView({{block:'nearest'}})}}}});
 heroUI();document.title=pg.t+' – design review';
 if(push&&location.hash.slice(1)!==tag())location.hash=tag();if(narrow.matches)B.classList.remove('nav-open');}}
function step(d){{const L=S(),i=L.findIndex(x=>x.p===cur);show(L[(i+d+L.length)%L.length].p,true);}}
const HERO=new Set(['current','option-1d','option-1e','option-1g-1-speaker','option-1g-2-speakers','option-1g-3-speakers']);let hero='date';
function heroUI(){{const ok=HERO.has(cur);document.querySelectorAll('#hero button').forEach(b=>{{b.disabled=!ok;b.setAttribute('aria-pressed',String(b.dataset.h===hero))}});
 document.querySelector('#hero p').textContent=DEMO[cur]?'The timer is always on here. The event date has passed, so it counts to three days from now as a demo.':cur==='speaker-image-guide'?'':!ok?'This design has no single event to count down to.':hero==='countdown'?'Demo: counting to 7:30 PM tomorrow.':'';
 document.getElementById('open').href=src(cur)+(ok&&hero==='countdown'?'?view=countdown':STRIP[cur]&&strip!=='slim'?'?strip='+strip:'');stripUI();if(ok&&v.contentWindow)v.contentWindow.postMessage({{hero}},'*');}}
/* pages with options for one part: the panel shows that switch instead of the hero one */
const STRIP={{'webinars-c':{{slim:'Dark band, each number and its label on one line.',tint:'Pale red band that picks up the hero colour.'}}}};let strip='slim';
function stripUI(){{const L=STRIP[cur],s=document.getElementById('strip');s.hidden=!L;document.getElementById('hero').hidden=!!L;if(!L)return;s.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.n===strip)));s.querySelector('p').textContent=L[strip];if(v.contentWindow)v.contentWindow.postMessage({{strip}},'*');}}
document.querySelectorAll('#strip button').forEach(b=>b.addEventListener('click',()=>{{strip=b.dataset.n;store('review-strip',strip);heroUI()}}));
function setHero(h){{hero=h;store('review-hero',h);heroUI();}}
v.addEventListener('load',heroUI);
document.querySelectorAll('#hero button').forEach(b=>b.addEventListener('click',()=>setHero(b.dataset.h)));
function dev(d){{B.dataset.dev=d;document.querySelectorAll('#dev button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.d===d)));store('review-dev',d);}}
function toggleNav(){{if(narrow.matches)B.classList.toggle('nav-open');else{{B.classList.toggle('nav-off');store('review-nav',B.classList.contains('nav-off')?'off':'on');}}}}
document.querySelectorAll('.it').forEach(b=>b.addEventListener('click',()=>show(b.dataset.p,true)));
document.querySelectorAll('#dev button').forEach(b=>b.addEventListener('click',()=>dev(b.dataset.d)));
const T=document.getElementById('tog'),H=document.getElementById('hide');T.onclick=()=>{{toggleNav();H.focus()}};H.onclick=()=>{{toggleNav();T.focus()}};document.getElementById('scrim').onclick=()=>B.classList.remove('nav-open');
addEventListener('keydown',e=>{{if(e.target.closest&&e.target.closest('input,textarea,select,[contenteditable]'))return;if(e.key==='[')step(-1);if(e.key===']')step(1);if(e.key==='\\\\')toggleNav();if(e.key==='Escape')B.classList.remove('nav-open');}});
addEventListener('message',e=>{{if(e.source!==v.contentWindow||!e.data)return;if('mbar' in e.data)B.classList.toggle('mbar',!!e.data.mbar);if('popup' in e.data)B.classList.toggle('pop',!!e.data.popup);if(P.some(x=>x.p===e.data.go))show(e.data.go,true);if(e.data.dsw)step(e.data.dsw===']'?1:-1);}});
addEventListener('hashchange',route);document.querySelectorAll('#set button').forEach(b=>b.addEventListener('click',()=>pick(b.dataset.s==='final')));
if(load('review-hero')==='countdown')hero='countdown';if(load('review-strip')==='tint')strip='tint';if(load('review-nav')==='off')B.classList.add('nav-off');dev(load('review-dev')==='phone'?'phone':'desktop');
route();
}}</script></body></html>"""
open(f'{OUT}/index.html','w').write(shell)
print('built', sorted(os.listdir(OUT)))
