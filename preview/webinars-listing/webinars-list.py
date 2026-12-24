"""The session list with the chosen session's card and form beside it; it writes no page itself.
build-webinars-b.py uses it as the calendar page's list view. Below 1024px the card and form open as
a sheet when a session is tapped. Hero and footer come from build-webinars-c.py, the rest from
webinars-base.py."""
import re,datetime
src=open('preview/webinars-listing/build-webinars-c.py').read();C={};exec(src[:src.index('# ---- from here on: only webinars-c.html ----')],C);h=C['h'];B=C['B']
W,SPK,TOPIC,COUNT,PAGE,I,SA=(B[k] for k in ('W','SPK','TOPIC','COUNT','PAGE','I','SA'))
# In a list the second session can't share the first one's title, so it uses its own headline.
NAME={1:'Study Abroad Without Burning a Hole in Your Pocket'}
# Small picture per session: (file, position, size)
TH={1:[(I+'hero.jpg','0% 47%','270%')],2:[(SA+'italy.webp','40% 55%','cover')],3:[(I+'campus.jpg','97% 60%','auto 118%')],4:[(SA+'usa.webp','50% 55%','cover'),(SA+'germany.webp','50% 45%','cover')],
 5:[(SA+'uk.webp','80% 40%','cover')],6:[(I+'teen.jpg','88% 86%','205%')],7:[(I+'campus.jpg','4% 64%','190%')],8:[(I+'town.jpg','22% 66%','165%')]}
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
def day(pd):
    d,w=pd.split(', ');return f'{w}, {int(d[:2])} {d.split()[1]}'
title=lambda i:NAME.get(i,W[i][2]).replace('1-Year Degree Worth It?','<span class="nw">1-Year Degree Worth It?</span>')
def thumb(i):
    if i in B['PHOTO']: return f'<span class="th me"><img src="{B["PHOTO"][i]}" width="640" height="897" alt=""></span>'
    return '<span class="th">'+''.join(f'<i style="background:url({u}) {p}/{z} no-repeat"></i>' for u,p,z in TH[i])+'</span>'
def row(i):
    n,ro=SPK[i];return f'''<li data-t="{TOPIC[i]}"><label class="rw"><input type="radio" name="session" value="{i+1}" form="rf"{" checked" if i==0 else ""}>{thumb(i)}<span class="tt"><b>{title(i)}</b><span>{n}<i> · {ro}</i></span></span><span class="dt">{day(W[i][3])}</span></label></li>'''
def pic(i):
    b=B['card'](i,W[i]);b=b[b.index('<div class="bn"'):b.index('<div class="bd">')].strip()
    return f'<div class="vi{" pe" if i in B["PHOTO"] else ""}{" on" if i==0 else ""}">{b}</div>'
def info(i):
    more=f'<a href="{PAGE[i]}">View details ›</a>' if i in PAGE else ''
    return f'<div{" class=on" if i==0 else ""}><div class="yl"><p class="ct">{B["FIRE"]}{COUNT[i]} registered</p>{more}</div><h3>{title(i)}</h3></div>'
N=range(len(W))
# Dates, read from the session list
MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];WK=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
LONG=['January','February','March','April','May','June','July','August','September','October','November','December']
def date(w):
    m,d,y=re.match(r"(\w+) (\d+)\w* ’(\d+)$",w[4]).groups();return datetime.date(2000+int(y),MON.index(m)+1,int(d))
