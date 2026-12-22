"""Build webinars-e.html: the calendar and the list in one. Each week shows its seven days, all the same
width, and that week's sessions sit underneath in cards that take the room they need, so any day can
hold any number of sessions. A thin line joins the chosen session to its date.
Weeks and dates come from the session list. Everything else comes from webinars-list.py.
Run from the repo root: python3 preview/webinars-listing/build-webinars-e.py"""
import re
D={};exec(open('preview/webinars-listing/webinars-list.py').read(),D);h=D['h'];B=D['B']
W,N,SPK,TOPIC,TH,title,DATE,DAYS,MON,WK,LONG,one,I,SA=(D[k] for k in ('W','N','SPK','TOPIC','TH','title','DATE','DAYS','MON','WK','LONG','one','I','SA'))
# A session alone on its row gets a wide photo: (position, size) per picture, in the order of TH.
WIDE={1:['0% 24%/100%'],2:['50% 62%/cover'],3:['100% 72%/205%'],4:['0% 60%/62% auto','100% 38%/62% auto'],5:['50% 34%/cover'],6:['60% 84%/cover'],7:['0% 66%/118%'],8:['30% 58%/cover']}
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
def photo(i):
    if i in B['PHOTO']: return f'<span class="th me"><img src="{B["PHOTO"][i]}" width="640" height="897" alt=""></span>'
    w=WIDE.get(i,['50% 50%/cover']*2);return '<span class="th">'+''.join(f'<i style="--u:url({u});--a:{p}/{z};--b:{w[k]}"></i>' for k,(u,p,z) in enumerate(TH[i]))+'</span>'
def card(i):
    n,ro=SPK[i];d=DATE[i]
    return f'''<li data-t="{TOPIC[i]}"><label class="ev"><input type="radio" name="session" value="{i+1}" form="rf"{" checked" if i==0 else ""}>{photo(i)}<u><i>{WK[d.weekday()]}</i> {d.day} {MON[d.month-1]}</u><span class="tx"><b>{title(i)}</b><strong>{n}</strong><span>{ro}</span></span></label></li>'''
def day(d):
    s=[i for i in N if DATE[i]==d];t=f'<i>{WK[d.weekday()][0]}<s>{WK[d.weekday()][1:]}</s></i>{d.day}'+(f'<small> {MON[d.month-1]}</small>' if d.day==1 else '')
    if not s: return f'<span class="da">{t}</span>'
    return f'<button type="button" class="da" data-d="{",".join(map(str,s))}" aria-pressed="false" aria-label="{d:%A}, {d.day} {LONG[d.month-1]}, {len(s)} session{"s"*(len(s)>1)}">{t}<em{" hidden" if len(s)<2 else ""}>{len(s)}</em></button>'
def weeks():
    d=DAYS[0]-one*DAYS[0].weekday();out=''
    while d<=DAYS[-1]:
        wk=[d+one*k for k in range(7)];s=sorted((i for i in N if DATE[i] in wk),key=lambda i:DATE[i]);d+=one*7
        out+=f'<div class="wr"><div class="ru">{"".join(map(day,wk))}</div><ul class="es">{"".join(map(card,s))}</ul></div>\n'
    return out
