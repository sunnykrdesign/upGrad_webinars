"""Shared pieces for the webinars listing pages; it writes no page itself.
Holds the hero, the stakeholders' event card, the form and the session data that
build-webinars-c.py, build-webinars-b.py and webinars-list.py build on.
The hero picture is assets/img/hero-learners.webp: the three learners cut out on a transparent
background, 1312 x 856. Replace that file to change the photo.
The header and social links come from option-1e.html."""
import re
# (poster line, poster accent, card title, short date on poster, starts-on line)
W=[("Secure your seat at a","Top Public University in Europe","Exclusive Scholarships to Study Abroad: How to Save 60% Abroad?","07th Dec, Mon","Dec 7th ’26"),
   ("Study Abroad","Without Burning a Hole in Your Pocket","Exclusive Scholarships to Study Abroad: How to Save 60% Abroad?","07th Dec, Mon","Dec 7th ’26"),
   ("Secure your seat","at a Top Public University","How to Study in Europe with Zero Tuition: Public Universities in Italy","09th Dec, Wed","Dec 9th ’26"),
   ("Why wait?","2027 Intakes Open at Top 100 Universities","2027 Intakes: Apply Before It’s Too Late","12th Dec, Sat","Dec 12th ’26"),
   ("Top-paying careers","in the USA and Germany","USA vs Germany: Where Will Your Investment Get the Most Payoff?","20th Dec, Sun","Dec 20th ’26"),
   ("1-Year Master’s","Fast-Track Your Career in the UK","Master’s in the UK: Is the 1-Year Degree Worth It?","22nd Dec, Tue","Dec 22nd ’26"),
   ("Write an SOP","That Gets You In","Ace Your SOP: What Admissions Teams Really Look For","27th Dec, Sun","Dec 27th ’26"),
   ("Funding sorted?","Education Loans, Decoded","Education Loans Decoded: How to Fund Your Degree Abroad","03rd Jan, Sun","Jan 3rd ’27"),
   ("Study Abroad.","Stay, Work &amp; Grow","Post-Study Work Rights: Where Can You Stay and Work After Graduation?","10th Jan, Sun","Jan 10th ’27")]
# Sample speakers and registration counts, in the same order as W. Realistic-looking design data only:
# these are not real people or real numbers. Replace them with the confirmed speakers and live counts.
SPK=[("Ananya Rao","Senior Admissions Counsellor"),("Rohit Mehra","Study Abroad Finance Expert"),("Priya Nair","Europe Admissions Lead"),
     ("Karan Malhotra","Head of Admissions"),("Sneha Kapoor","Career Outcomes Advisor"),("Arjun Sethi","UK Admissions Specialist"),
     ("Meghna Joshi","SOP &amp; Applications Coach"),("Vikram Bhatia","Education Loan Advisor"),("Nidhi Sharma","Visa &amp; Immigration Expert")]
TOPIC=['Scholarships','Funding','Admissions','Admissions','Careers &amp; work','Admissions','Admissions','Funding','Careers &amp; work']
COUNT=["1,240","980","860","1,530","720","640","1,110","590","470"]
# Banner headline split as "white lead-in|yellow highlight|white rest", in the same order as W.
HL=["|Top Public University|in Europe","|Without Burning a Hole|in Your Pocket","at a |Top Public University|","|2027 Intakes|Open at Top 100 Universities","in the |USA and Germany|","|Fast-Track Your Career|in the UK","|That Gets You In|","|Education Loans,|Decoded","|Stay, Work &amp; Grow|"]
SPK[0]=("Dr. Meera Krishnan","Head of Scholarships &amp; Admissions")  # the speaker on this session's own page
# Speaker photos: a cut-out (transparent background, head and shoulders, about 640 x 900) per session.
# Until a speaker has one, the card shows a photo of the session's topic: (file, position, size).
# Add the cut-out here and it takes over.
PHOTO={0:'assets/img/speaker-cutout.webp'}
I='assets/img/';SA=I+'study-abroad/'
PIC={1:[(I+'hero.jpg','0% 36%','max(753px,calc(192cqi + 70px)) auto')],2:[(SA+'italy.webp','34% 50%','cover')],3:[(I+'campus.jpg','100% 78%','auto 122%')],4:[(SA+'usa.webp','62% 60%','cover'),(SA+'germany.webp','42% 40%','cover')],
 5:[(SA+'uk.webp','96% 40%','cover')],6:[(I+'teen.jpg','88% 88%','auto 150%')],7:[(I+'campus.jpg','3% 62%','auto 128%')],8:[(I+'town.jpg','16% 60%','cover')]}
