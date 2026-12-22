"""Build webinars-c.html: the look of webinars-b.html in the layout of webinars.html.
Wide cards run down the left; numbers, learner video and form share one panel on the right that
stays in view while the list scrolls; the footer runs edge to edge. Everything else (sessions,
photos, hero, behaviour) comes from build-webinars-b.py, so edit it there.
Run from the repo root: python3 preview/webinars-listing/build-webinars-c.py"""
import re
src=open('preview/webinars-listing/build-webinars-b.py').read();B={};exec(src[:src.rindex("open('webinars-b.html'")],B);h=B['html']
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
open('webinars-c.html','w').write(h);print('webinars-c.html',len(h))
