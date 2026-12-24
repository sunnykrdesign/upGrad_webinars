"""Build webinars-c.html: the red-hero card design in the side-panel layout.
The hero is a carousel of three slides (edit SLIDES below) with a light strip of numbers under it.
Wide cards run down the left; learner video and form share one panel on the right that stays in view
while the list scrolls; the footer runs edge to edge. Everything else (sessions, photos, behaviour)
comes from webinars-base.py, so edit it there.
The part above the "only webinars-c.html" line is also what the calendar page (webinars-list.py)
starts from: one still hero, and the numbers in the panel.
This page uses only the design system font (Circular, with Figtree standing in for it).
Run from the repo root: python3 preview/webinars-listing/build-webinars-c.py"""
import re
B={};exec(open('preview/webinars-listing/webinars-base.py').read(),B);h=B['html']
def cut(a,b,keep=0):
    i=h.index(a);j=h.index(b,i)+(0 if keep else len(b));return h[i:j]
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:80]);h=h.replace(a,b)
css='''
/* ---- layout C ---- */
main.wv{overflow:clip}  /* 'hidden' would stop the side panel from sticking */
.hb .tx{padding-bottom:58px}.lp{right:44px;bottom:0;width:min(652px,calc(100% - 582px))}
.lh{gap:0}.lh .in{margin:12px 0 0;font-size:17px;line-height:1.5;color:var(--g)}.lh .fl{margin-top:26px}
.co{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:48px;align-items:start;margin-top:32px}.co .gr{grid-template-columns:minmax(0,1fr);margin:0}
.sd{position:sticky;top:min(24px,calc(100vh - 742px));border-radius:22px;background:#F9F5F0;overflow:hidden}
.nu{padding:20px 26px 22px;background:var(--ink);color:#fff}.nu p{display:flex;justify-content:space-between;align-items:baseline;margin:0;font-size:13.5px;color:#B9B6B2}.nu p b{font:600 16px/1.3 "Plus Jakarta Sans",Figtree;letter-spacing:-.015em;color:#fff}.nu dl{display:grid;grid-template-columns:1fr 1fr;gap:14px 16px;margin:14px 0 0}.nu dt{font:600 25px/1.15 "Plus Jakarta Sans",Figtree;letter-spacing:-.025em}.nu dd{margin:3px 0 0;font-size:13.5px;line-height:1.35;color:#C6C3C0}
.lv{display:flex;align-items:center;gap:16px;padding:16px 26px;border-bottom:1px solid #EBE2D8;color:var(--ink);font-size:14.5px}.lv .th{position:relative;flex:none;width:104px;height:66px;border-radius:12px;background:url(assets/img/teen.jpg) 21% 24%/235%;overflow:hidden}.lv .pl{position:absolute;right:8px;bottom:8px;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#fff;color:var(--r);transition:transform .2s}.lv .pl svg{width:15px;height:15px;margin-left:2px}.lv:hover .pl{transform:scale(1.1)}.lv b{display:block;font-size:16px;line-height:1.35;font-weight:600;letter-spacing:-.012em}.lv .go{color:var(--rt);font-weight:600}
.sd .fm{padding:20px 26px 20px;scroll-margin:24px}.sd .fm h2{font-size:25px}.sd .fm form{gap:9px;margin-top:14px}.sd .fm .yo{margin-top:5px}.sd .fm :is(input,select){height:47px}.sd .fm .cta{height:50px}.fm.pick select{animation:pk 1.4s ease}
.fb{margin-top:88px;padding:60px 0 30px;background:var(--ink);color:#fff}.fb .lg{height:26px;width:auto;filter:none}.fb .to{display:flex;align-items:flex-end;justify-content:space-between;gap:28px 40px}.fb h2{margin:22px 0 0;font-size:34px}.fb h2 em{color:#FF6B77}.fb p{margin:8px 0 0;font-size:15.5px;line-height:1.5;color:#B9B6B2}.fb ul{display:flex;flex-wrap:wrap;gap:10px;margin:0;padding:0;list-style:none}.fb a{display:inline-flex;align-items:center;gap:10px;height:48px;padding:0 20px 0 16px;border-radius:12px;background:#fff;color:var(--ink);font-size:15px;font-weight:600;transition:background .2s}.fb a:hover{background:#FFE3E6}.fb a:focus-visible{outline-color:#fff}.fb ul svg{width:22px;height:22px}.fb .en{display:flex;justify-content:space-between;gap:8px 24px;margin-top:44px;padding-top:22px;border-top:1px solid #34363D;font-size:14px;color:#9C9A97}
/* the card, laid on its side */
@media(min-width:640px){.ev{flex-direction:row}.bn{flex:none;width:53%;height:auto;min-height:332px;padding:24px}.bn .hl{margin-top:20px}.bn .hl span{font-size:17px}.bn .hl b{margin-top:3px;font-size:31px}.bn .ph{width:246px;right:-2px;bottom:-44px}.pe .bn::before{width:310px;height:310px;right:-60px;bottom:-90px}.bd{padding:26px 28px 28px}.bd h3{min-height:0;margin:16px 0 18px;font-size:21px;line-height:1.32;letter-spacing:-.022em}.bd .st{margin-top:auto;padding-top:18px}.gr{gap:22px}}
@media(max-width:1359px){.co{gap:32px}}
@media(max-width:1239px){.lp{right:24px;width:min(540px,calc(100% - 536px))}}
@media(min-width:1080px) and (max-width:1199px){.co{grid-template-columns:minmax(0,1fr) 340px;gap:24px}.nu dl{column-gap:8px}.nu dd{font-size:13px;letter-spacing:-.01em}.bn{padding:22px}.bn .hl span{font-size:15px;letter-spacing:-.02em;white-space:nowrap}.bn .hl b{font-size:26px}.bn .ph{width:214px;right:-10px}.bd{padding:24px}.bd h3{font-size:19px}.sd .fm,.nu,.lv{padding-left:22px;padding-right:22px}}
@media(max-width:1079px){.co{grid-template-columns:minmax(0,1fr);gap:0}.sd{position:static;margin-top:56px}.wv .bar:not([hidden]){display:flex}main.wv{padding-bottom:0}}
@media(min-width:640px) and (max-width:1079px){.sd{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr auto}.nu{display:flex;flex-direction:column;justify-content:space-between;padding:32px}.nu dl{gap:26px 16px}.nu dt{font-size:30px}.lv{border:0;padding:24px 32px}.sd .fm{grid-area:1/2/3/3;padding:32px}}
@media(min-width:768px){.fb ul{flex:none;flex-wrap:nowrap}}
@media(max-width:1023px){.fb a{height:46px;gap:8px;padding:0 14px 0 11px;font-size:14.5px}.hb .tx{padding-bottom:0}.lp{right:auto;width:auto;max-width:600px;margin-top:30px}.hb .wa{height:330px}}
@media(max-width:767px){.lp{padding:0 14px;margin-top:26px}.hb .wa{height:200px}.lh .in{font-size:16px}.lh .fl{margin-top:20px}.co{margin-top:20px}.sd{margin-top:48px}.fb{margin-top:56px;padding:44px 0 26px}.fb .to{flex-direction:column;align-items:flex-start}.fb h2{font-size:28px}.fb ul{gap:8px;margin-right:-8px}.fb a{height:46px;gap:6px;padding:0 10px 0 9px;font-size:13.5px}.fb ul svg{width:18px;height:18px}.fb .en{flex-direction:column;margin-top:32px}}
@media(max-width:639px){.sd .fm,.nu,.lv{padding-left:20px;padding-right:20px}}
@media(min-width:640px) and (max-width:767px){.bn{width:50%}.bn .hl b{font-size:27px}.bn .ph{width:216px}.bd{padding:22px}.bd h3{font-size:20px}.gr{gap:18px}}
'''
r('</style>\n</head>',css+'</style>\n</head>')
# hero: the numbers go back to the side panel, so the learners stand on the hero's own edge
nb=cut('<dl class="nb">','</dl>');nums=nb[nb.index('<div>'):nb.rindex('</dl>')];r(nb,'')
# list on the left, one panel on the right
r('<div class="lh"><div>','<div class="lh"><div>');r('<em>Webinars</em></h2></div>','<em>Webinars</em></h2><p class="in">Pick a session, save your seat, and bring your questions for the live Q&amp;A.</p></div>')
form=re.search(r'<h2 id="wv-r">.*?</form>',h,re.S).group(0);rg=cut('<section class="rg"','</section>');r(rg,'')
r('<ul class="gr"','<div class="co"><div><ul class="gr"')
r('sessions</button></section>',f'''sessions</button></div>
<aside class="sd" aria-label="About upGrad Abroad and registration"><div class="nu"><p><b>upGrad Abroad</b>in numbers</p><dl>{nums}</dl></div>
<a class="lv vd" href="#" aria-label="Hear from our learners: watch now"><span class="th"><i class="pl">{B['PLAY']}</i></span><span><b>Hear from our learners</b><span class="go">Watch Now ›</span></span></a>
<div class="fm" id="register">{form}</div></aside></div></section>''')
h=h.replace('class="lv vd"','class="lv"');r("var v=q('.vd')","var v=q('.lv')")
# beside the list the form is already in view, so picking a session leaves the page where it is
r("block:innerWidth<1024?'start':'center'","block:innerWidth<1080?'start':'nearest'");r("var t=f.parentNode;","var t=r;")
# edge-to-edge footer
fo=cut('<footer class="fo">','</footer>');soc=re.search(r'<ul role="list">.*?</ul>',fo,re.S).group(0);r(fo+'\n</div>',f'''</div>
<footer class="fb"><div class="w"><div class="to"><div>{B['LOGO'].replace('alt=""','alt="upGrad"')}<h2>Let’s <em>stay connected</em></h2><p>New webinar dates, student stories and study abroad tips, every week.</p></div>{soc}</div><div class="en"><span>Upcoming Study Abroad Webinars</span><span>Free · Live on Zoom · Expert Q&amp;A</span></div></div></footer>
''');r("q('.fo')","q('.fb')")
# ---- from here on: only webinars-c.html ----
# the numbers move out of the panel, into the light strip under the hero
r(cut('<div class="nu">','</dl></div>')+'\n','');r('aria-label="About upGrad Abroad and registration"','aria-label="Registration"')
h=re.sub(r'\.nu [a-z ]+\{[^}]*\}|\.nu\{[^}]*\}','',h).replace('.sd .fm,.nu,.lv{','.sd .fm,.lv{');assert '.nu' not in h
r('calc(100vh - 742px)','calc(100vh - 560px)')
# styles
i=h.index('@media(min-width:640px) and (max-width:1079px){.sd{display:grid');j=h.index('\n',i)
h=h[:i]+'@media(min-width:640px) and (max-width:1079px){.lv{padding:22px 32px}.sd .fm{padding:28px 32px 30px}.sd .fm form{grid-template-columns:1fr 1fr;gap:12px}.sd .fm :is(.wu,.cta,.no,.ms){grid-column:1/-1}}'+h[j:]
r('.lp{right:auto;width:auto;max-width:600px;margin-top:30px}','.lp{right:auto;width:auto;max-width:600px;margin:auto auto 0;padding-top:30px}');r('.lp{padding:0 14px;margin-top:26px}.hb .wa{height:200px}','.lp{padding:26px 14px 0}.hb .wa{height:200px}')
r('</style>\n</head>','''/* ---- hero carousel: a row that scrolls sideways and stops on each slide ---- */
.hc{position:relative;margin-top:24px}.ht{position:relative;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scrollbar-width:none;border-radius:28px;overscroll-behavior-x:contain}.ht::-webkit-scrollbar{display:none}
.hb{flex:0 0 100%;min-width:0;margin:0;border-radius:0;scroll-snap-align:start;scroll-snap-stop:always}.hb .tx{padding:50px 0 96px 56px}
.hb .hh{margin-top:22px;font-weight:500}.hb .hh em{color:inherit}.wv :is(h1,h2,h3),.hl b{font-weight:500}
.ha{position:absolute;z-index:3;top:50%;display:grid;place-items:center;width:48px;height:48px;margin-top:-24px;border:1px solid #E9E1D8;border-radius:50%;background:#fff;color:var(--ink);box-shadow:0 6px 18px -6px rgba(80,55,35,.28);cursor:pointer;transition:background .15s,color .15s}.ha:hover{background:var(--ink);color:#fff}.ha svg{width:20px;height:20px}.ha.pv{left:-24px}.ha.pv svg{transform:rotate(180deg)}.ha.nx{right:-24px}
.hd{position:absolute;z-index:3;left:48px;bottom:28px;display:flex;align-items:center;color:#fff;transition:color .3s}.hd button{display:grid;place-items:center;height:32px;min-width:26px;padding:0 6px;border:0;background:none;color:inherit;cursor:pointer}.hd i{display:block;width:9px;height:9px;border-radius:9px;background:currentColor;opacity:.45;transition:width .25s,opacity .25s}.hd button:hover i{opacity:.8}.hd [aria-current] i{width:30px;opacity:1}.hd .pz{width:28px;margin-left:4px;padding:0}.hd svg{width:15px;height:15px}.hd .pz .go,.hd .pz.off .st{display:none}.hd .pz.off .go{display:block}
.hc :is(.hd,.hb) :focus-visible{outline-color:currentColor}
/* slide 2: the next session and its speaker */
.s2{background:linear-gradient(105deg,#FFF0F1,#FFDDE0 60%,#FFD0D5);color:var(--ink)}.hc.l2 .hd{color:var(--ink)}.s2 .hh em{color:var(--rt)}.s2 .su{color:#4A4745}.s2 .cta,.s3 .cta{background:var(--r);color:#fff}:is(.s2,.s3) .cta:hover{background:#F15663}:is(.s2,.s3) .cta:active{background:#BE2330}
.sk{position:absolute;right:64px;bottom:0;width:480px;height:100%}.sk::before{content:"";position:absolute;right:0;bottom:-130px;width:480px;height:480px;border-radius:50%;background:#FFB3BB}.sk img{position:absolute;left:50%;bottom:-64px;width:392px;max-width:none;height:auto;transform:translateX(-48%)}
.sk p{position:absolute;left:-36px;bottom:44px;margin:0;padding:13px 18px 14px;border-left:4px solid var(--r);background:#fff;box-shadow:0 10px 26px -10px rgba(120,40,50,.3);font-size:14px;line-height:1.35;color:var(--g)}.sk b{display:block;font-size:17px;font-weight:600;color:var(--ink)}
/* slide 3: a photo with the text on its dark side */
.s3{background:#17181C}.cp{position:absolute;inset:0 0 0 30%;background:url(assets/img/campus.jpg) 60% 62%/cover}.cp::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#17181C 0,rgba(23,24,28,.8) 12%,rgba(23,24,28,.28) 36%,rgba(23,24,28,0) 62%)}
/* the light strip */
.nm{display:grid;grid-template-columns:repeat(4,1fr);margin:16px 0 0;padding:24px 0;border-radius:20px;background:#F9F5F0}.nm div{padding:2px 20px 2px 56px;border-left:1px solid #E6DCD1}.nm div:first-child{border:0}.nm dt{font-size:30px;line-height:1.15;font-weight:500;letter-spacing:-.025em;white-space:nowrap}.nm dd{margin:4px 0 0;font-size:15px;line-height:1.35;color:var(--g)}
@media(max-width:1239px){.hb .tx{padding-left:44px}.hd{left:36px}.sk{right:24px;width:420px}.sk::before{width:420px;height:420px}.sk img{width:360px}.nm div{padding-left:36px}.nm dt{font-size:27px}}
@media(max-width:1023px){.hb{display:flex;flex-direction:column}.hb .tx{width:auto;max-width:560px;padding:40px 36px 0}.hd{left:auto;right:30px;top:39px;bottom:auto}.sk{position:relative;right:auto;width:420px;height:380px;margin:auto auto 0}.sk p{left:-60px;bottom:32px}.sk img{width:330px;bottom:-70px}.sk::before{bottom:-150px}.cp{inset:34% 0 0}.cp::after{background:linear-gradient(180deg,#17181C 0,rgba(23,24,28,.55) 34%,rgba(23,24,28,0) 75%)}.nm{grid-template-columns:1fr 1fr 1fr 1.3fr}.nm div{padding:2px 10px 2px 24px}.nm dt{font-size:25px}.nm dd{font-size:14px}}
@media(max-width:767px){.hc{margin-top:16px}.ht{border-radius:22px}.ha{display:none}.hb .tx{padding:26px 20px 0}.hb .hh{margin-top:18px}.hd{right:14px;top:24px}.sk{width:100%;height:290px;margin-top:auto;overflow:hidden}.sk::before{left:50%;right:auto;width:330px;height:330px;margin-left:-165px;bottom:-120px}.sk img{width:262px;bottom:-62px}.sk p{left:20px;bottom:18px;padding:10px 14px 11px;font-size:13px}.sk b{font-size:15px}.cp{inset:auto 0 0;height:330px;background-position:22% 100%}
.nm{grid-template-columns:1fr 1fr;gap:18px 0;margin-top:12px;padding:20px 0;border-radius:18px}.nm div{padding:0 10px 0 20px}.nm div:nth-child(odd){border:0}.nm dt{font-size:24px}}
@media(max-width:359px){.hd{right:8px}.hd button{min-width:24px;padding:0 4px}.hd i{width:7px;height:7px}.hd [aria-current] i{width:16px}.hd .pz{width:24px;margin-left:0}}
'''+'</style>\n</head>')
# three slides: (style, tag, small line, big line, text, facts, link, session number, picture as "behind@in front")
wave=cut('<svg class="wa"','</svg>');lp=cut('<div class="lp">','</div>')
SLIDES=[('s1','Upcoming webinars','Your study abroad questions,','answered live by experts','Free sessions on scholarships, admissions, visas and funding. Join the 20K+ learners who started their journey here.','Free · Live on Zoom · Expert Q&amp;A','#register',0,wave+'@'+lp),
 ('s2','Free Expert Talk','Exclusive scholarships:','How to save 60% abroad','Find out which scholarships you qualify for, how to apply, and how to fund the rest.','Mon, 7 Dec · 7:30 PM IST',B['PAGE'][0],0,'@<div class="sk"><img src="assets/img/speaker-cutout.webp" width="640" height="897" alt=""><p><b>Dr. Meera Krishnan</b>Head of Scholarships &amp; Admissions</p></div>'),
 ('s3','Free Expert Talk','2027 intakes:','Apply before it’s too late','See which top 100 universities are open for 2027, and what to get ready first.','Sat, 12 Dec · 7:30 PM IST','#register',4,'<div class="cp"></div>@')]