# Sessions that have their own page say "Explore Now" and open it. The rest say "Register Now" and pick the session in the form.
PAGE={0:'index.html'}
sv=lambda p,c='',w=2.2:f'<svg class="{c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
ARR=sv('<path d="M5 12h14M13 6l6 6-6 6"/>','ar')
SPARK='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 0c.5 3.2 2.8 5.500 6 6-3.200.5-5.500 2.800-6 6-.5-3.200-2.800-5.500-6-6 3.200-.5 5.500-2.800 6-6z" fill="currentColor"/></svg>'
FIRE='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8.600.8c.5 2.400-.4 3.600-1.500 4.900C6 7 4.900 8.100 4.900 10c0 .5.1 1 .3 1.400-.9-.6-1.400-1.500-1.500-2.700C2.600 9.600 2 10.700 2 11.800 2 14 4.500 15.500 8 15.500s6-1.700 6-4.700c0-2-1-3.200-2-4.500-.2.9-.6 1.500-1.300 1.900C11 5.400 10.500 2.500 8.600.8Z" fill="#EE2C3C"/></svg>'
PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>'
LOGO='<img class="lg" src="assets/img/upgrad-logo.png" width="784" height="201" alt="">'
def who(i):
    if i in PHOTO: return f'<img class="ph" src="{PHOTO[i]}" width="640" height="897" alt="">'
    return '<span class="pc">'+''.join(f'<i style="background:url({u}) {p}/{z} no-repeat"></i>' for u,p,z in PIC[i])+'</span>'
