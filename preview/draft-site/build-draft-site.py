"""Build the review-only draft site: a shell page (index.html) with a version
switcher that shows each design in a frame, plus a locked copy of every design.
Run from the repo root: python3 preview/draft-site/build-draft-site.py"""
import re, os
OUT='preview/draft-site'
GROUPS=[('Live',[('index.html','current','Current design')]),
 ('Option 1 hero + takeaways',[('option-1.html','option-1','Option 1 · Numbered row takeaways'),('option-1a.html','option-1a','Option 1A · Overlapping card'),('option-1b.html','option-1b','Option 1B · Dark tile grid'),('option-1c.html','option-1c','Option 1C · Journey timeline'),('option-1d.html','option-1d','Option 1D · Photo + checklist')]),
 ('Earlier iterations',[('iteration-1.html','iteration-1','Iteration 1 · First build from the PDF'),('iteration-2.html','iteration-2','Iteration 2 · Serif-accent redesign'),('iteration-3.html','iteration-3','Iteration 3 · Photo-led with glass hero'),('iteration-4.html','iteration-4','Iteration 4 · Editorial full-bleed hero'),('iteration-5.html','iteration-5','Iteration 5 · v2 on upGrad styles')])]
LOCK='''<style>form :is(input,select,textarea,button)[disabled]{opacity:.55;cursor:not-allowed}.draft-note{margin:0 0 12px;padding:10px 12px;border-radius:8px;background:#FCF0F1;color:#9c1c27;font:500 13px/1.4 system-ui,-apple-system,sans-serif}</style>
<script>(function(){
function lock(){document.querySelectorAll('form').forEach(function(f){if(f.dataset.locked)return;f.dataset.locked=1;
f.querySelectorAll('input,select,textarea,button[type=submit],button:not([type])').forEach(function(e){e.disabled=true});
f.querySelectorAll('button[type=submit],button:not([type])').forEach(function(b){b.textContent='Registration off in draft'});
var n=document.createElement('p');n.className='draft-note';n.textContent='Registration is turned off in this draft, so nothing you type is sent or saved. The speaker shown is a sample.';f.insertBefore(n,f.firstChild);});}
document.addEventListener('submit',function(e){e.preventDefault();e.stopImmediatePropagation();},true);
function mb(){var m=document.getElementById('mbar');if(!m)return;var f=function(){parent.postMessage({mbar:!m.hidden},'*')};new MutationObserver(f).observe(m,{attributes:true,attributeFilter:['hidden']});f();}
function boot(){lock();mb();}
if(document.readyState!=='loading')boot();else document.addEventListener('DOMContentLoaded',boot);
document.addEventListener('keydown',function(e){if(e.target.closest&&e.target.closest('input,textarea,select,[contenteditable]'))return;if(e.key==='['||e.key===']')parent.postMessage({dsw:e.key},'*');});
})();</script>'''
BAR='<div id="draft-bar" role="note"><b>Design draft – not a live page.</b> Registration is turned off and nothing you type is sent or saved. The speaker name and photo are samples, for review only.</div>'
for _,g in GROUPS:
  for src,name,_ in g:
    h=open(src).read()
    h=re.sub(r'<!-- design-switcher.*?<!-- /design-switcher -->\n?','',h,flags=re.S)
    h=h.replace('</head>',LOCK+'</head>',1)
    open(f'{OUT}/{name}.html','w').write(h)
