"""Build webinars-b.html: the sessions as a calendar, with the chosen one's card and form beside it.
A switch turns the calendar into a list; the page opens on the calendar.
Dates, weeks and day counts come from the session list, so new sessions place themselves: give each
one a short name in SHORT. Everything else comes from webinars-list.py.
Run from the repo root: python3 preview/webinars-listing/build-webinars-b.py"""
import re,datetime
D={};exec(open('preview/webinars-listing/webinars-list.py').read(),D);h=D['h'];B=D['B']
W,I,N,SPK,title,thumb=(D[k] for k in ('W','I','N','SPK','title','thumb'))
# A short name per session, and a different photo crop where the small picture doesn't suit a tile
SHORT=['Save 60% abroad','Study on a budget','Zero tuition in Italy','2027 intakes','USA vs Germany','Master’s in the UK','Ace your SOP','Education loans','Post-study work']
TILE={3:[(I+'campus.jpg','97% 60%','auto 118%')],7:[(I+'campus.jpg','4% 64%','190%')]}
D['TH'].update(TILE)
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];WK=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
LONG=['January','February','March','April','May','June','July','August','September','October','November','December']
def date(w):
    m,d,y=re.match(r"(\w+) (\d+)\w* ’(\d+)$",w[4]).groups();return datetime.date(2000+int(y),MON.index(m)+1,int(d))
DATE=[date(w) for w in W];DAYS=sorted(set(DATE));one=datetime.timedelta(days=1)
assert all(WK[d.weekday()]==w[3].split(', ')[1] for d,w in zip(DATE,W)),'a weekday does not match its date'
def cell(d,first):
    s=[i for i in N if DATE[i]==d]
    if not s:
        m=f'<small> {MON[d.month-1]}</small>' if d.day==1 else '';return f'<div class="dy" aria-hidden="true"><em>{d.day}{m}</em></div>'
    sh=f'{WK[d.weekday()]}, {d.day} {MON[d.month-1]}';nm=f'{d:%A}, {d.day} {LONG[d.month-1]}';ts=''.join(f'<button type="button" class="ti" data-k="{i}" data-n="{sh}" aria-pressed="false" aria-label="{nm}: {title(i).replace(chr(60)+"span class="+chr(34)+"nw"+chr(34)+chr(62),"").replace("</span>","")}, with {SPK[i][0]}, {SPK[i][1]}"><u>{d.day}</u>{thumb(i)}<b>{SHORT[i]}</b><span class="sn">{SPK[i][0]}</span></button>' for i in s)
    return f'<div class="dy"><button type="button" class="pd" data-d="{",".join(map(str,s))}" data-n="{sh}" aria-pressed="false" aria-label="{nm}, {len(s)} session{"s"*(len(s)>1)}">{d.day}<span>{"<i></i>"*len(s)}</span></button>{ts}</div>'