def card(i,w):
    line,acc,title,pd,st=w;title=title.replace('1-Year Degree Worth It?','<span class="nw">1-Year Degree Worth It?</span>');n,r=SPK[i];pg=i in PAGE
    return f'''<li class="ev{" pe" if i in PHOTO else ""}" data-t="{TOPIC[i]}" data-i="{i+1}">
<div class="bn" aria-hidden="true">{who(i)}<span class="tg">{SPARK}Free Expert Talk</span><p class="hl"><span>{line}</span><b>{acc}</b></p>
<div class="sp">{LOGO}<p><b>{n}</b><span>{r}</span></p><p class="d"><b>{pd}</b><span>7:30 PM</span></p></div></div>
<div class="bd"><p class="ct">{FIRE}{COUNT[i]} registered</p><h3>{title}</h3><p class="vh">Speaker: {n}, {r}.</p>
<div class="st"><span>Starts on</span><p><b>{st}</b><i></i><b>7:30 PM IST</b></p></div>
<a class="ob" href="{PAGE[i] if pg else '#register'}">{"Explore" if pg else "Register"} Now<span class="vh">: {title}</span></a></div></li>'''
cards='\n'.join(card(i,w) for i,w in enumerate(W))
FLT=''.join(f'<button type="button" aria-pressed="false" data-t="{x}">{x} <span>{TOPIC.count(x)}</span></button>' for x in ['Scholarships','Admissions','Funding','Careers &amp; work'])
OPTS=''.join(f'<option value="{i+1}">{w[4]} · {w[2]}</option>' for i,w in enumerate(W))
E=open('option-1e.html').read()
header=E[E.index('<header'):E.index('</header>')+9]
header=re.sub(r'\s*<a href="#about"[^>]*>About the session</a>','',header)
header=re.sub(r'\s*<a href="#speaker"[^>]*>Speaker</a>','',header)
header=header.replace('>Register for Free</a>','>Register Now</a>').replace('href="#top"','href="#top"',1)
F=E[E.index('<footer'):E.index('</footer>')];SOC=[(h,re.sub(r' class="[^"]*"','',s,count=1),n) for h,s,n in re.findall(r'<a href="([^"]+)"[^>]*>.*?(<svg.*?</svg>)</span>(\w+)</a>',F,re.S)]
assert [x[2] for x in SOC]==['Instagram','YouTube','LinkedIn'],SOC
soc=''.join(f'<li><a href="{h}" target="_blank" rel="noopener">{s}{n}</a></li>' for h,s,n in SOC)
css='''
.wv{--r:#EE2C3C;--rt:#D3202E;--ink:#17181C;--g:#605C58;--line:#ECE7E1;background:#fff;color:var(--ink);overflow:hidden}.wv *{box-sizing:border-box}
.wv .w{max-width:1440px;margin:0 auto;padding:0 100px}.wv :is(h1,h2,h3,.hl,.j){font-family:"Plus Jakarta Sans",Figtree,sans-serif}.wv .ar{width:18px;height:18px;flex:none;transition:transform .2s}
.wv :focus-visible{outline:2px solid var(--r);outline-offset:3px}.nw{white-space:nowrap}.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.wv .cta{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:54px;padding:0 26px;border:0;border-radius:10px;background:var(--r);color:#fff;font-size:16px;font-weight:600;white-space:nowrap;cursor:pointer;transition:background .2s}.wv .cta:hover{background:#F15663}.wv .cta:active{background:#BE2330}.wv .cta:hover .ar{transform:translateX(3px)}
/* the shared pieces: tag, two-tone headline, dark strip */
.tg{display:inline-flex;align-items:center;gap:7px;height:30px;padding:0 11px;border:1px solid #E3DAD0;border-radius:7px;background:#fff;color:var(--ink);font-size:13px;font-weight:600;white-space:nowrap}.tg svg{width:10px;height:10px;color:var(--r)}
.wv .lg{width:auto;height:auto;filter:brightness(0) invert(1)}
/* hero: the card's banner in brand red, with a white strip */
.hb{position:relative;margin-top:24px;border-radius:28px;background:linear-gradient(105deg,#D4202D,#E32836 55%,#EE2C3C);color:#fff;overflow:hidden}.hb .wa{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.hb .tg{border-color:#fff}
.hb .tx{position:relative;z-index:1;padding:56px 0 156px 56px;width:calc(100% - 620px)}
.hb h1{margin-top:22px;font-weight:600}.hb h1 span{display:block;font-size:34px;line-height:1.2;letter-spacing:-.028em}.hb h1 em{display:block;margin-top:6px;font-style:normal;font-size:66px;line-height:1.05;letter-spacing:-.036em;text-wrap:balance}
.hb .su{margin-top:20px;max-width:29em;font-size:17px;line-height:1.5;text-wrap:balance}.hb .ac{display:flex;align-items:center;gap:22px;margin-top:28px;font-size:15px;font-weight:500}
.hb .cta{background:#fff;color:#C81E2C}.hb .cta:hover{background:#FFE8EA}.hb .cta:active{background:#FFD5D9}.hb :focus-visible{outline-color:#fff}
.lp{position:absolute;right:30px;bottom:88px;width:min(656px,calc(100% - 556px))}.lp img{display:block;width:100%;height:auto}
.nb{position:absolute;z-index:2;left:24px;right:24px;bottom:24px;display:grid;grid-template-columns:auto repeat(4,1fr);align-items:center;margin:0;padding:20px 0;border-radius:18px;background:#fff;color:var(--ink)}.wv .nb .lg{height:22px;margin:0 32px;filter:none}.nb div{padding-left:28px;border-left:1px solid var(--line)}.nb dt{font:600 25px/1.15 "Plus Jakarta Sans",Figtree;letter-spacing:-.025em;white-space:nowrap}.nb dd{margin:3px 0 0;font-size:13.5px;line-height:1.35;color:var(--g)}
/* sessions */
.ls{padding:76px 0 0}.lh{display:grid;gap:24px}.wv h2{margin-top:16px;font-size:40px;line-height:1.12;font-weight:600;letter-spacing:-.032em}.wv h2 em{font-style:normal;color:var(--r)}
.fl{display:flex;gap:8px}.fl button{display:inline-flex;align-items:center;gap:7px;height:42px;padding:0 15px;border:1px solid #E5DED6;border-radius:10px;background:#fff;color:#33353C;font:inherit;font-size:14.5px;font-weight:500;white-space:nowrap;cursor:pointer;transition:border-color .15s,background .15s,color .15s}.fl button span{font-size:13px;color:#767069}.fl button:hover{border-color:var(--ink)}.fl button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:#fff}.fl button[aria-pressed=true] span{color:#B9BBC4}
.gr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin:32px 0 0;padding:0;list-style:none}
.ev{position:relative;display:flex;flex-direction:column;border-radius:20px;background:#fff;box-shadow:0 0 0 1px #EFE9E2,0 16px 32px -24px rgba(80,55,35,.28);overflow:hidden;cursor:pointer;transition:transform .25s,box-shadow .25s}.ev[hidden]{display:none}
.bn{container-type:inline-size;position:relative;height:268px;padding:20px;overflow:hidden;background:#F8F2EB;isolation:isolate}.pe .bn{background:linear-gradient(110deg,#FFF3F2,#FFD3D7)}
.pe .bn::before{content:"";position:absolute;z-index:-1;right:-40px;bottom:-70px;width:250px;height:250px;border-radius:50%;background:#FFBAC1}
.pc{position:absolute;z-index:-1;right:0;top:0;bottom:0;width:64%;-webkit-mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 20%,#000 60%);mask-image:linear-gradient(90deg,transparent 0,rgba(0,0,0,.1) 20%,#000 60%)}.pc i{position:absolute;inset:0}.pc i:first-child:not(:only-child){clip-path:polygon(0 0,57% 0,42% 100%,0 100%)}.pc i+i{clip-path:polygon(58.500% 0,100% 0,100% 100%,43.500% 100%)}
.hl{margin:15px 0 0;width:64%}.hl span{display:block;font-size:15px;line-height:1.3;font-weight:600;letter-spacing:-.015em}.hl b{display:block;margin-top:2px;font-size:25px;line-height:1.1;font-weight:600;letter-spacing:-.034em;color:var(--rt);text-wrap:balance}
.ph{position:absolute;z-index:-1;right:2px;bottom:-34px;width:196px;height:auto;max-width:none}.pe .hl{width:52%}
.sp{position:absolute;left:14px;right:14px;bottom:14px;display:flex;align-items:center;height:54px;border-radius:12px;background:var(--ink);color:#fff}.sp .lg{width:42px;margin:0 9px 0 11px;flex:none}.sp p{flex:1;min-width:0;margin:0;padding:0 9px;border-left:1px solid #3F414A}.sp .d{padding-right:11px}.sp b{display:block;font-size:13px;line-height:1.3;font-weight:600;letter-spacing:-.005em;white-space:nowrap}.sp span{display:block;font-size:11.5px;line-height:1.3;letter-spacing:-.012em;color:#C6C3C0;text-wrap:balance}.sp .d{flex:none}
.bd{position:relative;display:flex;flex-direction:column;flex:1;padding:20px 22px 22px}.ct{align-self:flex-start;display:inline-flex;align-items:center;gap:7px;height:28px;margin:0;padding:0 11px 0 9px;border-radius:7px;background:#F8F3ED;font-size:13px;font-weight:500;color:#33353C}.ct svg{width:14px;height:14px}
.bd h3{margin-top:14px;min-height:2.7em;font-size:19px;line-height:1.35;font-weight:600;letter-spacing:-.02em;text-wrap:pretty}.st{margin-top:16px;padding-top:16px;border-top:1px solid var(--line)}.st span{display:block;font-size:13px;line-height:1.3;color:var(--g)}.st p{display:flex;align-items:center;gap:11px;margin:4px 0 0;font-size:16px;line-height:1.35}.st b{font-weight:600}.st i{width:1px;height:15px;background:#D8D0C7}
.ob{display:flex;align-items:center;justify-content:center;height:48px;margin-top:20px;border:1.500px solid var(--r);border-radius:10px;color:var(--rt);font-size:16px;font-weight:600;transition:background .2s,color .2s}
@media(hover:hover){.ev:hover{transform:translateY(-3px);box-shadow:0 0 0 1px #E9E1D8,0 26px 42px -24px rgba(80,55,35,.36)}.ev:hover .ob{background:var(--r);color:#fff}}.ob:active{background:#BE2330!important}
.mo{display:none}
/* sign up */
.rg{display:grid;grid-template-columns:minmax(0,1fr) 484px;margin-top:88px;border-radius:28px;background:#F9F5F0;overflow:hidden;scroll-margin:24px}
.vd{position:relative;display:block;min-height:540px;color:#fff}.vd>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:38% 50%}.vd .pl{position:absolute;left:50%;top:44%;display:grid;place-items:center;width:84px;height:84px;margin:-42px;border-radius:50%;background:#fff;color:var(--r);transition:transform .25s}.vd .pl svg{width:36px;height:36px;margin-left:4px}.vd:hover .pl{transform:scale(1.07)}
.vd .vs{position:absolute;left:24px;right:24px;bottom:24px;display:flex;align-items:center;height:76px;border-radius:16px;background:var(--ink)}.vs .lg{height:20px;margin:0 26px}.vs b{padding-left:26px;border-left:1px solid #3F414A;font-size:18px;font-weight:600;letter-spacing:-.012em}.vs span{margin-left:auto;padding-right:26px;font-size:15.5px;font-weight:600;color:#FF9AA3;white-space:nowrap}
.fm{padding:44px 44px 36px;scroll-margin-top:12px}.fm h2{margin:0;font-size:34px}.fm .yo{margin-top:8px;font-size:15.5px;line-height:1.5;color:var(--g)}.fm form{display:grid;gap:12px;margin-top:24px}.fm label{position:relative;display:block}
.fm :is(input,select){width:100%;height:52px;padding:0 16px;border:1px solid #DDD5CC;border-radius:10px;background:#fff;color:var(--ink);font:inherit;font-size:16px;transition:border-color .15s}.fm select{appearance:none;-webkit-appearance:none;padding-right:44px;text-overflow:ellipsis;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 6l4 4 4-4' fill='none' stroke='%23605C58' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") no-repeat right 14px center/18px;cursor:pointer}.fm ::placeholder{color:#767069;opacity:1}.fm :is(input,select):hover{border-color:#B9AFA4}.fm :is(input,select):focus{outline:0;border-color:var(--ink);box-shadow:0 0 0 1px var(--ink)}.fm .tel b{position:absolute;left:1px;top:1px;bottom:1px;display:grid;place-items:center;width:58px;border-right:1px solid #DDD5CC;border-radius:9px 0 0 9px;background:#FBF8F4;font-size:15px;font-weight:500}.fm .tel input{padding-left:74px}
.fm .wu{display:flex;align-items:center;gap:10px;justify-self:start;padding:5px 0;font-size:14.5px;line-height:20px;color:var(--g);cursor:pointer}.fm .wu input[type]{position:absolute;width:20px;height:20px;margin:0;padding:0;opacity:0;cursor:pointer}.fm .wu span{display:grid;place-items:center;flex:none;width:20px;height:20px;border-radius:6px;background:#fff;box-shadow:inset 0 0 0 1.5px #A79D92}.fm .wu svg{width:16px;height:16px;opacity:0}.fm .wu input:checked+span{background:var(--ink);box-shadow:none}.fm .wu input:checked+span svg{opacity:1}.fm .wu input:focus-visible+span{outline:2px solid var(--r);outline-offset:2px}
.fm .cta{width:100%;margin-top:4px}.fm .no{margin:2px 0 0;font-size:13.5px;text-align:center;color:var(--g)}.fm .ms{margin:0;font-size:14px;line-height:1.45;text-align:center;color:#B01F2C}.fm .ms[hidden]{display:none}.pick .fm select{animation:pk 1.4s ease}@keyframes pk{20%,60%{border-color:var(--r);box-shadow:0 0 0 3px rgba(238,44,60,.18)}}
/* stay connected */
.fo{display:flex;align-items:center;justify-content:space-between;gap:28px 40px;margin:80px 0 24px;padding:40px 48px;border-radius:28px;background:var(--ink);color:#fff}.fo h2{margin:0;font-size:32px}.fo h2 em{color:#FF6B77}.fo p{margin:8px 0 0;font-size:15.5px;line-height:1.5;color:#B9BBC4}.fo ul{display:flex;gap:10px;margin:0;padding:0;list-style:none}.fo a{display:inline-flex;align-items:center;gap:10px;height:48px;padding:0 20px 0 16px;border-radius:12px;background:#fff;color:var(--ink);font-size:15px;font-weight:600;transition:background .2s}.fo a:hover{background:#FFE3E6}.fo svg{width:22px;height:22px}.fo a:focus-visible{outline-color:#fff}
.wv .bar{position:fixed;z-index:30;left:0;right:0;bottom:0;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 16px calc(10px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid var(--line);font-size:14px;color:var(--g)}.wv .bar[hidden]{display:none}.bar b{color:var(--ink);font-weight:600}.bar .cta{height:46px;padding:0 20px}
@media(min-width:1024px){.wv .bar{display:none}.hb h1 em{max-width:8em}}
@media(max-width:1359px){.wv .w{padding:0 48px}}
@media(max-width:1239px){.hb .wa{transform:translateX(230px)}.hb .tx{padding-left:44px;width:calc(100% - 468px)}.hb h1 span{font-size:30px}.hb h1 em{font-size:56px}.lp{right:26px;width:min(530px,calc(100% - 510px))}.wv .nb .lg{margin:0 24px}.nb div{padding-left:20px}.gr{grid-template-columns:repeat(2,minmax(0,1fr))}.rg{grid-template-columns:minmax(0,1fr) 440px}.fm{padding:40px 36px 32px}}
@media(max-width:1023px){.wv .w{padding:0 32px}.hb .tx{width:auto;max-width:560px;padding:40px 36px 0}.hb h1 span{font-size:34px}.hb h1 em{font-size:58px}.hb .wa{top:auto;height:400px;transform:none}.lp{position:relative;right:auto;bottom:auto;width:auto;max-width:560px;margin:28px auto 0;padding:0 24px}.nb{position:relative;left:auto;right:auto;bottom:auto;margin:-30px 20px 20px;grid-template-columns:repeat(4,auto);justify-content:space-between;padding:20px 28px}.wv .nb .lg{display:none}.nb div{padding:0}.nb div:first-of-type{border:0}.nb div+div{padding-left:20px}.rg{grid-template-columns:1fr}.vd{min-height:400px}.fo{flex-direction:column;align-items:flex-start;padding:36px}main.wv{padding-bottom:78px}}
@media(max-width:767px){.wv .w{padding:0 16px}.tg{height:28px;font-size:12.5px}.hb{margin-top:16px;border-radius:22px}.hb .tx{padding:26px 20px 0}.hb h1{margin-top:18px}.hb h1 span{font-size:24px}.hb h1 em{margin-top:4px;font-size:43px}.hb .su{margin-top:16px;font-size:16px}.hb .ac{flex-direction:column;align-items:stretch;gap:14px;margin-top:22px;text-align:center;font-size:14.5px}.lp{margin-top:26px;padding:0 18px}.hb .wa{height:350px}
.nb{grid-template-columns:1fr 1fr;align-items:start;gap:16px 0;margin:-14px 12px 12px;padding:18px 20px;border-radius:16px}.nb dt{font-size:22px}.nb dd{font-size:13px}.nb div:nth-of-type(odd){padding:0;border:0}
.ls{padding-top:52px}.wv h2{margin-top:14px;font-size:30px}.fl{margin:0 -16px;padding:2px 16px;overflow-x:auto;scrollbar-width:none;scroll-padding:16px;width:calc(100% + 32px)}.fl::-webkit-scrollbar{display:none}.fl button{height:44px;flex:none}.lh{gap:20px}.gr{grid-template-columns:minmax(0,1fr);gap:18px;margin-top:20px}.bd{padding:18px 18px 18px}.bd h3{min-height:0;font-size:18px}.gr:not(.al)>.ev:nth-child(n+5){display:none}.mo{display:flex;width:100%;margin-top:18px;align-items:center;justify-content:center;height:50px;border:1px solid #D8D0C7;border-radius:10px;background:#fff;color:var(--ink);font:inherit;font-size:16px;font-weight:600;cursor:pointer}.mo[hidden]{display:none}
.rg{margin-top:52px;border-radius:22px}.vd{min-height:300px}.vd>img{object-position:72% 50%}.vd .pl{width:66px;height:66px;margin:-33px;top:40%}.vd .pl svg{width:28px;height:28px}.vd .vs{left:12px;right:12px;bottom:12px;height:62px;border-radius:14px}.vs .lg{display:none}.vs b{padding-left:18px;border:0;font-size:16px}.vs span{padding-right:18px;font-size:15px}.fm{padding:28px 20px 24px}.fm h2{font-size:28px}.fo{margin:52px 0 16px;padding:28px 20px;border-radius:22px}.fo h2{font-size:27px}.fo ul{flex-wrap:wrap;gap:8px;margin-right:-8px}.fo a{height:46px;gap:6px;padding:0 10px 0 9px;font-size:13.5px}.fo svg{width:18px;height:18px}}
/* narrower cards: the strip tightens, then leaves the date to "Starts on" just below it */
@container(max-width:351px){.sp{left:10px;right:10px;bottom:10px}.sp .lg{width:38px;margin:0 8px 0 10px}.sp p{padding:0 8px}.sp .d{padding-right:9px}.sp span{font-size:11.2px}}
@container(max-width:328px){.sp{left:12px;right:auto;bottom:12px}.sp .lg{width:46px;margin:0 12px}.sp p{padding:0 16px 0 12px}.sp span{font-size:12px}.sp .d{display:none}}
@container(max-width:300px){.hl b{font-size:22px}.ph{right:-20px}}
@container(max-width:260px){.sp .lg{display:none}.sp p{border:0}}
@media(min-width:1240px) and (max-width:1339px){.bd h3{font-size:18px}}
@media(prefers-reduced-motion:reduce){.wv *{transition:none!important;animation:none!important}}
'''
head='''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Upcoming Study Abroad Webinars | Free Expert Talks | upGrad</title>
<meta name="description" content="Free live sessions on scholarships, admissions, visas and funding to study abroad. Join the 20K+ learners who started their journey here.">
<meta name="theme-color" content="#FFFFFF">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/v3.css">
<style>
@font-face{font-family:"CircularXX TT";font-weight:400 450;font-style:normal;font-display:swap;src:local("CircularXX TT Book"),local("CircularXXTT-Book"),url("assets/fonts/CircularXXTT-Book.woff2") format("woff2")}
@font-face{font-family:"CircularXX TT";font-weight:500;font-style:normal;font-display:swap;src:local("CircularXX TT Medium"),local("CircularXXTT-Medium"),url("assets/fonts/CircularXXTT-Medium.woff2") format("woff2")}
@font-face{font-family:"CircularXX TT";font-weight:600 700;font-style:normal;font-display:swap;src:local("CircularXX TT Bold"),local("CircularXXTT-Bold"),url("assets/fonts/CircularXXTT-Bold.woff2") format("woff2")}
:root{--font-circular:"CircularXX TT","Circular XX","Figtree","Noto Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
</style>
'''
html=head+f'''<style>{css}</style>
</head>
<body class="bg-white">
{header}
<main id="top" class="wv"><div class="w">
<section class="hb" aria-labelledby="wv-t"><svg class="wa" viewBox="0 0 1240 604" preserveAspectRatio="xMaxYMid slice" aria-hidden="true"><path d="M470 632C620 571 690 449 800 306S1010 61 1270 41S1500 70 1660 190" fill="none" stroke="#FF5A5E" stroke-width="120" opacity=".55"/></svg><div class="tx"><span class="tg">{SPARK}Upcoming webinars</span>
<h1 id="wv-t"><span>Your study abroad questions,</span> <em>answered live by experts</em></h1>
<p class="su">Free sessions on scholarships, admissions, visas and funding. Join the 20K+ learners who started their journey here.</p>
<div class="ac"><a class="cta" href="#webinars">Explore Now {ARR}</a><span>Free · Live on Zoom · Expert Q&amp;A</span></div></div>
<div class="lp"><img src="assets/img/hero-learners.webp" width="1312" height="856" alt="" fetchpriority="high"></div>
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
<label class="wu"><input type="checkbox" name="whatsapp" checked><span><svg viewBox="0 0 16 16" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3.800 8.400 2.800 2.800 5.600-6"/></svg></span>Send me updates on WhatsApp</label>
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