opts=''.join(f'<optgroup label="{gl}">'+''.join(f'<option value="{n}">{t}</option>' for _,n,t in g)+'</optgroup>' for gl,g in GROUPS)
shell=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Scholarship webinar page – design draft</title>
<meta name="claude:search" content="A review draft of a study-abroad scholarship webinar landing page. A dropdown in the bottom-right corner switches between the current design, the Option 1 hero with five Key Takeaways variations, and five earlier iterations. Registration is turned off in every version.">
<style>
*{{box-sizing:border-box}}html,body{{margin:0;height:100%;background:#fff}}
body{{display:flex;flex-direction:column;height:100dvh}}
#draft-bar{{flex:none;background:#141414;color:#fff;font:500 13px/1.45 system-ui,-apple-system,'Segoe UI',sans-serif;padding:9px 16px;text-align:center}}#draft-bar b{{color:#FF8A95}}
#view{{flex:1;width:100%;min-height:0;border:0;display:block}}
#dsw{{position:fixed;right:16px;bottom:16px;z-index:10;display:flex;align-items:center;gap:8px;background:#141414;color:#fff;border-radius:12px;padding:6px 6px 6px 14px;box-shadow:0 10px 30px rgba(0,0,0,.25);font:600 13px/1 system-ui,-apple-system,'Segoe UI',sans-serif}}
#dsw label{{white-space:nowrap;opacity:.7;font-weight:500}}
#dsw select{{appearance:none;-webkit-appearance:none;background:#2a2a2a url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 6l4 4 4-4' fill='none' stroke='%23fff' stroke-width='2'/%3E%3C/svg%3E") no-repeat right 10px center/14px;color:#fff;border:0;border-radius:8px;padding:0 32px 0 12px;height:36px;font:600 14px/1.2 system-ui,-apple-system,'Segoe UI',sans-serif;cursor:pointer;max-width:62vw}}
#dsw select:focus-visible,#dsw button:focus-visible{{outline:2px solid #EE2C3C;outline-offset:2px}}
#dsw .nav{{display:flex;gap:4px}}#dsw button{{width:36px;height:36px;border-radius:8px;border:0;background:#2a2a2a;color:#fff;cursor:pointer;font-size:16px}}#dsw button:hover{{background:#EE2C3C}}
@media(max-width:767px){{#dsw{{left:8px;right:8px;bottom:12px;transition:bottom .2s}}#dsw.up{{bottom:84px}}#dsw{{justify-content:space-between;padding-left:6px}}#dsw label{{display:none}}#dsw select{{flex:1;width:0;min-width:0;max-width:none;text-overflow:ellipsis}}}}
</style></head><body>
<iframe id="view" title="Design preview" src="current.html"></iframe>
<div id="dsw" role="region" aria-label="Design version switcher"><label for="dsw-s">Design</label><select id="dsw-s">{opts}</select><span class="nav"><button type="button" data-d="-1" aria-label="Previous design">‹</button><button type="button" data-d="1" aria-label="Next design">›</button></span></div>
<script>{{
const s=document.getElementById('dsw-s'),v=document.getElementById('view'),names=[...s.options].map(o=>o.value);
function show(n,push){{if(!names.includes(n))n='current';s.value=n;if(!v.src.endsWith('/'+n+'.html'))v.src=n+'.html';if(push&&location.hash.slice(1)!==n)location.hash=n;}}
function step(d){{show(names[(names.indexOf(s.value)+d+names.length)%names.length],true);}}
s.addEventListener('change',()=>show(s.value,true));
document.querySelectorAll('#dsw button').forEach(b=>b.addEventListener('click',()=>step(+b.dataset.d)));
addEventListener('keydown',e=>{{if(e.target.closest('input,textarea,select'))return;if(e.key==='[')step(-1);if(e.key===']')step(1);}});
addEventListener('message',e=>{{if(e.source!==v.contentWindow||!e.data)return;if(e.data.dsw)step(e.data.dsw===']'?1:-1);if('mbar' in e.data)document.getElementById('dsw').classList.toggle('up',!!e.data.mbar);}});
v.addEventListener('load',()=>document.getElementById('dsw').classList.remove('up'));
addEventListener('hashchange',()=>show(location.hash.slice(1)||'current',false));
show(location.hash.slice(1)||'current',false);
}}</script></body></html>'''
open(f'{OUT}/index.html','w').write(shell)
print('built', sorted(os.listdir(OUT)))
