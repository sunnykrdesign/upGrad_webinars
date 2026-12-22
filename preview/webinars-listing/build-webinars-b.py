"""Build webinars-b.html: the webinars listing, redesigned around the stakeholders' event card.
The card's banner sets the pattern for the whole page: a light backdrop, a dark lead line with the
headline in red, a person on the right and a dark strip across the bottom.
Sessions, topics and counts come from build-webinars.py, the header from webinars.html.
Run from the repo root: python3 preview/webinars-listing/build-webinars-b.py"""
import re
A=open('webinars.html').read();src=open('preview/webinars-listing/build-webinars.py').read()
exec(src[src.index('W=[('):src.index('IMG=[(')])
SPK[0]=("Dr. Meera Krishnan","Head of Scholarships &amp; Admissions")  # the speaker on this session's own page
# Speaker photos: a cut-out (transparent background, head and shoulders, about 640 x 900) per session.
# Where there is none yet, a drawn stand-in takes its place: add the file here and it is replaced.
PHOTO={0:'assets/img/speaker-cutout.webp'}
LOOK=['','m1','w1','m2','w2','m1','w1','m2','w2']
# Sessions that have their own page say "Explore Now" and open it. The rest say "Register Now" and pick the session in the form.
PAGE={0:'index.html'}
TONE={'Scholarships':'p','Funding':'p','Admissions':'g','Careers &amp; work':'s'}
sv=lambda p,c='',w=2.2:f'<svg class="{c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
ARR=sv('<path d="M5 12h14M13 6l6 6-6 6"/>','ar')
SPARK='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 0c.5 3.2 2.8 5.500 6 6-3.200.5-5.500 2.800-6 6-.5-3.200-2.800-5.500-6-6 3.200-.5 5.500-2.800 6-6z" fill="currentColor"/></svg>'
FIRE='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8.600.8c.5 2.400-.4 3.600-1.500 4.900C6 7 4.900 8.100 4.900 10c0 .5.1 1 .3 1.400-.9-.6-1.400-1.500-1.500-2.700C2.600 9.600 2 10.700 2 11.800 2 14 4.500 15.500 8 15.500s6-1.700 6-4.700c0-2-1-3.200-2-4.500-.2.9-.6 1.500-1.300 1.900C11 5.400 10.500 2.500 8.600.8Z" fill="#EE2C3C"/></svg>'
PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>'
LOGO='<img class="lg" src="assets/img/upgrad-logo.png" width="784" height="201" alt="">'
# drawn stand-ins, in tones of the card they sit on
BODY='<path class="c" d="M2 240c1-60 16-82 72-94l26 14 26-14c56 12 71 34 72 94z"/><path class="t" d="m77 145 23 50 23-50-9-9H86z"/><path class="n" d="M85 112h30v32c0 9-30 9-30 0z"/><path class="l" d="m76 144-13 27 16 7-6 7 27 42 27-42-6-7 16-7-13-27"/>'
FACE='<ellipse class="f" cx="100" cy="90" rx="31" ry="38"/>'
MAN={'w1':'<path class="h" d="M100 22c-42 0-52 34-50 66 1 26-8 42-10 62 18 10 102 10 120 0-2-20-11-36-10-62 2-32-8-66-50-66z"/>'+BODY+FACE+'<path class="h" d="M67 96c-3-28 6-38 22-44 10 14 26 20 43 22 2 7 2 14 1 22 9-30 1-64-33-64S58 66 67 96z"/>',
 'w2':'<circle class="h" cx="100" cy="24" r="19"/><path class="h" d="M100 34c-34 0-42 28-38 58l8 14h60l8-14c4-30-4-58-38-58z"/>'+BODY+FACE+'<path class="h" d="M66 94c0-26 12-40 34-42 22 2 34 16 34 42 9-36-6-58-34-58S57 58 66 94z"/>',
 'm1':BODY+'<circle class="f" cx="68" cy="93" r="7"/><circle class="f" cx="132" cy="93" r="7"/>'+FACE+'<path class="h" d="M66 92C54 52 76 29 104 29c27 0 41 23 31 63-1-12-4-21-9-28-13 3-35-1-45-12-8 9-13 22-15 40z"/>',
 'm2':BODY+'<circle class="f" cx="68" cy="93" r="7"/><circle class="f" cx="132" cy="93" r="7"/>'+FACE+'<path class="h" d="M66 86c-9-20-4-40 10-46 12-14 46-14 56 4 9 8 9 26 2 42-2-10-4-16-8-20-16-2-32-8-42-14-6 10-15 18-18 34z"/><g class="g2"><rect x="74" y="84" width="22" height="17" rx="7"/><rect x="104" y="84" width="22" height="17" rx="7"/><path d="M96 90h8"/></g>'}