def calendar():
    d=DAYS[0]-one*DAYS[0].weekday();out='';rows=[]
    while d<=DAYS[-1]:
        wk=[d+one*k for k in range(7)];rows.append(max(1,max(DATE.count(x) for x in wk)));out+='<div class="wk">'+''.join(cell(x,DAYS[0]) for x in wk)+'</div>';d+=one*7
    # weekdays that never have a session get a slim column, so the others have room for the speaker's name
    col=' '.join('minmax(0,1fr)' if any(x.weekday()==k for x in DAYS) else 'minmax(0,var(--e))' for k in range(7))
    a,z=DAYS[0],DAYS[-1];span=f'{a.day} {MON[a.month-1]}{"" if a.year==z.year else f" {a.year}"} – {z.day} {MON[z.month-1]} {z.year}'
    return f'''<div class="cal" role="group" aria-label="Sessions by date" style="--c:{col}"><div class="ch"><b>{span}</b><span>{len(W)} sessions<span class="wo">, all at 7:30 PM IST</span></span></div>
<div class="wd" aria-hidden="true">{"".join(f"<span>{x[0]}<i>{x[1:]}</i></span>" for x in WK)}</div><div class="wks" style="grid-template-rows:{" ".join(f"{.06+.94*n:.2f}fr" for n in rows)}">{out}</div></div><div class="tp" aria-hidden="true" hidden><p class="tw"></p><b></b><p class="ts"></p><p class="ct"></p></div><p class="dh" hidden></p>'''
css='''
/* ---- the same sessions as a calendar ---- */
.lh>*,.ctl,.ctl>*{min-width:0}.ctl{display:flex;align-items:center;justify-content:space-between;gap:20px;margin-top:26px}.lh .ctl .fl{margin-top:0}
.sw{display:flex;flex:none;gap:3px;padding:4px;border-radius:12px;background:#F5EFE8}.sw button{display:inline-flex;align-items:center;justify-content:center;gap:7px;height:36px;padding:0 13px;border:0;border-radius:9px;background:none;color:var(--g);font:inherit;font-size:14px;font-weight:600;white-space:nowrap;cursor:pointer;transition:background .2s,color .2s}.sw svg{width:17px;height:17px;transition:color .2s}.sw button:hover{color:var(--ink)}.sw button[aria-pressed=true]{background:#fff;color:var(--ink);box-shadow:0 1px 3px rgba(80,55,35,.16)}.sw button[aria-pressed=true] svg{color:var(--r)}
.pr>div:first-child{display:flex;flex-direction:column}.cal[hidden],.dh[hidden],.pk[hidden]{display:none}.cal{display:flex;flex-direction:column;flex:1;border-radius:22px;background:#fff;box-shadow:0 0 0 1px #EFE9E2;overflow:hidden;animation:ci .3s}@keyframes ci{from{opacity:0}}
.ch{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:16px 22px 11px;font-size:14px;color:var(--g)}.ch b{font:600 18px/1.3 "Plus Jakarta Sans",Figtree;letter-spacing:-.02em;color:var(--ink);white-space:nowrap}
.cal{--e:.45fr}.wd,.wk{display:grid;grid-template-columns:var(--c)}.wd>span{padding:0 0 8px 12px;font-size:13px;font-weight:500;color:var(--g)}.wd i{font-style:normal}.wks{flex:1;display:grid}
.dy{position:relative;display:grid;gap:6px;min-width:0;padding:6px;border-top:1px solid #F0EAE3;border-left:1px solid #F0EAE3}.dy:first-child{border-left:0}.dy:nth-child(n+6){background:#FCFAF7}.dy em{position:absolute;left:12px;top:10px;font-style:normal;font-size:14px;line-height:1.2;color:#767069}.dy small{font-size:inherit}
.ti{position:relative;display:flex;flex-direction:column;min-width:0;min-height:0;padding:0;border:0;border-radius:11px;background:#fff;color:var(--ink);box-shadow:0 0 0 1px #E9E1D8;font:inherit;text-align:left;overflow:hidden;cursor:pointer;transition:box-shadow .2s,background .2s,opacity .25s}.ti .th{position:relative;display:block;flex:1;width:100%;min-height:39px;background:#F4ECE4;overflow:hidden}.ti .th.me{background:radial-gradient(circle at 60% 90%,#FFBAC1 38px,#FFE1E4 39px)}.th.me img{position:absolute;left:50%;transform:translateX(-46%);height:auto;max-width:none}.ti .th.me img{width:60px;top:2px}
.ti u{position:absolute;z-index:1;left:5px;top:5px;display:grid;place-items:center;min-width:24px;height:22px;padding:0 6px;border-radius:6px;background:#fff;text-decoration:none;font-size:13px;font-weight:700;line-height:1;transition:background .2s,color .2s}.ti b{display:block;padding:5px 7px 6px;font:600 12.5px/1.25 "Plus Jakarta Sans",Figtree;letter-spacing:-.018em;text-wrap:balance}.ti b{padding-bottom:0}.ti .sn{display:block;padding:1px 7px 7px;font-size:12px;line-height:1.3;letter-spacing:-.008em;color:var(--g)}
/* hovering a session shows the rest of its details, over the quiet days beside it */
.pr>div:first-child{position:relative}.tp{position:absolute;z-index:5;width:254px;padding:15px 17px 16px;border-radius:14px;background:#fff;box-shadow:0 0 0 1px #E9E1D8,0 18px 36px -14px rgba(80,55,35,.34);pointer-events:none;opacity:0;transform:translate(var(--x,0),var(--v,0));transition:opacity .16s,transform .2s}.tp[hidden]{display:none}.tp.up{opacity:1;transform:none}.tp::after{content:"";position:absolute;width:12px;height:12px;background:#fff;transform:rotate(45deg)}.tp:is(.l,.r)::after{top:var(--p);margin-top:-6px}.tp:is(.a,.b)::after{left:var(--p);margin-left:-6px}.tp.l{--x:6px}.tp.r{--x:-6px}.tp.b{--v:-6px}.tp.a{--v:6px}.tp.l::after{right:-6px;box-shadow:1px -1px 0 #E9E1D8}.tp.r::after{left:-6px;box-shadow:-1px 1px 0 #E9E1D8}.tp.b::after{top:-6px;box-shadow:-1px -1px 0 #E9E1D8}.tp.a::after{bottom:-6px;box-shadow:1px 1px 0 #E9E1D8}
.tp p{margin:0}.tp .tw{font-size:13.5px;font-weight:600;color:var(--rt)}.tp>b{display:block;margin-top:6px;font:600 16px/1.36 "Plus Jakarta Sans",Figtree;letter-spacing:-.018em;text-wrap:balance}.tp .ts{margin-top:8px;font-size:14px;line-height:1.4;color:var(--g)}.tp .ts strong{display:block;font-weight:600;color:var(--ink)}.tp .ct{margin-top:12px}
.ti:hover{box-shadow:0 0 0 1.500px #B9AFA4}.ti[aria-pressed=true]{box-shadow:0 0 0 2px var(--r);background:#FFF1F2}.ti[aria-pressed=true] u{background:var(--r);color:#fff}.ti:disabled{opacity:.24;cursor:default;box-shadow:0 0 0 1px #E9E1D8}
.pd{position:relative;display:none;place-items:center;align-content:center;gap:4px;width:42px;height:44px;padding:0;border:0;border-radius:12px;background:#FFE9EB;color:#C81E2C;font:inherit;font-size:16px;font-weight:700;line-height:1;cursor:pointer;transition:background .2s,color .2s}.pd span{display:flex;gap:3px}.pd i{width:5px;height:5px;border-radius:50%;background:currentColor}.pd i[hidden]{display:none}.pd:hover{background:#FFD9DD}.pd[aria-pressed=true]{background:var(--r);color:#fff}.pd:disabled{background:none;color:#767069;font-weight:400;cursor:default}.pd:disabled span{display:none}
.dh{margin:26px 0 10px;font:600 17px/1.3 "Plus Jakarta Sans",Figtree;letter-spacing:-.018em}.dh span{margin-left:8px;font:500 14px/1.3 Figtree,sans-serif;letter-spacing:0;color:var(--g)}
@media(min-width:1440px){.ctl{width:calc(100% - 428px)}}
@media(max-width:1439px){.cal{--e:.3fr}.dy small{display:none}.wd>span{padding-left:10px}.dy em{left:10px}.ti b{padding:5px 6px 0;font-size:12px;letter-spacing:-.024em}.ti .sn{padding:1px 6px 6px;letter-spacing:-.014em}}
/* beside the form, the numbers become a strip under both */
@media(min-width:1024px){.cv .pn{display:flex;flex-direction:column}.cv .vw{flex:1 0 252px}.pr.cv{row-gap:24px}.cv .rt{display:contents}.cv .nu{grid-column:1/-1;display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;padding:26px 32px}.cv .nu>p,.cv .nu>p b{display:block}.cv .nu dl{grid-template-columns:repeat(4,auto);justify-content:space-between;margin:0 0 0 56px;padding:0 56px;border:solid #34363D;border-width:0 1px}.cv .nu .wn{display:block;margin:0;padding:4px 0 4px 40px;border:0;line-height:1.5}.cv .wn span{display:block}}
@media(min-width:1024px) and (max-width:1239px){.cv .nu{padding:24px}.cv .nu dl{column-gap:12px;margin-left:24px;padding:0 24px}.cv .nu .wn{padding-left:24px}.dy{padding:4px}.wo{display:none}}
/* too narrow for photo tiles: marked days, with the chosen day's sessions listed below */
@media(max-width:767px),(min-width:1024px) and (max-width:1163px){.cal{flex:none;padding:0 8px 12px;border-radius:18px}.ch{padding:16px 10px 12px;font-size:13.5px}.ch b{font-size:17px}.wo,.wd i{display:none}.wd>span{padding:0 0 6px;text-align:center}.wks{display:block}.wd,.wk{grid-template-columns:repeat(7,minmax(0,1fr))}.tp{display:none}.dy{place-items:center;height:50px;padding:0;border:0;background:none!important}.dy em{position:static;font-size:15.5px}.dy small,.ti,.cv .dt{display:none}.pd{display:grid}}
@media(max-width:1023px){.sw button{height:40px}.cv .dt{display:none}.cv .tt{grid-area:1/2/3/3;align-self:center;margin:0}.cv .tt i{display:inline}}
@media(max-width:899px){.ctl{flex-direction:column-reverse;align-items:flex-start;gap:14px}}
@media(max-width:767px){.ctl{align-items:stretch;margin-top:20px}.sw button{flex:1;height:42px;font-size:15px}}
'''
r('</style>\n</head>',css+'</style>\n</head>')
ic=lambda p:B['sv'](p,'',2)
fl=re.search(r'<div class="fl".*?</div>',h,re.S).group(0)
r(fl,f'''<div class="ctl">{fl}<div class="sw" role="group" aria-label="Show sessions as"><button type="button" data-v="list" aria-pressed="false">{ic('<path d="M9 6h11M9 12h11M9 18h11M4.500 6h.01M4.500 12h.01M4.500 18h.01"/>')}List</button><button type="button" data-v="cal" aria-pressed="true">{ic('<rect x="3.500" y="5" width="17" height="15.500" rx="3"/><path d="M3.500 10h17M8 3v4M16 3v4"/>')}Calendar</button></div></div>''')
r('<div class="pr"><div><ul class="pk"',f'<div class="pr"><div>{calendar()}<ul class="pk"')
i=h.index("R.forEach(function(x,i){x.addEventListener('change'");j=h.index("Q('a[href=\"#register\"]')",i)
h=h[:i]+'''function reveal(){var b=f.getBoundingClientRect();if(b.top<80||b.bottom>innerHeight-12)f.scrollIntoView({behavior:still?'auto':'smooth',block:'nearest'})}
R.forEach(function(x,i){x.addEventListener('change',function(){show(i);draw()});x.addEventListener('click',function(){if(small.matches){show(i);open(x)}else reveal()})});
/* list or calendar, with the topic filter applied to both. "few" is the calendar without photo tiles:
   there, a day's sessions are listed under it. The chosen session stays chosen in either view */
var few=matchMedia('(max-width:767px),(min-width:1024px) and (max-width:1163px)'),G=q('.pr'),K=q('.pk'),cal=q('.cal'),dh=q('.dh'),tiles=Q('.ti'),days=Q('.pd'),fb=Q('.fl button'),sw=Q('.sw button'),topic='all',view='cal',L=R.map(function(x){return x.closest('li')});
function ok(k){return topic==='all'||L[k].dataset.t===topic}function now(){return R.findIndex(function(x){return x.checked})}function ks(b){return b.dataset.d.split(',').map(Number).filter(ok)}
function pick(k){R[k].checked=true;show(k);draw()}
function draw(){var c=now(),on=view==='cal',day=on&&few.matches&&days.filter(function(b){return b.dataset.d.split(',').indexOf(String(c))>-1})[0];
G.classList.toggle('cv',on);cal.hidden=!on;K.hidden=on&&!day;dh.hidden=!day;
L.forEach(function(l,k){l.hidden=!ok(k)||!!day&&ks(day).indexOf(k)<0});
tiles.forEach(function(t){var k=+t.dataset.k;t.disabled=!ok(k);t.setAttribute('aria-pressed',String(k===c))});
days.forEach(function(b){var n=ks(b).length;b.disabled=!n;b.setAttribute('aria-pressed',String(b===day));[].forEach.call(b.querySelectorAll('i'),function(e,i){e.hidden=i>=n})});
if(day){var n=ks(day).length;dh.textContent=day.dataset.n;dh.insertAdjacentHTML('beforeend',' <span>'+n+(n===1?' session':' sessions')+'</span>')}
sw.forEach(function(b){b.setAttribute('aria-pressed',String((b.dataset.v==='cal')===on))})}
/* details on hover or keyboard focus; the chosen session's are already in the panel */
var tp=q('.tp'),tt,box=tp.parentNode,mouse=matchMedia('(hover:hover)').matches;
function tip(t){clearTimeout(tt);var k=+t.dataset.k;if(few.matches||k===now())return;var n=L[k].querySelector('.tt'),s=[].slice.call(n.children).pop(),c=T[k].querySelector('.ct');
tp.querySelector('.tw').textContent=t.dataset.n+' · 7:30 PM IST';tp.querySelector('b').textContent=n.querySelector('b').textContent;var p=tp.querySelector('.ts');p.textContent='';p.appendChild(document.createElement('strong')).textContent=s.firstChild.textContent;p.appendChild(document.createTextNode(s.querySelector('i').textContent.replace(/^ · /,'')));tp.querySelector('.ct').innerHTML=c.innerHTML;
tp.hidden=false;
/* beside, below or above the session: wherever it hides the least of the other sessions */
var o=box.getBoundingClientRect(),w=tp.offsetWidth,g=tp.offsetHeight,rel=function(e){var r=e.getBoundingClientRect();return {l:r.left-o.left,r:r.right-o.left,t:r.top-o.top,b:r.bottom-o.top}},a=rel(t),O=tiles.filter(function(x){return x!==t}).map(rel),best;
[['r',a.r+13,a.t-6],['l',a.l-w-13,a.t-6],['b',a.l,a.b+13],['b',a.r-w,a.b+13],['a',a.l,a.t-g-13],['a',a.r-w,a.t-g-13]].forEach(function(c){var x=c[1],y=c[2];if(c[0]==='r'||c[0]==='l')y=Math.max(8,Math.min(y,o.height-g-8));if(x<4||y<4||x+w>o.width-4||y+g>o.height-4)return;
var hid=O.reduce(function(s,r){return s+Math.max(0,Math.min(x+w,r.r)-Math.max(x,r.l))*Math.max(0,Math.min(y+g,r.b)-Math.max(y,r.t))},0);if(!best||hid<best.hid-60)best={s:c[0],x:x,y:y,hid:hid}});
if(!best){tp.hidden=true;return}var side=best.s==='r'||best.s==='l',m=function(v,z){return Math.max(22,Math.min(v,z-22))+'px'};tp.className='tp '+best.s;tp.style.left=best.x+'px';tp.style.top=best.y+'px';
tp.style.setProperty('--p',side?m(a.t+Math.min((a.b-a.t)/2,46)-best.y,g):m((a.l+a.r)/2-best.x,w));void tp.offsetWidth;tp.classList.add('up')}
function untip(){clearTimeout(tt);tp.classList.remove('up');tt=setTimeout(function(){tp.hidden=true},180)}
tiles.forEach(function(t){if(mouse){t.addEventListener('mouseenter',function(){clearTimeout(tt);tt=setTimeout(function(){tip(t)},tp.hidden?140:0)});t.addEventListener('mouseleave',untip)}t.addEventListener('focus',function(){if(t.matches(':focus-visible'))tip(t)});t.addEventListener('blur',untip)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')untip()});
tiles.forEach(function(t){t.addEventListener('click',function(){untip();pick(+t.dataset.k);if(small.matches)open(t);else reveal()})});
days.forEach(function(b){b.addEventListener('click',function(){pick(ks(b)[0])})});
sw.forEach(function(b){b.addEventListener('click',function(){view=b.dataset.v;draw()})});few.addEventListener('change',draw);
/* if the chosen session is filtered out, the first one that matches is chosen */
fb.forEach(function(b){b.addEventListener('click',function(){topic=b.dataset.t;fb.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});var m=R.map(function(x,k){return k}).filter(ok);if(!ok(now()))pick(m[0]);else draw();q('#fn').textContent='Showing '+m.length+(m.length===1?' session':' sessions')})});
draw();
'''+h[j:]
open('webinars-b.html','w').write(h);print('webinars-b.html',len(h))