a,z=DAYS[0],DAYS[-1];span=f'{a.day} {MON[a.month-1]}{"" if a.year==z.year else f" {a.year}"} – {z.day} {MON[z.month-1]} {z.year}'
css='''
/* ---- week by week: seven equal days, with that week's sessions underneath ---- */
.wb{position:relative;padding:0 16px 6px;border-radius:22px;background:#fff;box-shadow:0 0 0 1px #EFE9E2}.wh{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:17px 6px 14px;font-size:14px;color:var(--g)}.wh b{font:600 18px/1.3 "Plus Jakarta Sans",Figtree;letter-spacing:-.02em;color:var(--ink);white-space:nowrap}
.wr{padding:11px 0 16px;border-top:1px solid #F0EAE3}.ru{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px}
.da{position:relative;display:flex;align-items:center;justify-content:center;gap:5px;height:32px;padding:0;border:0;border-radius:10px;background:none;color:#767069;font:inherit;font-size:14.500px;line-height:1;white-space:nowrap}.da i,.da s{font-style:normal;text-decoration:none}.da i{font-size:13px}.da small{font-size:inherit}
button.da{background:#FFE9EB;color:#C81E2C;font-weight:700;cursor:pointer;transition:background .2s,color .2s}button.da i{font-weight:500}.da em{display:grid;place-items:center;min-width:17px;height:17px;margin-left:2px;border-radius:9px;background:#fff;font-style:normal;font-size:11.500px}.da em[hidden]{display:none}button.da:is(:hover,.hv){background:#FFD6DA}button.da[aria-pressed=true]{background:var(--r);color:#fff}button.da[aria-pressed=true] em{color:#C81E2C}button.da:disabled{background:none;color:#767069;font-weight:400;cursor:default}.da:disabled em{display:none}
.es{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:14px 0 0;padding:0;list-style:none}.es li{min-width:0}.es li[hidden]{display:none}.es .solo{grid-column:1/-1}.wr.no .es{display:none}.wr.no{padding-bottom:12px}
.ev{position:relative;display:grid;grid-template-columns:106px minmax(0,1fr);height:100%;min-height:104px;border-radius:16px;background:#fff;box-shadow:0 0 0 1px #E9E1D8;overflow:hidden;cursor:pointer;transition:box-shadow .2s,background .2s}.ev input{position:absolute;opacity:0;pointer-events:none}.ev .th{position:relative;display:block;min-width:0;background:#F4ECE4;overflow:hidden}.ev .th i{background:var(--u) var(--a) no-repeat}
.ev .th.me{background:radial-gradient(circle at 50% 100%,#FFBAC1 50px,#FFE1E4 51px)}.ev .th.me img{position:absolute;left:50%;bottom:-32px;width:88px;height:auto;max-width:none;transform:translateX(-46%)}
.ev u{position:absolute;left:6px;top:6px;height:23px;padding:0 7px;border-radius:7px;background:#fff;font-size:12px;font-weight:700;line-height:23px;letter-spacing:-.005em;white-space:nowrap;text-decoration:none;transition:background .2s,color .2s}.ev u i{font-style:normal;font-weight:500}
.ev .tx{align-self:center;min-width:0;padding:11px 10px 12px 15px;font-size:13.500px;line-height:1.4;color:var(--g)}.tx>*{display:block}.tx b{font:600 14.500px/1.38 "Plus Jakarta Sans",Figtree;letter-spacing:-.018em;color:var(--ink);text-wrap:balance}.tx strong{margin-top:5px;font-weight:600;color:var(--ink)}
.solo .ev{grid-template-columns:calc(50% - 6px) minmax(0,1fr)}.solo .ev .th i{background:var(--u) var(--b) no-repeat}.solo .ev .tx{padding:11px 20px 12px 27px}.solo .tx b{font-size:16px}
.th i+i{clip-path:polygon(60% 0,100% 0,100% 100%,44% 100%)}
.tl{position:absolute;z-index:1;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible}.tl path{fill:none;stroke:var(--r);stroke-width:2;stroke-linejoin:round}
.wb.fx .es li{animation:ei .32s}@keyframes ei{from{opacity:0;transform:translateY(5px)}}.ev:has(:focus-visible){outline:2px solid var(--r);outline-offset:4px}
@media(hover:hover){.ev:hover{box-shadow:0 0 0 1.500px #B9AFA4}}
@media(min-width:1024px){.ev:has(:checked){background:#FFF1F2;box-shadow:0 0 0 2px var(--r)}.ev:has(:checked) u{background:var(--r);color:#fff}
/* the chosen session and its form stay in view beside the weeks */
.rt{position:sticky;top:min(20px,calc(100vh - 684px));align-self:start}.rt .nu{flex:none}}
@media(min-width:1024px) and (max-width:1239px){.wb{padding:0 14px 4px}.da{gap:4px;font-size:14px}.da i{font-size:12.500px}.es{grid-template-columns:minmax(0,1fr);gap:12px}.ev,.solo .ev{grid-template-columns:128px minmax(0,1fr);min-height:98px}.solo .ev .th i{background:var(--u) var(--a) no-repeat}.solo .ev .tx{padding:10px 16px 11px 18px}.solo .tx b{font-size:15px}}
@media(max-width:1023px){.ev .tx,.solo .ev .tx{padding-right:38px}.ev::after{content:"";position:absolute;right:18px;top:50%;width:9px;height:9px;margin-top:-5px;border:solid var(--r);border-width:2px 2px 0 0;transform:rotate(45deg)}.ev.fl2{animation:pu 1.1s}@keyframes pu{30%{box-shadow:0 0 0 2px var(--r)}}.tl{display:none}}
@media(max-width:767px){.wb{margin:0 -4px;padding:0 10px 2px;border-radius:18px}.wh{flex-wrap:wrap;gap:2px 12px;padding:16px 6px 13px;font-size:13.500px}.wh b{font-size:17px}.wr{padding:10px 0 16px}.ru{gap:2px}
.da{flex-direction:column;gap:4px;height:46px;border-radius:12px;font-size:15.500px}.da i{font-size:11.500px}.da s,.da small{display:none}.da em{position:absolute;right:-2px;top:-4px;box-shadow:0 0 0 1px #FFD0D5}
.es{grid-template-columns:minmax(0,1fr);gap:10px;margin-top:12px}.ev,.solo .ev{grid-template-columns:98px minmax(0,1fr);min-height:104px}.solo .ev .th i{background:var(--u) var(--a) no-repeat}.ev .tx,.solo .ev .tx{padding:11px 32px 12px 14px}.solo .tx b{font-size:15px}.ev::after{right:14px}}
@media(max-width:379px){.ev,.solo .ev{grid-template-columns:86px minmax(0,1fr)}.ev .tx,.solo .ev .tx{padding:11px 27px 12px 12px}.ev::after{right:12px}}
@media(max-width:359px){.ev,.solo .ev{grid-template-columns:78px minmax(0,1fr)}.ev u{left:4px;padding:0 5px;font-size:11px;letter-spacing:-.02em}.tx .nw{white-space:normal}.tx b,.solo .tx b{font-size:14px}}
@media(prefers-reduced-motion:reduce){.wb.fx .es li,.ev.fl2{animation:none}}
'''
r('</style>\n</head>',css+'</style>\n</head>')
i=h.index('<div class="pr"><div><ul class="pk"');j=h.index('</ul></div>',i)+len('</ul></div>')
h=h[:i]+f'''<div class="pr"><div><div class="wb" role="radiogroup" aria-label="Sessions, week by week"><div class="wh"><b>{span}</b><span>{len(W)} sessions, all at 7:30 PM IST</span></div>
{weeks()}<svg class="tl" aria-hidden="true"><path/></svg></div></div>'''+h[j:]
r("R=Q('.rw input')","R=Q('.ev input').sort(function(a,b){return a.value-b.value})")
i=h.index("R.forEach(function(x,i){x.addEventListener('change'");j=h.index("Q('a[href=\"#register\"]')",i)
h=h[:i]+'''function reveal(){var b=f.getBoundingClientRect();if(b.top<80||b.bottom>innerHeight-12)f.scrollIntoView({behavior:still?'auto':'smooth',block:'nearest'})}
var wb=q('.wb'),tl=q('.tl'),line=tl.querySelector('path'),weeks=Q('.wr'),days=Q('button.da'),fb=Q('.fl button'),topic='all',L=R.map(function(x){return x.closest('li')});
function ok(k){return topic==='all'||L[k].dataset.t===topic}function now(){return R.findIndex(function(x){return x.checked})}function ks(b){return b.dataset.d.split(',').map(Number).filter(ok)}
function dayOf(k){return days.filter(function(b){return b.dataset.d.split(',').indexOf(String(k))>-1})[0]}
function pick(k){R[k].checked=true;show(k);draw()}
/* two sessions to a row; one left over takes the whole row. A week with nothing to show keeps its days */
function lay(){L.forEach(function(l,k){l.hidden=!ok(k)});weeks.forEach(function(w){var v=[].filter.call(w.querySelectorAll('li'),function(l){return !l.hidden});v.forEach(function(l,i){l.classList.toggle('solo',i===v.length-1&&i%2===0)});w.classList.toggle('no',!v.length)});
days.forEach(function(b){var n=ks(b).length,e=b.querySelector('em');b.disabled=!n;e.textContent=n;e.hidden=n<2;b.setAttribute('aria-label',b.getAttribute('aria-label').replace(/\\d+ sessions?$/,n+(n===1?' session':' sessions')))})}
function draw(){var d=dayOf(now());days.forEach(function(b){b.setAttribute('aria-pressed',String(b===d&&!small.matches))});thread(true)}
/* the line from the chosen date to its card, along the gaps between the cards */
function thread(anim){if(small.matches)return;var o=wb.getBoundingClientRect(),rel=function(e){var r=e.getBoundingClientRect();return {l:r.left-o.left,r:r.right-o.left,t:r.top-o.top,b:r.bottom-o.top}},k=now(),a=rel(dayOf(k)),c=rel(L[k]),x=(a.l+a.r)/2,rows=[];
[].forEach.call(L[k].parentNode.children,function(l){if(l.hidden)return;var p=rel(l),w=rows[rows.length-1];if(w&&Math.abs(w[0].t-p.t)<4)w.push(p);else rows.push([p])});
var n=rows.findIndex(function(w){return Math.abs(w[0].t-c.t)<4}),y=(a.b+rows[0][0].t)/2,pts=[[x,a.b],[x,y]],at=function(v){return Math.max(c.l+28,Math.min(v,c.r-28))},side=rows.slice(0,n).some(function(w){return w.length<2});
if(side){var s=c.l-7,m=(c.t+c.b)/2;pts.push([s,y],[s,m],[c.l-1,m])}else{for(var i=0;i<n;i++){x=(rows[i][0].r+rows[i][1].l)/2;pts.push([x,y]);y=(rows[i][0].b+rows[i+1][0].t)/2;pts.push([x,y])}x=at(x);pts.push([x,y],[x,c.t-1])}
pts=pts.filter(function(p,i){return !i||Math.abs(p[0]-pts[i-1][0])+Math.abs(p[1]-pts[i-1][1])>.5});
var dd='M'+pts[0],j=1;for(;j<pts.length;j++){var p=pts[j],b=pts[j-1],z=pts[j+1];if(!z){dd+='L'+p;break}var A=Math.hypot(p[0]-b[0],p[1]-b[1]),C=Math.hypot(z[0]-p[0],z[1]-p[1]),R2=Math.min(7,A/(j>1?2:1),C/(j<pts.length-2?2:1));dd+='L'+[p[0]+(b[0]-p[0])*R2/A,p[1]+(b[1]-p[1])*R2/A]+'Q'+p+' '+[p[0]+(z[0]-p[0])*R2/C,p[1]+(z[1]-p[1])*R2/C]}
line.setAttribute('d',dd);if(anim&&!still&&line.animate){var len=line.getTotalLength();line.animate([{strokeDasharray:len+' '+len,strokeDashoffset:len},{strokeDasharray:len+' '+len,strokeDashoffset:0}],{duration:380,easing:'cubic-bezier(.3,.7,.3,1)'})}}
R.forEach(function(x,i){var b=dayOf(i),l=L[i];x.addEventListener('change',function(){show(i);draw()});x.addEventListener('click',function(){if(small.matches){show(i);open(x)}else reveal()});l.addEventListener('mouseenter',function(){b.classList.add('hv')});l.addEventListener('mouseleave',function(){b.classList.remove('hv')})});
/* a date chooses its session, or the next one when the day has several */
days.forEach(function(b){b.addEventListener('click',function(){var s=ks(b);if(!small.matches){pick(s[(s.indexOf(now())+1)%s.length]);reveal();return}if(s.length<2){pick(s[0]);open(b);return}
var r=L[s[0]].getBoundingClientRect();if(r.bottom+r.height>innerHeight)L[s[0]].scrollIntoView({behavior:still?'auto':'smooth',block:'center'});s.forEach(function(k){var e=L[k].firstElementChild;e.classList.remove('fl2');void e.offsetWidth;e.classList.add('fl2')})})});
/* if the chosen session is filtered out, the first one that matches is chosen */
fb.forEach(function(b){b.addEventListener('click',function(){topic=b.dataset.t;fb.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});lay();wb.classList.remove('fx');void wb.offsetWidth;wb.classList.add('fx');var m=R.map(function(x,k){return k}).filter(ok);if(!ok(now()))pick(m[0]);else draw();var s=m.length+(m.length===1?' session':' sessions');q('#fn').textContent='Showing '+s;q('.wh>span').textContent=s+(m.length===1?', at':', all at')+' 7:30 PM IST'})});
lay();draw();if(window.ResizeObserver)new ResizeObserver(function(){thread()}).observe(wb);small.addEventListener('change',draw);
'''+h[j:]
open('webinars-e.html','w').write(h);print('webinars-e.html',len(h))