DATE=[date(w) for w in W];DAYS=sorted(set(DATE));one=datetime.timedelta(days=1)
assert all(WK[d.weekday()]==w[3].split(', ')[1] for d,w in zip(DATE,W)),'a weekday does not match its date'
css='''
/* ---- layout D: pick and register ---- */
.pr{display:grid;grid-template-columns:minmax(0,1fr) 384px;gap:44px;margin-top:26px}.pr>div{min-width:0}
.pk{margin:0;padding:0;list-style:none}.pk li{position:relative}.pk li[hidden]{display:none}.pk li::before{content:"";position:absolute;left:20px;right:20px;top:0;height:1px;background:var(--line);transition:opacity .2s}
.rw{position:relative;display:grid;grid-template-columns:20px 104px minmax(0,1fr) auto;align-items:center;column-gap:20px;min-height:100px;padding:14px 20px;border-radius:16px;cursor:pointer;transition:background .2s,box-shadow .2s}
.rw input{appearance:none;-webkit-appearance:none;width:20px;height:20px;margin:0;border:1.500px solid #CBC1B6;border-radius:50%;background:#fff;cursor:pointer;transition:border-width .18s,border-color .18s}.rw input:checked{border:6px solid var(--r)}.wv .rw input:focus-visible{outline:0}.rw:has(:focus-visible){outline:2px solid var(--r);outline-offset:3px}
.pk .th{position:relative;height:72px;border-radius:12px;background:#F4ECE4;overflow:hidden}.th i{position:absolute;inset:0}.th i+i{clip-path:polygon(60% 0,100% 0,100% 100%,44% 100%)}.th i:first-child:not(:only-child){clip-path:polygon(0 0,57% 0,41% 100%,0 100%)}
.th.me{background:radial-gradient(circle at 62% 86%,#FFBAC1 46px,#FFE1E4 47px)}.th.me img{position:absolute;left:50%;top:4px;width:94px;height:auto;max-width:none;transform:translateX(-46%)}
.tt b{display:block;font:600 17px/1.36 "Plus Jakarta Sans",Figtree;letter-spacing:-.018em;text-wrap:balance}.tt i{font-style:normal}.tt>span{display:block;margin-top:4px;font-size:14px;line-height:1.4;color:var(--g)}.dt{font-size:15px;font-weight:600;letter-spacing:-.005em;white-space:nowrap}
/* the chosen session and its form */
.rt{display:flex;flex-direction:column;gap:20px}.pn{position:relative;border-radius:22px;background:#fff;box-shadow:0 0 0 1px #EFE9E2,0 26px 48px -34px rgba(80,55,35,.4);overflow:hidden;scroll-margin:20px}.sh{display:none}
.vw{position:relative;height:252px;background:#F8F2EB;overflow:hidden}.vi{position:absolute;inset:0;opacity:0;visibility:hidden;transition:opacity .35s,visibility .35s}.vi.on{opacity:1;visibility:visible}.vi .bn{width:100%;height:100%;min-height:0;padding:20px}.vi .bn .hl{margin-top:14px}.vi .bn .hl span{font-size:15px}.vi .bn .hl b{margin-top:2px;font-size:26px}.vi .bn .ph{width:188px;right:4px;bottom:-34px}.vi.pe .bn::before{width:250px;height:250px;right:-40px;bottom:-70px}
.pb{padding:18px 20px 18px}.in2{display:grid}.in2>div{grid-area:1/1;visibility:hidden}.in2>.on{visibility:visible}.yl{display:flex;align-items:center;gap:10px}.yl a{margin-left:auto;padding:4px 0;font-size:14.5px;font-weight:600;color:var(--rt)}.yl a:hover{text-decoration:underline;text-underline-offset:3px}.pb h3{margin-top:12px;font-size:17px;line-height:1.36;font-weight:600;letter-spacing:-.02em;text-wrap:balance}
.pb.fm form{gap:9px;margin-top:16px;scroll-margin:88px 0 32px}.pb.fm input{height:47px}.pb.fm .cta{height:50px}
.rt .nu{display:flex;flex-direction:column;flex:1;padding:22px 24px 0;border-radius:22px}.nu .wn{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:auto;padding:17px 0;border-top:1px solid #34363D;font-size:15px;font-weight:500;color:#fff}.rt .nu dl{padding-bottom:20px}.wn span{color:#FF8C96;font-weight:600;white-space:nowrap}.wn:hover span{color:#FFB3BA}.rt .nu :focus-visible{outline-color:#fff}
.sc{position:fixed;z-index:59;inset:0;background:rgba(23,24,28,.56);opacity:0;transition:opacity .28s}.sc[hidden]{display:none}.sc.up{opacity:1}
@media(min-width:1024px){.pk li:first-child::before{opacity:0}.pk li:is(:has(:checked),:hover)::before,.pk li:is(:has(:checked),:hover)+li::before{opacity:0}.rw:hover{background:#FBF7F2}.rw:has(:checked){background:#FFF1F2;box-shadow:inset 0 0 0 1.500px var(--r)}}
@media(min-width:1024px) and (max-width:1239px){.pr{grid-template-columns:minmax(0,1fr) 360px;gap:28px}.rw{grid-template-columns:20px 88px minmax(0,1fr) auto;column-gap:16px;padding:14px 16px}.pk .th{height:64px}.tt b{font-size:16px}}
/* phones and tablets: tap a session and its card and form slide up */
@media(max-width:1023px){.pr{grid-template-columns:minmax(0,1fr);gap:32px;margin-top:20px}.pk{border-top:1px solid var(--line);border-bottom:1px solid var(--line)}.pk li::before{left:0;right:0}.pk li:first-child::before{content:none}
.rw{grid-template-columns:112px minmax(0,1fr) 20px;grid-template-rows:auto auto;column-gap:18px;padding:16px 0;border-radius:0}.rw input{position:absolute;opacity:0;pointer-events:none}.rw::after{content:"";grid-area:1/3/3/4;width:9px;height:9px;margin-left:5px;border:solid var(--r);border-width:2px 2px 0 0;transform:rotate(45deg)}.pk .th{grid-area:1/1/3/2;height:80px}.dt{grid-area:1/2;align-self:end;font-size:14px;color:var(--rt)}.tt{grid-area:2/2;align-self:start;margin-top:3px}.tt b{text-wrap:pretty}
.pn{position:fixed;z-index:60;left:0;right:0;bottom:0;width:100%;max-width:480px;max-height:calc(100dvh - 16px);margin:0 auto;border-radius:22px 22px 0 0;box-shadow:none;overflow:auto;overscroll-behavior:contain;transform:translateY(102%);transition:transform .34s cubic-bezier(.2,.8,.2,1)}.pn[hidden]{display:none}.pn.up{transform:none}
.sh{position:sticky;z-index:3;top:0;display:flex;align-items:center;justify-content:space-between;height:56px;padding:0 8px 0 20px;background:#fff;font:600 17px/1 "Plus Jakarta Sans",Figtree;letter-spacing:-.018em}.sh button{display:grid;place-items:center;width:44px;height:44px;border:0;border-radius:50%;background:none;color:var(--ink);cursor:pointer}.sh button:hover{background:#F6F1EB}.sh svg{width:22px;height:22px}
.vw{height:244px}.pb{padding:16px 20px calc(18px + env(safe-area-inset-bottom))}.pb.fm input,.pb.fm .cta{height:50px}
.rt .nu{padding:28px 32px 0}.rt .nu dl{grid-template-columns:repeat(4,auto);justify-content:space-between;margin-top:20px;padding-bottom:26px}main.wv{padding-bottom:0}}
@media(max-width:767px){.tt i{display:none}.lh .in{text-wrap:balance}.rw{grid-template-columns:92px minmax(0,1fr) 16px;column-gap:14px;padding:14px 0}.pk .th{height:76px;border-radius:11px}.tt b{font-size:16px;line-height:1.34}.tt>span{margin-top:3px;font-size:13.5px}.dt{font-size:13.5px}.rw::after{margin-left:3px}.rt .nu{padding:20px 20px 0}.rt .nu dl{grid-template-columns:1fr 1fr;margin-top:14px;padding-bottom:20px}}
@media(max-width:359px){.vi .bn .hl b{font-size:22px}.vi .bn .ph{right:-20px}.tt .nw{white-space:normal}.rw{grid-template-columns:76px minmax(0,1fr) 14px;column-gap:12px}.pk .th{height:68px}}
'''
r('</style>\n</head>',css+'</style>\n</head>')
r('bring your questions for the live Q&amp;A.</p>','bring your questions. Every session is live on Zoom at 7:30 PM IST.</p>')
fm=C['form'];FIELDS=fm[fm.index('<label><span class="vh">Full name'):fm.index('</form>')]
i=h.index('<div class="co">');j=h.index('</aside></div></section>')+len('</aside></div></section>')
h=h[:i]+f'''<div class="pr"><div><ul class="pk" role="radiogroup" aria-label="Sessions">
{chr(10).join(row(i) for i in N)}
</ul></div>
<div class="rt"><section class="pn" id="register" aria-label="Your session"><div class="sh">Your session<button type="button" aria-label="Close">{B['sv']('<path d="M6 6l12 12M18 6L6 18"/>','',2)}</button></div>
<div class="vw" aria-hidden="true">{"".join(pic(i) for i in N)}</div>
<div class="pb fm"><div class="in2">{"".join(info(i) for i in N)}</div>
<form id="rf" novalidate aria-label="Register for this session">{FIELDS}</form></div></section>
<div class="nu"><p><b>upGrad Abroad</b>in numbers</p><dl>{C['nums']}</dl><a class="wn" href="#">Hear from our learners <span>Watch Now ›</span></a></div></div></div><div class="sc" hidden></div></section>'''+h[j:]
# phones open the form from the session itself, so there is no sticky bar
i=h.index('<div class="bar"');h=h[:i]+h[h.index('</main>',i):]
i=h.index('<script>(function(){var q=');j=h.index('</script>',i)
h=h[:i]+'''<script>(function(){var q=function(s){return document.querySelector(s)},Q=function(s){return [].slice.call(document.querySelectorAll(s))},still=matchMedia('(prefers-reduced-motion:reduce)').matches,small=matchMedia('(max-width:1023px)');
var P=q('#register'),sc=q('.sc'),f=q('#rf'),m=f.querySelector('.ms'),R=Q('.rw input'),V=Q('.vi'),T=Q('.in2>div'),back=null,wait;
function show(i){V.forEach(function(v,k){v.classList.toggle('on',k===i)});T.forEach(function(t,k){t.classList.toggle('on',k===i)});m.hidden=true}
/* small screens: the chosen session and its form are a sheet */
function open(from){clearTimeout(wait);back=from;P.hidden=sc.hidden=false;void P.offsetWidth;P.classList.add('up');sc.classList.add('up');P.scrollTop=0;document.documentElement.style.overflow='hidden';P.querySelector('.sh button').focus({preventScroll:true})}
function close(){if(!P.classList.contains('up'))return;P.classList.remove('up');sc.classList.remove('up');document.documentElement.style.overflow='';wait=setTimeout(function(){P.hidden=small.matches;sc.hidden=true},still?0:340);if(back)back.focus({preventScroll:true})}
function fit(){clearTimeout(wait);P.classList.remove('up');sc.classList.remove('up');sc.hidden=true;document.documentElement.style.overflow='';P.hidden=small.matches;if(small.matches){P.setAttribute('role','dialog');P.setAttribute('aria-modal','true')}else{P.removeAttribute('role');P.removeAttribute('aria-modal')}}
fit();small.addEventListener('change',fit);sc.addEventListener('click',close);P.querySelector('.sh button').addEventListener('click',close);
document.addEventListener('keydown',function(e){if(!P.classList.contains('up'))return;if(e.key==='Escape')close();if(e.key==='Tab'){var L=[].slice.call(P.querySelectorAll('a,button,input')).filter(function(x){return !x.disabled&&x.offsetWidth&&getComputedStyle(x).visibility==='visible'}),a=L[0],z=L[L.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
R.forEach(function(x,i){x.addEventListener('change',function(){show(i)});x.addEventListener('click',function(){if(small.matches){show(i);open(x);return}var b=f.getBoundingClientRect();if(b.top<80||b.bottom>innerHeight-12)f.scrollIntoView({behavior:still?'auto':'smooth',block:'nearest'})})});
/* filtering: if the chosen session is filtered out, the first one shown is chosen */
var fb=Q('.fl button');fb.forEach(function(b){b.addEventListener('click',function(){var t=b.dataset.t,n=0,first=-1;fb.forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});R.forEach(function(x,k){var l=x.closest('li');l.hidden=t!=='all'&&l.dataset.t!==t;if(!l.hidden){n++;if(first<0)first=k}});var c=R.filter(function(x){return x.checked})[0];if(c.closest('li').hidden){R[first].checked=true;show(first)}q('#fn').textContent='Showing '+n+(n===1?' session':' sessions')})});
Q('a[href="#register"]').forEach(function(a){a.addEventListener('click',function(e){if(small.matches){e.preventDefault();q('#webinars').scrollIntoView({behavior:still?'auto':'smooth'})}})});
q('.wn').addEventListener('click',function(e){if(this.getAttribute('href')==='#')e.preventDefault()});
f.addEventListener('submit',function(e){e.preventDefault();var bad=[].slice.call(f.querySelectorAll('input')).filter(function(i){return !i.value.trim()||(i.type==='email'&&!/^\\S+@\\S+\\.\\S+$/.test(i.value))});m.hidden=false;m.textContent=bad.length?'Please fill in your name, email and phone number.':'Registration is not connected in this design yet.';if(bad.length)bad[0].focus()})})();'''+h[j:]