def who(i):
    if i in PHOTO: return f'<img class="ph" src="{PHOTO[i]}" width="640" height="897" alt="">'
    return f'<svg class="ph dr" viewBox="0 0 200 240" aria-hidden="true">{MAN[LOOK[i]]}</svg>'
def card(i,w):
    line,acc,title,pd,st=w;n,r=SPK[i];pg=i in PAGE
    return f'''<li class="ev {TONE[TOPIC[i]]}" data-t="{TOPIC[i]}" data-i="{i+1}">
<div class="bn" aria-hidden="true"><span class="tg">{SPARK}Free Expert Talk</span><p class="hl"><span>{line}</span><b>{acc}</b></p>{who(i)}
<div class="sp">{LOGO}<p><b>{n}</b><span>{r}</span></p><p class="d"><b>{pd}</b><span>7:30 PM</span></p></div></div>
<div class="bd"><p class="ct">{FIRE}{COUNT[i]} registered</p><h3>{title}</h3><p class="vh">Speaker: {n}, {r}.</p>
<div class="st"><span>Starts on</span><p><b>{st}</b><i></i><b>7:30 PM IST</b></p></div>
<a class="ob" href="{PAGE[i] if pg else '#register'}">{"Explore" if pg else "Register"} Now<span class="vh">: {title}</span></a></div></li>'''
cards='\n'.join(card(i,w) for i,w in enumerate(W))
FLT=''.join(f'<button type="button" aria-pressed="false" data-t="{x}">{x} <span>{TOPIC.count(x)}</span></button>' for x in ['Scholarships','Admissions','Funding','Careers &amp; work'])
OPTS=''.join(f'<option value="{i+1}">{w[4]} · {w[2]}</option>' for i,w in enumerate(W))
header=A[A.index('<header'):A.index('</header>')+9]
F=A[A.index('<footer'):A.index('</footer>')];SOC=[(h,re.sub(r' class="[^"]*"','',s,count=1),n) for h,s,n in re.findall(r'<a href="([^"]+)"[^>]*>.*?(<svg.*?</svg>)</span>(\w+)</a>',F,re.S)]
assert [x[2] for x in SOC]==['Instagram','YouTube','LinkedIn'],SOC
soc=''.join(f'<li><a href="{h}" target="_blank" rel="noopener">{s}{n}</a></li>' for h,s,n in SOC)
css='''
.wv{--r:#EE2C3C;--rt:#D3202E;--ink:#17181C;--g:#5B5D66;--line:#E4E5EA;background:#F5F6F8;color:var(--ink);overflow:hidden}.wv *{box-sizing:border-box}
.wv .w{max-width:1440px;margin:0 auto;padding:0 100px}.wv :is(h1,h2,h3,.hl,.j){font-family:"Plus Jakarta Sans",Figtree,sans-serif}.wv .ar{width:18px;height:18px;flex:none;transition:transform .2s}
.wv :focus-visible{outline:2px solid var(--r);outline-offset:3px}.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.wv .cta{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:54px;padding:0 26px;border:0;border-radius:10px;background:var(--r);color:#fff;font-size:16px;font-weight:600;white-space:nowrap;cursor:pointer;transition:background .2s}.wv .cta:hover{background:#F15663}.wv .cta:active{background:#BE2330}.wv .cta:hover .ar{transform:translateX(3px)}
/* the shared pieces: tag, two-tone headline, dark strip */
.tg{display:inline-flex;align-items:center;gap:7px;height:30px;padding:0 11px;border:1px solid #CFD1D9;border-radius:7px;background:#fff;color:var(--ink);font-size:13px;font-weight:600;white-space:nowrap}.tg svg{width:10px;height:10px;color:var(--r)}
.wv .lg{width:auto;height:auto;filter:brightness(0) invert(1)}
/* hero: the card's banner, page wide */
.hb{position:relative;margin-top:24px;border-radius:28px;background:linear-gradient(115deg,#EDEEF2,#E3E5EB 55%,#D9DCE5);overflow:hidden}.hb .tx{position:relative;z-index:1;padding:52px 0 152px 56px;width:56%}
.hb h1{margin-top:22px;font-weight:600}.hb h1 span{display:block;font-size:34px;line-height:1.2;letter-spacing:-.028em}.hb h1 em{display:block;margin-top:6px;font-style:normal;font-size:66px;line-height:1.05;letter-spacing:-.036em;color:var(--r);text-wrap:balance}
.hb .su{margin-top:20px;max-width:31em;font-size:17px;line-height:1.5;color:#4B4D55}.hb .ac{display:flex;align-items:center;gap:22px;margin-top:28px;font-size:15px;font-weight:500;color:#4B4D55}
.lp{position:absolute;right:56px;top:44px;bottom:0;width:476px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.lp i{display:block;border-radius:22px;background-size:auto 112%;background-repeat:no-repeat;margin-bottom:62px}.lp i:nth-child(1){margin-top:52px}.lp i:nth-child(3){margin-top:84px}
.nb{position:absolute;z-index:2;left:24px;right:24px;bottom:24px;display:grid;grid-template-columns:auto repeat(4,1fr);align-items:center;padding:20px 0;border-radius:18px;background:var(--ink);color:#fff}.nb .lg{height:22px;margin:0 32px}.nb div{padding-left:28px;border-left:1px solid #3A3C44}.nb dt{font:600 25px/1.15 "Plus Jakarta Sans",Figtree;letter-spacing:-.025em;white-space:nowrap}.nb dd{margin:3px 0 0;font-size:13.5px;line-height:1.35;color:#B9BBC4}
/* sessions */
.ls{padding:76px 0 0}.lh{display:grid;gap:24px}.wv h2{margin-top:16px;font-size:40px;line-height:1.12;font-weight:600;letter-spacing:-.032em}.wv h2 em{font-style:normal;color:var(--r)}
.fl{display:flex;gap:8px}.fl button{display:inline-flex;align-items:center;gap:7px;height:42px;padding:0 15px;border:1px solid #D9DBE2;border-radius:10px;background:#fff;color:#33353C;font:inherit;font-size:14.5px;font-weight:500;white-space:nowrap;cursor:pointer;transition:border-color .15s,background .15s,color .15s}.fl button span{font-size:13px;color:#74767F}.fl button:hover{border-color:var(--ink)}.fl button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:#fff}.fl button[aria-pressed=true] span{color:#B9BBC4}
.gr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin:32px 0 0;padding:0;list-style:none}
.ev{position:relative;display:flex;flex-direction:column;border-radius:20px;background:#fff;box-shadow:0 1px 2px rgba(30,34,50,.05),0 14px 30px -18px rgba(30,34,50,.16);overflow:hidden;cursor:pointer;transition:transform .25s,box-shadow .25s}.ev[hidden]{display:none}
.bn{container-type:inline-size;position:relative;height:268px;padding:20px;overflow:hidden;background:linear-gradient(115deg,var(--a),var(--b));isolation:isolate}.g{--a:#EFF0F4;--b:#DADDE6;--o:#C9CDD9;--h:#6C7285;--f:#E9EBF0;--n:#CDD1DB;--c:#8B91A3;--t:#F6F7F9;--l:#767C90}.p{--a:#FFF0F1;--b:#FFD6DA;--o:#FFBCC3;--h:#A8475A;--f:#FFEDEE;--n:#F6C6CC;--c:#D9717F;--t:#FFF6F6;--l:#C45A69}.s{--a:#F8F4EF;--b:#EADFD3;--o:#DBCBB9;--h:#7D6751;--f:#F8F0E7;--n:#DFCDB9;--c:#A98F75;--t:#FCF8F3;--l:#947A60}
.bn::before{content:"";position:absolute;z-index:-1;right:-34px;bottom:-62px;width:238px;height:238px;border-radius:50%;background:var(--o)}
.hl{margin:15px 0 0;width:64%}.hl span{display:block;font-size:15px;line-height:1.3;font-weight:600;letter-spacing:-.015em}.hl b{display:block;margin-top:2px;font-size:25px;line-height:1.1;font-weight:600;letter-spacing:-.034em;color:var(--rt);text-wrap:balance}
.ph{position:absolute;right:-6px;bottom:0;width:auto;max-width:none;height:238px}.ph:not(.dr){height:auto;width:192px;right:-4px;bottom:-42px}.dr .h{fill:var(--h)}.dr .f{fill:var(--f)}.dr .n{fill:var(--n)}.dr .c{fill:var(--c)}.dr .t{fill:var(--t)}.dr .l,.dr .g2{fill:none;stroke:var(--l);stroke-width:2.500;stroke-linejoin:round}.dr .g2{stroke:var(--h);stroke-width:3}
.sp{position:absolute;left:14px;right:14px;bottom:14px;display:flex;align-items:center;height:58px;border-radius:12px;background:var(--ink);color:#fff}.sp .lg{width:47px;margin:0 11px;flex:none}.sp p{flex:1;min-width:0;margin:0;padding:0 11px;border-left:1px solid #3F414A}.sp b{display:block;font-size:13px;line-height:1.3;font-weight:600;letter-spacing:-.005em;white-space:nowrap}.sp span{display:block;font-size:11.5px;line-height:1.3;letter-spacing:-.004em;color:#C3C5CD;text-wrap:balance}.sp .d{flex:none}
.bd{position:relative;display:flex;flex-direction:column;flex:1;padding:20px 22px 22px}.ct{align-self:flex-start;display:inline-flex;align-items:center;gap:7px;height:28px;margin:0;padding:0 11px 0 9px;border-radius:7px;background:#F1F2F5;font-size:13px;font-weight:500;color:#33353C}.ct svg{width:14px;height:14px}
.bd h3{margin-top:14px;min-height:2.7em;font-size:19px;line-height:1.35;font-weight:600;letter-spacing:-.02em;text-wrap:pretty}.st{margin-top:16px;padding-top:16px;border-top:1px solid var(--line)}.st span{display:block;font-size:13px;line-height:1.3;color:var(--g)}.st p{display:flex;align-items:center;gap:11px;margin:4px 0 0;font-size:16px;line-height:1.35}.st b{font-weight:600}.st i{width:1px;height:15px;background:#C9CBD3}
.ob{display:flex;align-items:center;justify-content:center;height:48px;margin-top:20px;border:1.500px solid var(--r);border-radius:10px;color:var(--rt);font-size:16px;font-weight:600;transition:background .2s,color .2s}
@media(hover:hover){.ev:hover{transform:translateY(-3px);box-shadow:0 1px 2px rgba(30,34,50,.05),0 24px 40px -20px rgba(30,34,50,.22)}.ev:hover .ob{background:var(--r);color:#fff}}.ob:active{background:#BE2330!important}
.mo{display:none}
/* sign up */
.rg{display:grid;grid-template-columns:minmax(0,1fr) 484px;margin-top:80px;border-radius:28px;background:#fff;overflow:hidden;box-shadow:0 1px 2px rgba(30,34,50,.05),0 20px 40px -26px rgba(30,34,50,.2);scroll-margin:24px}
.vd{position:relative;display:block;min-height:540px;color:#fff}.vd>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:38% 50%}.vd .pl{position:absolute;left:50%;top:44%;display:grid;place-items:center;width:84px;height:84px;margin:-42px;border-radius:50%;background:#fff;color:var(--r);transition:transform .25s}.vd .pl svg{width:36px;height:36px;margin-left:4px}.vd:hover .pl{transform:scale(1.07)}
.vd .vs{position:absolute;left:24px;right:24px;bottom:24px;display:flex;align-items:center;height:76px;border-radius:16px;background:var(--ink)}.vs .lg{height:20px;margin:0 26px}.vs b{padding-left:26px;border-left:1px solid #3F414A;font-size:18px;font-weight:600;letter-spacing:-.012em}.vs span{margin-left:auto;padding-right:26px;font-size:15.5px;font-weight:600;color:#FF9AA3;white-space:nowrap}
.fm{padding:44px 44px 36px;scroll-margin-top:12px}.fm h2{margin:0;font-size:34px}.fm .yo{margin-top:8px;font-size:15.5px;line-height:1.5;color:var(--g)}.fm form{display:grid;gap:12px;margin-top:24px}.fm label{position:relative;display:block}
.fm :is(input,select){width:100%;height:52px;padding:0 16px;border:1px solid #D3D5DD;border-radius:10px;background:#fff;color:var(--ink);font:inherit;font-size:16px;transition:border-color .15s}.fm select{appearance:none;-webkit-appearance:none;padding-right:44px;text-overflow:ellipsis;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 6l4 4 4-4' fill='none' stroke='%235B5D66' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") no-repeat right 14px center/18px;cursor:pointer}.fm ::placeholder{color:#74767F;opacity:1}.fm :is(input,select):hover{border-color:#A9ACB8}.fm :is(input,select):focus{outline:0;border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}.fm .tel b{position:absolute;left:1px;top:1px;bottom:1px;display:grid;place-items:center;width:58px;border-right:1px solid #D3D5DD;border-radius:9px 0 0 9px;background:#F5F6F8;font-size:15px;font-weight:500}.fm .tel input{padding-left:74px}
.fm .cta{width:100%;margin-top:4px}.fm .no{margin:2px 0 0;font-size:13.5px;text-align:center;color:var(--g)}.fm .ms{margin:0;font-size:14px;line-height:1.45;text-align:center;color:#B01F2C}.fm .ms[hidden]{display:none}.pick .fm select{animation:pk 1.4s ease}@keyframes pk{20%,60%{border-color:var(--r);box-shadow:0 0 0 3px rgba(238,44,60,.18)}}
/* stay connected */
.fo{display:flex;align-items:center;justify-content:space-between;gap:28px 40px;margin:80px 0 24px;padding:40px 48px;border-radius:28px;background:var(--ink);color:#fff}.fo h2{margin:0;font-size:32px}.fo h2 em{color:#FF6B77}.fo p{margin:8px 0 0;font-size:15.5px;line-height:1.5;color:#B9BBC4}.fo ul{display:flex;gap:10px;margin:0;padding:0;list-style:none}.fo a{display:inline-flex;align-items:center;gap:10px;height:48px;padding:0 20px 0 16px;border-radius:12px;background:#fff;color:var(--ink);font-size:15px;font-weight:600;transition:background .2s}.fo a:hover{background:#FFE3E6}.fo svg{width:22px;height:22px}.fo a:focus-visible{outline-color:#fff}
.wv .bar{position:fixed;z-index:30;left:0;right:0;bottom:0;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 16px calc(10px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid var(--line);font-size:14px;color:var(--g)}.wv .bar[hidden]{display:none}.bar b{color:var(--ink);font-weight:600}.bar .cta{height:46px;padding:0 20px}
@media(min-width:1024px){.wv .bar{display:none}}
@media(max-width:1359px){.wv .w{padding:0 48px}}
@media(max-width:1239px){.hb .tx{padding-left:44px}.hb h1 em{font-size:58px}.lp{right:44px;width:400px}.nb .lg{margin:0 24px}.nb div{padding-left:20px}.gr{grid-template-columns:repeat(2,minmax(0,1fr))}.rg{grid-template-columns:minmax(0,1fr) 440px}.fm{padding:40px 36px 32px}}
@media(max-width:1023px){.wv .w{padding:0 32px}.hb .tx{width:auto;max-width:560px;padding:40px 36px 0}.lp{position:static;width:auto;height:250px;margin:36px 36px 0}.lp i{margin-bottom:0;border-radius:20px 20px 0 0;background-size:cover}.lp i:nth-child(1){margin-top:36px}.lp i:nth-child(3){margin-top:56px}.nb{position:relative;left:auto;right:auto;bottom:auto;margin:-34px 20px 20px;grid-template-columns:repeat(4,auto);justify-content:space-between;padding:20px 28px}.nb .lg{display:none}.nb div{padding:0}.nb div:first-of-type{border:0}.nb div+div{padding-left:20px}.rg{grid-template-columns:1fr}.vd{min-height:400px}.fo{flex-direction:column;align-items:flex-start;padding:36px}main.wv{padding-bottom:78px}}
@media(max-width:767px){.wv .w{padding:0 16px}.tg{height:28px;font-size:12.5px}.hb{margin-top:16px;border-radius:22px}.hb .tx{padding:26px 20px 0}.hb h1{margin-top:18px}.hb h1 span{font-size:24px}.hb h1 em{margin-top:4px;font-size:43px}.hb .su{margin-top:16px;font-size:16px}.hb .ac{flex-direction:column;align-items:stretch;gap:14px;margin-top:22px;text-align:center;font-size:14.5px}.lp{height:172px;margin:28px 20px 0;gap:8px}.lp i{border-radius:16px 16px 0 0}.lp i:nth-child(1){margin-top:24px}.lp i:nth-child(3){margin-top:38px}
.nb{grid-template-columns:1fr 1fr;align-items:start;gap:16px 0;margin:-22px 12px 12px;padding:18px 20px;border-radius:16px}.nb dt{font-size:22px}.nb dd{font-size:13px}.nb div:nth-of-type(odd){padding:0;border:0}
.ls{padding-top:52px}.wv h2{margin-top:14px;font-size:30px}.fl{margin:0 -16px;padding:2px 16px;overflow-x:auto;scrollbar-width:none;scroll-padding:16px;width:calc(100% + 32px)}.fl::-webkit-scrollbar{display:none}.fl button{height:44px;flex:none}.lh{gap:20px}.gr{grid-template-columns:minmax(0,1fr);gap:18px;margin-top:20px}.bd{padding:18px 18px 18px}.bd h3{min-height:0;font-size:18px}.gr:not(.al)>.ev:nth-child(n+5){display:none}.mo{display:flex;width:100%;margin-top:18px;align-items:center;justify-content:center;height:50px;border:1px solid #C9CBD3;border-radius:10px;background:#fff;color:var(--ink);font:inherit;font-size:16px;font-weight:600;cursor:pointer}.mo[hidden]{display:none}
.rg{margin-top:52px;border-radius:22px}.vd{min-height:300px}.vd>img{object-position:72% 50%}.vd .pl{width:66px;height:66px;margin:-33px;top:40%}.vd .pl svg{width:28px;height:28px}.vd .vs{left:12px;right:12px;bottom:12px;height:62px;border-radius:14px}.vs .lg{display:none}.vs b{padding-left:18px;border:0;font-size:16px}.vs span{padding-right:18px;font-size:15px}.fm{padding:28px 20px 24px}.fm h2{font-size:28px}.fo{margin:52px 0 16px;padding:28px 20px;border-radius:22px}.fo h2{font-size:27px}.fo ul{flex-wrap:wrap;gap:8px;margin-right:-8px}.fo a{height:46px;gap:6px;padding:0 10px 0 9px;font-size:13.5px}.fo svg{width:18px;height:18px}}
@container(max-width:300px){.sp .lg{display:none}.hl b{font-size:22px}.ph{right:-26px}.ph:not(.dr){right:-20px}}
@media(min-width:1240px) and (max-width:1339px){.bd h3{font-size:18px}}
@media(prefers-reduced-motion:reduce){.wv *{transition:none!important;animation:none!important}}
'''
head=A[:A.index('<style>{' if '<style>{' in A else '<style>\n.wl{')]
D='assets/img/study-abroad/dom'
html=head+f'''<style>{css}</style>
</head>
<body class="bg-white">
{header}
<main id="top" class="wv"><div class="w">
<section class="hb" aria-labelledby="wv-t"><div class="tx"><span class="tg">{SPARK}Upcoming webinars</span>
<h1 id="wv-t"><span>Your study abroad questions,</span> <em>answered live by experts</em></h1>
<p class="su">Free sessions on scholarships, admissions, visas and funding. Join the 20K+ learners who started their journey here.</p>
<div class="ac"><a class="cta" href="#webinars">Explore Now {ARR}</a><span>Free · Live on Zoom · Expert Q&amp;A</span></div></div>
<div class="lp" aria-hidden="true"><i style="background-image:url({D}2.webp);background-position:52% 0"></i><i style="background-image:url({D}4.webp);background-position:51% 0"></i><i style="background-image:url({D}3.webp);background-position:55% 0"></i></div>
<dl class="nb">{LOGO}<div><dt>20K+</dt><dd>Learners enrolled</dd></div><div><dt>12+</dt><dd>Destination options</dd></div><div><dt>300+</dt><dd>Partner universities</dd></div><div><dt>₹100 Cr+</dt><dd>Awarded in scholarships</dd></div></dl></section>

<section class="ls" id="webinars" aria-labelledby="wv-l"><div class="lh"><div><span class="tg">{SPARK}Free expert talks</span><h2 id="wv-l">Upcoming Study Abroad <em>Webinars</em></h2></div>
<div class="fl" role="group" aria-label="Filter sessions by topic"><button type="button" aria-pressed="true" data-t="all">All <span>{len(W)}</span></button>{FLT}</div></div><p class="vh" id="fn" role="status"></p>
<ul class="gr" role="list">
{cards}
</ul><button type="button" class="mo">Show all {len(W)} sessions</button></section>

<section class="rg" id="register" aria-labelledby="wv-r"><a class="vd" href="#" aria-label="Hear from our learners: watch now"><img src="assets/img/teen.jpg" width="1280" height="720" alt="" loading="lazy"><i class="pl">{PLAY}</i><div class="vs">{LOGO}<b>Hear from our learners</b><span>Watch Now ›</span></div></a>
<div class="fm"><h2 id="wv-r">Register for <em>free</em></h2><p class="yo">Choose a session and we’ll save your seat.</p>
<form novalidate><label><span class="vh">Session</span><select name="session"><option value="">All upcoming webinars</option>{OPTS}</select></label>
<label><span class="vh">Full name</span><input name="name" autocomplete="name" placeholder="Full name" required></label>
<label><span class="vh">Email address</span><input name="email" type="email" autocomplete="email" placeholder="Email address" required></label>
<label class="tel"><b>+91</b><span class="vh">Phone number</span><input name="phone" type="tel" inputmode="numeric" autocomplete="tel-national" placeholder="Phone number" required></label>
<button class="cta" type="submit">Register Now {ARR}</button><p class="no">Free · Live on Zoom · Expert Q&amp;A</p><p class="ms" role="status" hidden></p></form></div></section>

<footer class="fo"><div><h2>Let’s <em>stay connected</em></h2><p>New webinar dates, student stories and study abroad tips, every week.</p></div><ul role="list">{soc}</ul></footer>
</div><div class="bar" id="mbar" hidden><span><b>Free</b> · Live on Zoom</span><a class="cta" href="#register">Register Now</a></div></main>
<script>(function(){{var q=function(s){{return document.querySelector(s)}},Q=function(s){{return [].slice.call(document.querySelectorAll(s))}},r=q('#register'),f=r.querySelector('form'),s=f.querySelector('select'),m=f.querySelector('.ms'),still=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* a session's button picks it in the form; a session with its own page opens that page */
function choose(i){{s.value=i||'';var t=f.parentNode;t.scrollIntoView({{behavior:still?'auto':'smooth',block:innerWidth<1024?'start':'center'}});r.classList.remove('pick');void r.offsetWidth;r.classList.add('pick');setTimeout(function(){{f.elements.name.focus({{preventScroll:true}})}},still?0:500)}}
Q('.ev').forEach(function(c){{var a=c.querySelector('.ob');c.addEventListener('click',function(e){{if(a.getAttribute('href')!=='#register'){{if(!e.target.closest('a'))a.click();return}}e.preventDefault();choose(c.dataset.i)}})}});
var g=q('.gr'),more=q('.mo'),fb=Q('.fl button');function all(){{g.classList.add('al');more.hidden=true}}more.addEventListener('click',function(){{all();g.children[4].querySelector('.ob').focus({{preventScroll:true}})}});
fb.forEach(function(b){{b.addEventListener('click',function(){{var t=b.dataset.t,n=0;all();fb.forEach(function(x){{x.setAttribute('aria-pressed',String(x===b))}});Q('.ev').forEach(function(c){{c.hidden=t!=='all'&&c.dataset.t!==t;if(!c.hidden)n++}});q('#fn').textContent='Showing '+n+' sessions'}})}});
var bar=q('.bar');if('IntersectionObserver' in window){{var seen={{}},io=new IntersectionObserver(function(l){{l.forEach(function(e){{seen[e.target.className]=e.isIntersecting}});bar.hidden=Object.keys(seen).some(function(k){{return seen[k]}})}});[q('.hb'),r,q('.fo')].forEach(function(x){{io.observe(x)}})}}
bar.querySelector('a').addEventListener('click',function(e){{e.preventDefault();choose('')}});var v=q('.vd');v.addEventListener('click',function(e){{if(v.getAttribute('href')==='#')e.preventDefault()}});
f.addEventListener('submit',function(e){{e.preventDefault();var bad=[].slice.call(f.querySelectorAll('input')).filter(function(i){{return !i.value.trim()||(i.type==='email'&&!/^\\S+@\\S+\\.\\S+$/.test(i.value))}});m.hidden=false;m.textContent=bad.length?'Please fill in your name, email and phone number.':'Registration is not connected in this design yet.';if(bad.length)bad[0].focus()}})}})();</script>
</body>
</html>
'''
open('webinars-b.html','w').write(html);print('webinars-b.html',len(html))
