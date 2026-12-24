"""Build webinars-c.html: the red-hero card design in the side-panel layout.
The hero is a carousel of three slides (edit SLIDES below) with a strip of numbers under it.
Wide cards run down the left; numbers, what to expect and the learner video share one panel on the
right that stays in view while the list scrolls; the footer runs edge to edge. Every Register Now
opens the webinar pages' own popup (preview/register-popup/add-popup.py), filled in with the session. Everything else (sessions, photos, behaviour)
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
# styles
r('.lp{right:auto;width:auto;max-width:600px;margin-top:30px}','.lp{right:auto;width:auto;max-width:600px;margin:auto auto 0;padding-top:30px}');r('.lp{padding:0 14px;margin-top:26px}.hb .wa{height:200px}','.lp{padding:26px 14px 0}.hb .wa{height:200px}')
r('</style>\n</head>','''/* ---- hero carousel: a row that scrolls sideways and stops on each slide ---- */
.hc{position:relative;margin-top:24px}.ht{position:relative;display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scrollbar-width:none;border-radius:28px;overscroll-behavior-x:contain}.ht::-webkit-scrollbar{display:none}
.hb{flex:0 0 100%;min-width:0;margin:0;border-radius:0;scroll-snap-align:start;scroll-snap-stop:always}.hb .tx{padding:50px 0 96px 56px}
.hb .hh{margin-top:22px;font-weight:500}.hb .hh em{color:inherit}.wv :is(h1,h2,h3),.hl b{font-weight:500}
.hd{position:absolute;z-index:3;left:48px;bottom:28px;display:flex;align-items:center;color:#fff;transition:color .3s}.hd button{display:grid;place-items:center;height:32px;min-width:26px;padding:0 6px;border:0;background:none;color:inherit;cursor:pointer}.hd i{display:block;width:9px;height:9px;border-radius:9px;background:currentColor;opacity:.45;transition:width .25s,opacity .25s}.hd button:hover i{opacity:.8}.hd [aria-current] i{width:30px;opacity:1}.hd .pz{width:28px;margin-left:4px;padding:0}.hd svg{width:15px;height:15px}.hd .i-play,.hd .off .i-pause{display:none}.hd .off .i-play{display:block}
.hc :is(.hd,.hb) :focus-visible{outline-color:currentColor}
/* slide 2: the next session and its speaker */
.s2{background:linear-gradient(105deg,#FFF0F1,#FFDDE0 60%,#FFD0D5);color:var(--ink)}.hc.l2 .hd{color:var(--ink)}.s2 .hh em{color:var(--rt)}.s2 .su{color:#4A4745}.s2 .cta,.s3 .cta{background:var(--r);color:#fff}:is(.s2,.s3) .cta:hover{background:#F15663}:is(.s2,.s3) .cta:active{background:#BE2330}
.sk{position:absolute;right:64px;bottom:0;width:480px;height:100%}.sk::before{content:"";position:absolute;right:0;bottom:-130px;width:480px;height:480px;border-radius:50%;background:#FFB3BB}.sk img{position:absolute;left:50%;bottom:-64px;width:392px;max-width:none;height:auto;transform:translateX(-48%)}
.sk p{position:absolute;left:-36px;bottom:44px;margin:0;padding:13px 18px 14px;border-left:4px solid var(--r);background:#fff;box-shadow:0 10px 26px -10px rgba(120,40,50,.3);font-size:14px;line-height:1.35;color:var(--g)}.sk b{display:block;font-size:17px;font-weight:600;color:var(--ink)}
/* slide 3: a photo with the text on its dark side */
.s3{background:#17181C}.cp{position:absolute;inset:0 0 0 30%;background:url(assets/img/campus.jpg) 60% 62%/cover}.cp::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#17181C 0,rgba(23,24,28,.8) 12%,rgba(23,24,28,.28) 36%,rgba(23,24,28,0) 62%)}
/* the numbers strip, edge to edge. Three options to choose from: <html data-strip="1|2|3">.
   1 dark band, 2 the hero stands on the dark band, 3 red band with a title. Keep one, delete the other two. */
.nm{position:relative;isolation:isolate;margin-top:32px;padding:36px 0 38px;color:#fff}.nm::before{content:"";position:absolute;z-index:-1;inset:0 -100vw;background:var(--ink)}.nm p{display:none}
.nm dl{display:grid;grid-template-columns:1fr 1fr 1fr 1.08fr;margin:0}.nm dt{font-size:50px;line-height:1.08;font-weight:500;letter-spacing:-.035em;white-space:nowrap}.nm dt i{font-style:normal;color:#FF6472}.nm dd{margin:7px 0 0;font-size:17px;line-height:1.35;color:#CFCCC9}
[data-strip="1"] .nm div+div{padding-left:36px;border-left:1px solid #3B3D45}
[data-strip="2"] .hc{z-index:1}[data-strip="2"] .ht{box-shadow:0 0 0 1px rgba(255,255,255,.14)}[data-strip="2"] .nm{margin-top:0;padding:44px 0 50px}[data-strip="2"] .nm::before{top:-190px}[data-strip="2"] .nm div{text-align:center}[data-strip="2"] .nm dt{font-size:56px}
[data-strip="3"] .nm{display:grid;grid-template-columns:236px minmax(0,1fr);align-items:center;padding:32px 0 34px}[data-strip="3"] .nm::before{background:linear-gradient(100deg,#B81826,#D3202E 60%,#DB2533)}[data-strip="3"] .nm p{display:block;margin:0;font-size:24px;line-height:1.25;font-weight:500;letter-spacing:-.022em}[data-strip="3"] .nm p span{display:block}[data-strip="3"] .nm dl{grid-template-columns:auto auto auto auto;justify-content:space-between}[data-strip="3"] .nm div{padding-left:28px;border-left:1px solid rgba(255,255,255,.34)}[data-strip="3"] .nm dt{font-size:42px}[data-strip="3"] .nm dt i{color:inherit}[data-strip="3"] .nm dd{margin-top:4px;font-size:16px;color:#fff}
.hc~.ls{padding-top:72px}
@media(max-width:1239px){.hb .tx{padding-left:44px}.hd{left:36px}.sk{right:24px;width:420px}.sk::before{width:420px;height:420px}.sk img{width:360px}.nm dt{font-size:42px}.nm dd{font-size:16px}[data-strip="1"] .nm div+div{padding-left:26px}[data-strip="2"] .nm dt{font-size:46px}[data-strip="3"] .nm{grid-template-columns:172px minmax(0,1fr)}[data-strip="3"] .nm p{font-size:21px}[data-strip="3"] .nm dt{font-size:34px}[data-strip="3"] .nm dd{font-size:14.5px}[data-strip="3"] .nm div{padding-left:20px}}
@media(max-width:1023px){.hb{display:flex;flex-direction:column}.hb .tx{width:auto;max-width:560px;padding:40px 36px 0}.hd{left:auto;right:30px;top:39px;bottom:auto}.sk{position:relative;right:auto;width:420px;height:380px;margin:auto auto 0}.sk p{left:-60px;bottom:32px}.sk img{width:330px;bottom:-70px}.sk::before{bottom:-150px}.cp{inset:34% 0 0}.cp::after{background:linear-gradient(180deg,#17181C 0,rgba(23,24,28,.55) 34%,rgba(23,24,28,0) 75%)}.nm{padding:30px 0 32px}.nm dt{font-size:34px}.nm dd{font-size:14.5px}[data-strip="1"] .nm div+div{padding-left:20px}[data-strip="2"] .nm{padding:36px 0 40px}[data-strip="2"] .nm dt{font-size:36px}[data-strip="3"] .nm{display:block}[data-strip="3"] .nm p{margin-bottom:18px}[data-strip="3"] .nm p span{display:inline}[data-strip="3"] .nm div{padding-left:18px}[data-strip="3"] .nm div:first-child{padding-left:0;border:0}}
@media(max-width:767px){.hc{margin-top:16px}.ht{border-radius:22px}.hb .tx{padding:26px 20px 0}.hb .hh{margin-top:18px}.hd{right:14px;top:24px}.sk{width:100%;height:290px;margin-top:auto;overflow:hidden}.sk::before{left:50%;right:auto;width:330px;height:330px;margin-left:-165px;bottom:-120px}.sk img{width:262px;bottom:-62px}.sk p{left:20px;bottom:18px;padding:10px 14px 11px;font-size:13px}.sk b{font-size:15px}.cp{inset:auto 0 0;height:330px;background-position:22% 100%}
.hc~.ls{padding-top:48px}.nm{margin-top:20px;padding:26px 0 28px}:root .nm dl{grid-template-columns:1fr 1fr;gap:22px 0}.nm dt,[data-strip="2"] .nm dt,[data-strip="3"] .nm dt{font-size:34px}.nm dd,[data-strip="3"] .nm dd{margin-top:3px;font-size:14.5px}:root .nm div:nth-child(odd){padding-left:0;border:0}:root .nm div:nth-child(even){padding-left:20px}[data-strip="2"] .nm{padding:28px 0 32px}[data-strip="2"] .nm::before{top:-230px}:root[data-strip="2"] .nm div{padding:0}[data-strip="3"] .nm{padding:24px 0 26px}}
@media(max-width:359px){.hd{right:8px}.hd button{min-width:24px;padding:0 4px}.hd i{width:7px;height:7px}.hd [aria-current] i{width:16px}.hd .pz{width:24px;margin-left:0}:root .nm dt{font-size:30px}.nm dd,[data-strip="3"] .nm dd{font-size:14px}:root .nm div:nth-child(even){padding-left:14px}}
'''+'</style>\n</head>')
# three slides: (style, tag, small line, big line, text, facts, session number (0 = visitor chooses), picture as "behind@in front")
wave=cut('<svg class="wa"','</svg>');lp=cut('<div class="lp">','</div>')
SLIDES=[('s1','Upcoming webinars','Your study abroad questions,','answered live by experts','Free sessions on scholarships, admissions, visas and funding. Join the 20K+ learners who started their journey here.','Free · Live on Zoom · Expert Q&amp;A',0,wave+'@'+lp),
 ('s2','Free Expert Talk','Exclusive scholarships:','How to save 60% abroad','Find out which scholarships you qualify for, how to apply, and how to fund the rest.','Mon, 7 Dec · 7:30 PM IST',1,'@<div class="sk"><img src="assets/img/speaker-cutout.webp" width="640" height="897" alt=""><p><b>Dr. Meera Krishnan</b>Head of Scholarships &amp; Admissions</p></div>'),
 ('s3','Free Expert Talk','2027 intakes:','Apply before it’s too late','See which top 100 universities are open for 2027, and what to get ready first.','Sat, 12 Dec · 7:30 PM IST',4,'<div class="cp"></div>@')]
def slide(k,s):
    c,tag,a,b,su,fa,n,pic=s;back,front=pic.split('@');H='h1 id="wv-t"' if k==0 else 'h2'
    return f'''<div class="hb {c}" role="group" aria-roledescription="slide" aria-label="{k+1} of {len(SLIDES)}">{back}<div class="tx"><span class="tg">{B['SPARK']}{tag}</span>
<{H} class="hh"><span>{a}</span> <em>{b}</em></{H[:2]}><p class="su">{su}</p>
<div class="ac"><a class="cta" href="#register" data-register{f' data-i="{n}"' if n else ''}>Register Now {B['ARR']}</a><span>{fa}</span></div></div>{front}</div>'''
r(cut('<section class="hb"','</section>'),f'''<section class="hc" aria-roledescription="carousel" aria-label="Featured webinars"><div class="ht">
{chr(10).join(slide(k,s) for k,s in enumerate(SLIDES))}
</div>
<div class="hd">{''.join(f'<button type="button" aria-label="Slide {k+1}"><i></i></button>' for k in range(len(SLIDES)))}<button type="button" class="pz" aria-label="Pause the slides"><svg class="i-pause" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 3h3v10H4zM9 3h3v10H9z" fill="currentColor"/></svg><svg class="i-play" viewBox="0 0 16 16" aria-hidden="true"><path d="M4.500 2.500v11l9-5.500z" fill="currentColor"/></svg></button></div></section>
<div class="nm"><p aria-hidden="true">upGrad Abroad <span>in numbers</span></p><dl aria-label="upGrad Abroad in numbers">{nums.replace("+</dt>","<i>+</i></dt>")}</dl></div>''')
h=h.replace('.hb h1','.hb .hh')
# one font on this page
h=h.replace('font-family:"Plus Jakarta Sans",Figtree,sans-serif','font-family:var(--font-circular)').replace('"Plus Jakarta Sans",Figtree','var(--font-circular)');r('&family=Plus+Jakarta+Sans:wght@500;600','')
assert 'Jakarta' not in h
# the slides move on by themselves once round, then rest; any touch, click, key or the pause button stops them
r("var bar=q('.bar');","""var hc=q('.hc'),ht=q('.ht'),sl=Q('.hb'),dt=Q('.hd button:not(.pz)'),pz=q('.pz'),cur=0,left=sl.length,tm=0,over=false,inview=true;
function mark(i){cur=i;hc.classList.toggle('l2',i===1);dt.forEach(function(d,k){if(k===i)d.setAttribute('aria-current','true');else d.removeAttribute('aria-current')});sl.forEach(function(x,k){x.setAttribute('aria-hidden',String(k!==i));x.querySelector('a').tabIndex=k===i?0:-1})}
function to(i){i=(i+sl.length)%sl.length;ht.scrollTo({left:i*ht.clientWidth,behavior:still?'auto':'smooth'})}
function stop(){clearInterval(tm);tm=0;pz.classList.add('off');pz.setAttribute('aria-label','Play the slides')}
function play(n){left=n;clearInterval(tm);pz.classList.remove('off');pz.setAttribute('aria-label','Pause the slides');tm=setInterval(function(){if(over||!inview||document.hidden||!M.hidden)return;to(cur+1);if(--left<=0)stop()},6000)}
ht.addEventListener('scroll',function(){var i=Math.round(ht.scrollLeft/ht.clientWidth);if(i!==cur&&sl[i])mark(i)},{passive:true});addEventListener('resize',function(){ht.scrollTo({left:cur*ht.clientWidth,behavior:'auto'})});
dt.forEach(function(d,k){d.addEventListener('click',function(){stop();to(k)})});
pz.addEventListener('click',function(){if(tm)stop();else{to(cur+1);play(Infinity)}});['touchstart','wheel'].forEach(function(x){ht.addEventListener(x,function(e){if(x==='touchstart'||Math.abs(e.deltaX)>Math.abs(e.deltaY))stop()},{passive:true})});
hc.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();stop();to(cur+d)}});hc.addEventListener('focusin',function(e){if(e.target!==pz&&e.target.matches(':focus-visible'))stop()});
hc.addEventListener('mouseenter',function(){over=true});hc.addEventListener('mouseleave',function(){over=false});if('IntersectionObserver' in window)new IntersectionObserver(function(l){inview=l[0].isIntersecting},{threshold:.4}).observe(hc);
mark(0);if(still)stop();else play(sl.length);
var bar=q('.bar');""");r("[q('.hb'),r,","[hc,")
# the panel tells people about the webinars instead of holding a form
IC=lambda p:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
EXPECT=[('<rect x="3" y="6" width="12.500" height="12" rx="3"/><path d="m15.500 10.500 5.500-3v9l-5.500-3"/>','Live on Zoom','Every session starts at 7:30 PM IST.'),
 ('<path d="M4 5h16v11H10.500L6 19.500V16H4z"/><path d="M8.500 9.200h7M8.500 12h4.500"/>','Your questions, answered','Ask an expert in the live Q&amp;A.'),
 ('<rect x="3" y="5.500" width="18" height="13" rx="2.500"/><path d="m3.800 7.300 8.200 6 8.200-6"/>','Free to join','Your Zoom link comes by email.'),
 ('<circle cx="9" cy="8.500" r="3.200"/><path d="M3 19c.4-3.300 2.800-5 6-5s5.600 1.700 6 5M15.500 5.600a3.200 3.200 0 0 1 0 5.800M17.500 14.400c2 .7 3.200 2.300 3.500 4.600"/>','Open to everyone','Students, graduates, working professionals and parents.')]
form=cut('<div class="fm" id="register">','</form></div>');r(form,'')
lv=cut('<a class="lv"','</a>');r(lv,'<div class="xp"><h3>What to expect</h3><ul role="list">'+''.join(f'<li><i>{IC(i)}</i><p><b>{a}</b>{b}</p></li>' for i,a,b in EXPECT)+'</ul></div>\n'+lv)
r('aria-label="About upGrad Abroad and registration"','aria-label="About these webinars"')
# every Register Now opens the popup; a session with its own page still links to it from its title
n=0
def ob(m):
    global n;n+=1;return f'<a class="ob" href="#register" data-register data-i="{n}">'
h=re.sub(r'<a class="ob" href="[^"]*">',ob,h);assert n==len(B['W'])
for i,u in B['PAGE'].items():
    a=h.index(f'data-i="{i+1}">');j=h.index('<h3>',a)+4;k=h.index('</h3>',j);h=h[:j]+f'<a href="{u}">{h[j:k]}</a>'+h[k:]
r('<a class="cta" href="#register">Register Now</a></div></main>','<a class="cta" href="#register" data-register>Register Now</a></div></main>')
# the popup, with a webinar picker that shows only when no session was chosen
Z={};src=open('preview/register-popup/add-popup.py').read();exec(src[:src.index('for p in PAGES:')],Z);pop,pjs=Z['HTML'],Z['JS']
def pr(a,b):
    global pop
    assert pop.count(a)==1,(pop.count(a),a);pop=pop.replace(a,b)
day=lambda x:f"{x.split(', ')[1]}, {int(x[:2])} {x.split()[1][:-1]}"
NM={1:'Study Abroad Without Burning a Hole in Your Pocket'}  # shares its card title with the first session, so its headline names it
D=[day(w[3]) for w in B['W']];T=[NM.get(i,w[2]) for i,w in enumerate(B['W'])];span=' to '.join(x.split(', ')[1] for x in (D[0],D[-1]))
opts=f'<option value="" data-t="Upcoming Study Abroad Webinars" data-n="{len(D)} free expert talks" data-d="{span}, 7:30 PM IST">All upcoming webinars</option>'+''.join(f'<option value="{i+1}" data-t="{T[i]}" data-n="Free expert talk" data-d="{D[i]}, 7:30 PM IST">{D[i]} · {T[i]}</option>' for i in range(len(D)))
pr('<h2>Find the scholarship that takes you there.</h2>','<h2 id="rp-ti"></h2>');pr('Scholarships you qualify for','<span id="rp-n"></span>');pr('Mon, 7 Dec, 7:30 PM IST','<span id="rp-d"></span>')
pr('<div class="rp-fields">',f'<div class="rp-fields"><div class="rp-f" id="rp-pick"><label for="rp-session">Webinar</label><div class="rp-box"><select id="rp-session" name="session">{opts}</select></div></div>')
pr('before the session.','before <span id="rp-when">the session</span>.')
for a,b in [(":inp('name');setTimeout",":$('#rp-pick').hidden?inp('name'):inp('session');setTimeout"),("whatsapp:inp('whatsapp').checked}","whatsapp:inp('whatsapp').checked,session:inp('session').value||'all'}")]:
    assert pjs.count(a)==1,a;pjs=pjs.replace(a,b)
r('<script>(function(){',pop+'\n<script>(function(){');r('</body>',pjs+'\n</body>')
# script: the form's code goes, the popup is told which session was picked
r("r=q('#register'),f=r.querySelector('form'),s=f.querySelector('select'),m=f.querySelector('.ms'),","M=q('#register'),")
i=h.index("/* a session's button picks it");j=h.index("var g=q('.gr')",i)
h=h[:i]+"""/* review only: which numbers strip shows, set by the review panel or ?strip=2 on the address. Remove with the unused options. */
function strip(n){if(/^[123]$/.test(n))document.documentElement.setAttribute('data-strip',n)}strip((/[?&]strip=([123])/.exec(location.search)||[])[1]);addEventListener('message',function(e){if(e.source===parent&&e.data)strip(e.data.strip)});
/* the popup shows the session whose button opened it; opened from anywhere else, it asks which one */
var pk=q('#rp-pick'),ps=q('#rp-session'),was=null;
function about(){var o=ps.options[ps.selectedIndex];q('#rp-ti').textContent=o.dataset.t;q('#rp-n').textContent=o.dataset.n;q('#rp-d').textContent=o.dataset.d;q('#rp-when').textContent=ps.value?'the session':'each session'}
function choose(i){var d=M.querySelector('.rp-done'),f=M.querySelector('form');if(!d.hidden&&was!==i){d.hidden=true;f.hidden=false;M.querySelector('.rp-card').dataset.step='details';M.setAttribute('aria-labelledby','rp-t1')}was=i;if(d.hidden){pk.hidden=!!i;ps.value=i;about()}}
ps.addEventListener('change',about);choose('');Q('[data-register]').forEach(function(a){a.addEventListener('click',function(){choose(a.dataset.i||'')})});
/* a click anywhere on a card opens it too */
Q('.ev').forEach(function(c){c.addEventListener('click',function(e){if(e.target.closest('a'))return;var a=c.querySelector('.ob');a.focus({preventScroll:true});a.click()})});
"""+h[j:]
i=h.index("bar.querySelector('a').addEventListener");j=h.index("var v=q('.lv')",i);h=h[:i]+h[j:]
i=h.index("f.addEventListener('submit'",h.index("var v=q('.lv')"));j=h.index("})();</script>",i);h=h[:i]+h[j:]
# styles: the old form's rules go, the panel's and the picker's come in
i=h.index('<style>',h.index('</style>'));j=h.index('</style>',i);st=h[i:j];st=st.replace('.sd .fm,.nu,.lv{','.nu,.lv,.xp{')
st=re.sub(r'@keyframes pk\{.*?\}\}','',st);st=re.sub(r'(?<=[{}\n])(?:\.sd |\.pick |\.wv )?\.(?:fm|rg|vd|vs|fo|pick|nb)\b[^{}\n]*\{[^{}]*\}','',st);st=re.sub(r'\.lv[^{},]*\{[^{}]*\}','',st).replace('/* sign up */\n','').replace('/* stay connected */\n','')
h=h[:i]+st+"""/* the panel */
.xp{padding:22px 26px 4px}.xp h3{margin:0;font-size:20px;line-height:1.3;letter-spacing:-.02em}.xp ul{display:grid;gap:15px;margin:16px 0 0;padding:0;list-style:none}.xp li{display:flex;gap:13px}.xp i{display:grid;place-items:center;flex:none;width:40px;height:40px;border-radius:11px;background:#fff;color:var(--rt)}.xp svg{width:21px;height:21px}.xp p{margin:0;font-size:14px;line-height:1.4;color:var(--g)}.xp b{display:block;font-size:15.5px;line-height:1.35;font-weight:600;letter-spacing:-.01em;color:var(--ink)}
.lv{display:block;padding:20px 26px 24px;color:var(--ink)}.lv .th{position:relative;display:block;height:150px;border-radius:14px;background:url(assets/img/teen.jpg) 50% 28%/cover;overflow:hidden}.lv .pl{position:absolute;left:50%;top:50%;display:grid;place-items:center;width:46px;height:46px;margin:-23px;border-radius:50%;background:#fff;color:var(--r);transition:transform .2s}.lv .pl svg{width:21px;height:21px;margin-left:2px}.lv:hover .pl{transform:scale(1.08)}.lv .th+span{display:flex;align-items:baseline;justify-content:space-between;gap:8px;margin-top:12px;font-size:14.5px}.lv b{font-size:15.5px;font-weight:600;letter-spacing:-.012em}.lv .go{color:var(--rt);font-weight:600;white-space:nowrap}
.bd h3 a:hover{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px}
@media(max-width:639px){.xp,.lv{padding-left:20px;padding-right:20px}.lv .th{height:176px}}
@media(min-width:640px) and (max-width:1079px){.sd{grid-template-rows:auto 1fr}.xp{grid-area:1/2/3/3;display:flex;flex-direction:column;padding:32px}.xp ul{flex:1;align-content:space-between;gap:20px;margin-top:22px}.lv{padding:24px 32px 28px}.lv .th{height:170px}}
/* the popup's webinar picker */
.rp-box select{width:100%;height:100%;padding:0 26px 0 0;border:0;outline:0;appearance:none;-webkit-appearance:none;background:url(assets/img/popup/chevron.svg) right center/18px no-repeat;font:inherit;letter-spacing:inherit;color:#0f1720;text-overflow:ellipsis;cursor:pointer}.rp-photo #rp-ti{text-wrap:balance}
@media(max-width:819px){.rp-photo #rp-ti{max-width:none;font-size:18px}}
"""+h[j:]
r('</head>',Z['CSS']+'\n</head>')
r('<html lang="en">','<html lang="en" data-strip="1">')
assert '.fm' not in h and 'index.html' in h and h.count('data-register')>=len(D)+4
open('webinars-c.html','w').write(h);print('webinars-c.html',len(h))
