"""Build the review-only draft site: a shell page (index.html) with a version
switcher that shows each design in a frame, plus a locked copy of every design.
Run from the repo root: python3 preview/draft-site/build-draft-site.py"""
import re, os
OUT='preview/draft-site'
GROUPS=[('Webinar page',[('index.html','current','Current design','Live version'),('option-1b.html','option-1b','Option 1B','Dark tile takeaways'),('option-1d.html','option-1d','Option 1D','Photo + checklist'),('option-1e.html','option-1e','Option 1E','Serif headline hero'),('option-1f.html','option-1f','Option 1F','1E + bento takeaways'),('option-1g.html','option-1g','Option 1G','1F, red follows hover')]),
 ('Webinars listing',[('webinars.html','webinars','Upcoming webinars','From the listing PDF')]),
 ('Earlier iterations',[('iteration-1.html','iteration-1','Iteration 1','First build from the PDF'),('iteration-2.html','iteration-2','Iteration 2','Serif-accent redesign'),('iteration-3.html','iteration-3','Iteration 3','Photo-led with glass hero'),('iteration-4.html','iteration-4','Iteration 4','Editorial full-bleed hero'),('iteration-5.html','iteration-5','Iteration 5','v2 on upGrad styles')])]
COLLAPSED={'Earlier iterations'}
LOCK='''<style>form :is(input,select,textarea,button)[disabled]{opacity:.55;cursor:not-allowed}</style>
<script>(function(){
function lock(){document.querySelectorAll('form').forEach(function(f){if(f.dataset.locked||'demo' in f.dataset)return;f.dataset.locked=1;
f.querySelectorAll('input,select,textarea,button[type=submit],button:not([type])').forEach(function(e){e.disabled=true});
f.querySelectorAll('button[type=submit],button:not([type])').forEach(function(b){b.textContent='Registration off in draft'});
});}
document.addEventListener('submit',function(e){e.preventDefault();if('demo' in e.target.dataset)return;e.stopImmediatePropagation();},true);
function mb(){var m=document.getElementById('mbar');if(!m)return;var f=function(){parent.postMessage({mbar:!m.hidden},'*')};new MutationObserver(f).observe(m,{attributes:true,attributeFilter:['hidden']});f();}
function boot(){lock();mb();var r=document.querySelector('.rp-done');if(r)r.insertAdjacentHTML('beforeend','<p style="margin:0;font-size:12px;color:#6b7480">Preview only: no seat was booked and nothing was sent.</p>');}
if(document.readyState!=='loading')boot();else document.addEventListener('DOMContentLoaded',boot);
document.addEventListener('keydown',function(e){if(e.target.closest&&e.target.closest('input,textarea,select,[contenteditable]'))return;if(e.key==='['||e.key===']')parent.postMessage({dsw:e.key},'*');});
})();</script>'''
BAR='<div id="draft-bar" role="note"><b>Design draft – not a live page.</b> Registration is turned off and nothing you type is sent or saved. The speaker name and photo are samples, for review only.</div>'
for _,g in GROUPS:
  for src,name,_,_ in g:
    h=open(src).read()
    h=re.sub(r'<!-- design-switcher.*?<!-- /design-switcher -->\n?','',h,flags=re.S)
    h=h.replace('</head>',LOCK+'</head>',1)
    open(f'{OUT}/{name}.html','w').write(h)
import json
nav=''
for gl,g in GROUPS:
  items=''.join(f'<button type="button" class="it" data-p="{n}"><b>{ti}</b><span>{no}</span></button>' for _,n,ti,no in g)
  nav+=f'<details class="grp"{"" if gl in COLLAPSED else " open"}><summary>{gl}<i>{len(g)}</i></summary>{items}</details>'