def slide(k,s):
    c,tag,a,b,su,fa,href,n,pic=s;back,front=pic.split('@');H='h1 id="wv-t"' if k==0 else 'h2'
    return f'''<div class="hb {c}" role="group" aria-roledescription="slide" aria-label="{k+1} of {len(SLIDES)}">{back}<div class="tx"><span class="tg">{B['SPARK']}{tag}</span>
<{H} class="hh"><span>{a}</span> <em>{b}</em></{H[:2]}><p class="su">{su}</p>
<div class="ac"><a class="cta" href="{href}"{f' data-i="{n}"' if n else ''}>Register Now {B['ARR']}</a><span>{fa}</span></div></div>{front}</div>'''
AR=B['ARR'].replace(' class="ar"','')
r(cut('<section class="hb"','</section>'),f'''<section class="hc" aria-roledescription="carousel" aria-label="Featured webinars"><div class="ht">
{chr(10).join(slide(k,s) for k,s in enumerate(SLIDES))}
</div><button type="button" class="ha pv" aria-label="Previous slide">{AR}</button><button type="button" class="ha nx" aria-label="Next slide">{AR}</button>
<div class="hd">{''.join(f'<button type="button" aria-label="Slide {k+1}"><i></i></button>' for k in range(len(SLIDES)))}<button type="button" class="pz" aria-label="Pause the slides"><svg class="st" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 3h3v10H4zM9 3h3v10H9z" fill="currentColor"/></svg><svg class="go" viewBox="0 0 16 16" aria-hidden="true"><path d="M4.500 2.500v11l9-5.500z" fill="currentColor"/></svg></button></div></section>
<dl class="nm" aria-label="upGrad Abroad in numbers">{nums}</dl>''')
h=h.replace('.hb h1','.hb .hh')
# one font on this page
h=h.replace('font-family:"Plus Jakarta Sans",Figtree,sans-serif','font-family:var(--font-circular)').replace('"Plus Jakarta Sans",Figtree','var(--font-circular)');r('&family=Plus+Jakarta+Sans:wght@500;600','')
assert 'Jakarta' not in h
# the slides move on by themselves once round, then rest; any touch, click, key or the pause button stops them
r("var bar=q('.bar');","""var hc=q('.hc'),ht=q('.ht'),sl=Q('.hb'),dt=Q('.hd button:not(.pz)'),pz=q('.pz'),cur=0,left=sl.length,tm=0,over=false,inview=true;
function mark(i){cur=i;hc.classList.toggle('l2',i===1);dt.forEach(function(d,k){if(k===i)d.setAttribute('aria-current','true');else d.removeAttribute('aria-current')});sl.forEach(function(x,k){x.setAttribute('aria-hidden',String(k!==i));x.querySelector('a').tabIndex=k===i?0:-1})}
function to(i){i=(i+sl.length)%sl.length;ht.scrollTo({left:i*ht.clientWidth,behavior:still?'auto':'smooth'})}
function stop(){clearInterval(tm);tm=0;pz.classList.add('off');pz.setAttribute('aria-label','Play the slides')}
function play(n){left=n;clearInterval(tm);pz.classList.remove('off');pz.setAttribute('aria-label','Pause the slides');tm=setInterval(function(){if(over||!inview||document.hidden)return;to(cur+1);if(--left<=0)stop()},6000)}
ht.addEventListener('scroll',function(){var i=Math.round(ht.scrollLeft/ht.clientWidth);if(i!==cur&&sl[i])mark(i)},{passive:true});addEventListener('resize',function(){ht.scrollTo({left:cur*ht.clientWidth,behavior:'auto'})});
q('.pv').addEventListener('click',function(){stop();to(cur-1)});q('.nx').addEventListener('click',function(){stop();to(cur+1)});dt.forEach(function(d,k){d.addEventListener('click',function(){stop();to(k)})});
pz.addEventListener('click',function(){if(tm)stop();else{to(cur+1);play(Infinity)}});['touchstart','wheel'].forEach(function(x){ht.addEventListener(x,function(e){if(x==='touchstart'||Math.abs(e.deltaX)>Math.abs(e.deltaY))stop()},{passive:true})});
hc.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();stop();to(cur+d)}});hc.addEventListener('focusin',function(e){if(e.target!==pz&&e.target.matches(':focus-visible'))stop()});
hc.addEventListener('mouseenter',function(){over=true});hc.addEventListener('mouseleave',function(){over=false});if('IntersectionObserver' in window)new IntersectionObserver(function(l){inview=l[0].isIntersecting},{threshold:.4}).observe(hc);
Q('.hb .cta[data-i]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();choose(a.dataset.i)})});mark(0);if(still)stop();else play(sl.length);
var bar=q('.bar');""");r("[q('.hb'),r,","[hc,r,")
open('webinars-c.html','w').write(h);print('webinars-c.html',len(h))