pages=json.dumps([{'p':n,'t':ti,'g':gl} for gl,g in GROUPS for _,n,ti,_ in g])
shell=f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Scholarship webinars – design review</title>
<meta name="claude:search" content="A design review site for upGrad study-abroad webinar pages. A sidebar on the left lists every design, grouped into the scholarship webinar page and its options, the upcoming-webinars listing page, and earlier iterations. A bar above the page switches between desktop and phone widths. Registration is turned off in every version.">
<style>
*{{box-sizing:border-box}}html,body{{margin:0;height:100%}}
body{{display:grid;grid-template-columns:272px minmax(0,1fr);height:100dvh;font:14px/1.4 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#141414;background:#E9E9EC}}
body.nav-off{{grid-template-columns:0 minmax(0,1fr)}}
#nav{{background:#141414;color:#fff;display:flex;flex-direction:column;min-width:0;overflow:hidden}}
#nav .hd{{padding:18px 18px 14px;border-bottom:1px solid #262626}}
#nav .hd b{{display:block;font-size:15px}}#nav .hd span{{font-size:12px;color:#9a9a9a}}
#hero{{padding:12px 18px 14px;border-bottom:1px solid #262626}}#hero>span{{font-size:12px;color:#9a9a9a}}
#hero>div{{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-top:7px;padding:3px;border-radius:10px;background:#262626}}
#hero button{{height:34px;border:0;border-radius:8px;background:transparent;color:#d0d0d0;font:inherit;font-size:13px;font-weight:600;cursor:pointer}}#hero button:hover{{color:#fff}}
#hero button[aria-pressed="true"]{{background:#fff;color:#141414}}#hero button:disabled{{opacity:.35;cursor:not-allowed}}#hero button:focus-visible{{outline:2px solid #EE2C3C;outline-offset:2px}}
#hero p{{margin:8px 0 0;font-size:11.5px;line-height:1.4;color:#8d8d8d}}#hero p:empty{{display:none}}
#nav .ls{{flex:1;overflow:auto;padding:8px 10px 16px}}
.grp{{margin-top:6px}}
.grp summary{{list-style:none;display:flex;align-items:center;justify-content:space-between;padding:10px 8px 6px;font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#8d8d8d;cursor:pointer;border-radius:6px}}
.grp summary::-webkit-details-marker{{display:none}}
.grp summary::before{{content:"";width:7px;height:7px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(-45deg);margin-right:8px;transition:transform .15s}}
.grp[open] summary::before{{transform:rotate(45deg)}}
.grp summary i{{margin-left:auto;font-style:normal;font-weight:600;letter-spacing:0;background:#262626;border-radius:999px;padding:1px 7px;color:#bdbdbd}}
.grp summary:hover{{color:#fff}}
.it{{display:block;width:100%;text-align:left;border:0;background:transparent;color:#fff;padding:9px 10px 9px 14px;margin:2px 0;border-radius:8px;cursor:pointer;position:relative;font:inherit}}
.it b{{display:block;font-size:14px;font-weight:600}}.it span{{display:block;font-size:12px;color:#9a9a9a}}
.it:hover{{background:#1f1f1f}}
.it[aria-current="page"]{{background:#262626}}.it[aria-current="page"]::before{{content:"";position:absolute;left:4px;top:10px;bottom:10px;width:3px;border-radius:3px;background:#EE2C3C}}
#nav .ft{{padding:12px 18px;border-top:1px solid #262626;font-size:11.5px;color:#8d8d8d}}
#nav kbd{{font:inherit;background:#262626;border-radius:4px;padding:1px 5px;color:#ddd}}
#stage{{display:flex;flex-direction:column;min-width:0;min-height:0}}
#bar{{flex:none;display:flex;align-items:center;gap:10px;height:52px;padding:0 12px;background:#fff;border-bottom:1px solid #ddd}}
#bar button,#bar a{{display:inline-flex;align-items:center;justify-content:center;height:34px;min-width:34px;padding:0 10px;border:1px solid #ddd;border-radius:8px;background:#fff;color:#141414;font:600 13px/1 inherit;cursor:pointer;text-decoration:none;gap:6px}}
#bar button:hover,#bar a:hover{{border-color:#EE2C3C;color:#EE2C3C}}
#bar :focus-visible,.it:focus-visible,.grp summary:focus-visible{{outline:2px solid #EE2C3C;outline-offset:2px}}
#ttl{{min-width:0;flex:1;display:flex;flex-direction:column;line-height:1.2}}
#ttl b{{font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}#ttl span{{font-size:11.5px;color:#777}}
#dev{{display:flex;padding:3px;gap:2px;background:#F0F0F2;border-radius:9px}}
#dev button{{border:0;height:28px;background:transparent}}#dev button[aria-pressed="true"]{{background:#fff;color:#141414;box-shadow:0 1px 3px rgba(0,0,0,.15)}}
#wrap{{flex:1;min-height:0;display:flex;justify-content:center;overflow:auto}}
#view{{display:block;border:0;background:#fff;width:100%;height:100%}}
body[data-dev="phone"] #view{{width:390px;flex:none;margin:16px 0;height:calc(100% - 32px);border-radius:18px;box-shadow:0 20px 50px -20px rgba(0,0,0,.35)}}
#scrim{{display:none}}
@media(max-width:899px){{body,body.nav-off{{grid-template-columns:minmax(0,1fr)}}
#nav{{position:fixed;z-index:20;left:0;top:0;bottom:0;width:min(300px,86vw);transform:translateX(-100%);transition:transform .2s}}
body.nav-open #nav{{transform:none}}body.nav-open #scrim{{display:block;position:fixed;inset:0;z-index:19;background:rgba(0,0,0,.4)}}
#dev,#open .lbl{{display:none}}body[data-dev] #view{{width:100%;margin:0;height:100%;border-radius:0;box-shadow:none}}}}
@media(prefers-reduced-motion:reduce){{#nav,.grp summary::before{{transition:none}}}}
</style></head><body data-dev="desktop">
<nav id="nav" aria-label="Designs"><div class="hd"><b>Design review</b><span>Study abroad webinars</span></div><div id="hero" role="group" aria-labelledby="hero-l"><span id="hero-l">Hero shows</span><div><button type="button" data-h="date" aria-pressed="true">Date</button><button type="button" data-h="countdown" aria-pressed="false">Countdown</button></div><p></p></div><div class="ls">{nav}</div><div class="ft"><kbd>[</kbd> <kbd>]</kbd> previous / next &nbsp;·&nbsp; <kbd>\\</kbd> hide list</div></nav>
<div id="scrim"></div>
<section id="stage" aria-label="Design preview">
<div id="bar"><button type="button" id="tog" aria-controls="nav" aria-label="Show or hide the design list" title="Show or hide the list (\\)"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>
<div id="ttl"><b>–</b><span></span></div>
<button type="button" id="prev" aria-label="Previous design" title="Previous ([)">‹</button><button type="button" id="next" aria-label="Next design" title="Next (])">›</button>
<div id="dev" role="group" aria-label="Preview width"><button type="button" data-d="desktop" aria-pressed="true">Desktop</button><button type="button" data-d="phone" aria-pressed="false">Phone</button></div>
<a id="open" href="current.html" target="_blank" rel="noopener" title="Open this design on its own"><span class="lbl">Open</span> ↗</a></div>
<div id="wrap"><iframe id="view" title="Design preview"></iframe></div>
</section>
<script>{{
const P={pages},v=document.getElementById('view'),B=document.body,narrow=matchMedia('(max-width:899px)');
let cur=null;
function store(k,x){{try{{localStorage.setItem(k,x)}}catch(e){{}}}}function load(k){{try{{return localStorage.getItem(k)}}catch(e){{return null}}}}
function show(n,push){{const i=P.findIndex(x=>x.p===n);const pg=P[i<0?0:i];cur=pg.p;
 if(!v.src.endsWith('/'+cur+'.html'))v.src=cur+'.html';
 document.querySelectorAll('.it').forEach(b=>{{const on=b.dataset.p===cur;b.toggleAttribute('aria-current',on);if(on){{b.setAttribute('aria-current','page');b.closest('details').open=true}}}});
 document.querySelector('#ttl b').textContent=pg.t;document.querySelector('#ttl span').textContent=pg.g+' · '+(P.indexOf(pg)+1)+' of '+P.length;
 heroUI();document.title=pg.t+' – design review';
 if(push&&location.hash.slice(1)!==cur)location.hash=cur;if(narrow.matches)B.classList.remove('nav-open');}}
function step(d){{const i=P.findIndex(x=>x.p===cur);show(P[(i+d+P.length)%P.length].p,true);}}
const HERO=new Set(['current','option-1b','option-1d','option-1e','option-1f','option-1g']);let hero='date';
function heroUI(){{const ok=HERO.has(cur);document.querySelectorAll('#hero button').forEach(b=>{{b.disabled=!ok;b.setAttribute('aria-pressed',String(b.dataset.h===hero))}});
 document.querySelector('#hero p').textContent=!ok?'This design has no single event to count down to.':hero==='countdown'?'Demo: counting to 7:30 PM tomorrow.':'';
 document.getElementById('open').href=cur+'.html'+(ok&&hero==='countdown'?'?view=countdown':'');if(ok&&v.contentWindow)v.contentWindow.postMessage({{hero}},'*');}}
function setHero(h){{hero=h;store('review-hero',h);heroUI();}}
v.addEventListener('load',heroUI);
document.querySelectorAll('#hero button').forEach(b=>b.addEventListener('click',()=>setHero(b.dataset.h)));
function dev(d){{B.dataset.dev=d;document.querySelectorAll('#dev button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.d===d)));store('review-dev',d);}}
function toggleNav(){{if(narrow.matches)B.classList.toggle('nav-open');else{{B.classList.toggle('nav-off');store('review-nav',B.classList.contains('nav-off')?'off':'on');}}}}
document.querySelectorAll('.it').forEach(b=>b.addEventListener('click',()=>show(b.dataset.p,true)));
document.querySelectorAll('#dev button').forEach(b=>b.addEventListener('click',()=>dev(b.dataset.d)));
document.getElementById('prev').onclick=()=>step(-1);document.getElementById('next').onclick=()=>step(1);
document.getElementById('tog').onclick=toggleNav;document.getElementById('scrim').onclick=()=>B.classList.remove('nav-open');
addEventListener('keydown',e=>{{if(e.target.closest&&e.target.closest('input,textarea,select,[contenteditable]'))return;if(e.key==='[')step(-1);if(e.key===']')step(1);if(e.key==='\\\\')toggleNav();if(e.key==='Escape')B.classList.remove('nav-open');}});
addEventListener('message',e=>{{if(e.source!==v.contentWindow||!e.data)return;if(e.data.dsw)step(e.data.dsw===']'?1:-1);}});
addEventListener('hashchange',()=>show(location.hash.slice(1)||P[0].p,false));
if(load('review-hero')==='countdown')hero='countdown';if(load('review-nav')==='off')B.classList.add('nav-off');dev(load('review-dev')==='phone'?'phone':'desktop');
show(location.hash.slice(1)||P[0].p,false);
}}</script></body></html>"""
open(f'{OUT}/index.html','w').write(shell)
print('built', sorted(os.listdir(OUT)))
