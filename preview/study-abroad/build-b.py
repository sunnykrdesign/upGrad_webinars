"""Build study-abroad-b.html: the same page as study-abroad.html, with the single
webinar ticket swapped for a carousel of ticket cards. Register Now opens the shared popup
(preview/register-popup/add-popup.py) with that card's webinar; the rest of a card opens its page.
Run from the repo root."""
import re
A=open('study-abroad.html').read()
A=re.sub(r'<!-- design-switcher.*?<!-- /design-switcher -->\n?','',A,flags=re.S)
Z={};src=open('preview/register-popup/add-popup.py').read();exec(src[:src.index('for p in PAGES:')],Z);A=Z['strip'](A)
I='assets/img/study-abroad/'
# The image slot is always 16:10. Marketing supplies the finished picture with the speaker in it:
# swap the image, put the speaker's name in its alt text, and drop .wc-w, which stands in
# for the speaker until then (the dark fade goes with it).
# sessions come from the webinars listing; the first one is the webinar on the single ticket
W=[('07','December','Mon','Exclusive Scholarships to Study Abroad: How to Save 60% Abroad?','Dr. Meera Krishnan','Head of Scholarships &amp; Admissions','assets/img/hero.jpg','50% 30%','index.html'),
('09','December','Wed','How to Study in Europe with Zero Tuition: Public Universities in Italy','Priya Nair','Europe Admissions Lead',I+'italy.webp','50% 60%','webinars-b.html'),
('12','December','Sat','2027 Intakes: Apply Before It’s Too Late','Karan Malhotra','Head of Admissions','assets/img/campus.jpg','40% 60%','webinars-b.html'),
('20','December','Sun','USA vs Germany: Where Will Your Investment Get the Most Payoff?','Sneha Kapoor','Career Outcomes Advisor',I+'germany.webp','50% 60%','webinars-b.html'),
('22','December','Tue','Master’s in the UK: Is the 1-Year Degree Worth It?','Arjun Sethi','UK Admissions Specialist',I+'uk.webp','50% 50%','webinars-b.html'),
('27','December','Sun','Ace Your SOP: What Admissions Teams Really Look For','Meghna Joshi','SOP &amp; Applications Coach','assets/img/teen.jpg','40% 30%','webinars-b.html')]
def av(n):
    if 'Meera' in n: return '<span class="wc-a"><img src="assets/img/speaker-cutout.webp" width="640" height="897" alt=""></span>'
    return '<span class="wc-a" aria-hidden="true">'+''.join(x[0] for x in n.split())+'</span>'
# a session title splits at its colon: the first part leads, the rest is the supporting line
def title(t):
    a,_,b=t.partition(': ');return f'<h3>{a}</h3>'+(f'<p class="wc-s">{b}</p>' if b else '')
def card(d,m,w,t,n,r,im,pos,href):
    return f'''<li><div class="wc-m nt"><div class="wc-i"><img src="{im}" alt="" loading="lazy" style="object-position:{pos}"><div class="wc-w">{av(n)}<p><b>{n}</b><span>{r}</span></p></div></div>{title(t)}</div>
<div class="wc-e nt"><span class="wb-f" aria-hidden="true">{d}</span><p><b><span class="vh">{int(d)} </span>{m}</b><span>{w}, 7:30 PM IST</span></p><a class="wb-b" href="#register" data-register data-t="{t}" data-d="{w}, {int(d)} {m[:3]}, 7:30 PM IST" aria-label="Register Now: {t}">Register Now</a></div><a class="wc-l" href="{href}" tabindex="-1" aria-hidden="true"></a></li>'''
CH=lambda p:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{p}"/></svg>'
HTML=f'''<!-- NEW: webinar carousel. Up to 3 cards sit in a row; with more, the arrows appear and it scrolls -->
<section class="wc" aria-labelledby="wc-h"><div class="w"><div class="wc-h"><div><h2 class="h" id="wc-h">Meet our experts in <b>free live webinars</b></h2><p class="d">Pick a session and bring your questions on scholarships, admissions and life abroad.</p></div>
<div class="wc-n" hidden><button type="button" data-d="-1" aria-label="Previous webinars">{CH("m14.500 6-6 6 6 6")}</button><button type="button" data-d="1" aria-label="More webinars">{CH("m9.500 6 6 6-6 6")}</button></div></div></div>
<ul class="wc-t" tabindex="0" aria-label="Upcoming webinars">{"".join(card(*w) for w in W)}</ul><div class="wc-p" aria-hidden="true" hidden><i></i></div>
<script>(function(){{var s=document.querySelector('.wc'),t=s.querySelector('.wc-t'),n=s.querySelector('.wc-n'),b=n.children,p=s.querySelector('.wc-p'),f=p.firstChild;
function step(){{var c=t.children;return c.length>1?c[1].offsetLeft-c[0].offsetLeft:t.clientWidth}}
function sync(){{var m=t.scrollWidth-t.clientWidth,x=t.scrollLeft;n.hidden=p.hidden=m<8;b[0].setAttribute('aria-disabled',x<8);b[1].setAttribute('aria-disabled',x>m-8);if(m>8){{var w=t.clientWidth/t.scrollWidth;f.style.width=w*100+'%';f.style.transform='translateX('+(x/m)*(1/w-1)*100+'%)'}}}}
n.addEventListener('click',function(e){{var k=e.target.closest('button');if(!k||k.getAttribute('aria-disabled')==='true')return;var v=t.clientWidth-2*parseFloat(getComputedStyle(t).paddingLeft);
t.scrollBy({{left:k.dataset.d*step()*Math.max(1,Math.floor((v+24)/step())),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'}})}});
t.addEventListener('scroll',sync,{{passive:true}});addEventListener('resize',sync);if(window.ResizeObserver)new ResizeObserver(sync).observe(t);new MutationObserver(sync).observe(t,{{childList:true}});sync()}})();</script></section>
<!-- /NEW -->'''
CSS='''/* ---------- webinar carousel: the ticket, upright and repeated ---------- */
.wc{background:#F7F3EF;padding:76px 0 40px;color:var(--ink)}.wc .h{color:var(--navy)}.wc-h{display:flex;align-items:flex-end;justify-content:space-between;gap:40px}
.wc-n{display:flex;gap:10px;flex:none}.wc-n[hidden],.wc-p[hidden]{display:none}.wc-n button{display:grid;place-items:center;width:48px;height:48px;border:1px solid #dcd3c9;border-radius:50%;background:#fff;color:var(--ink);cursor:pointer;transition:border-color .2s,opacity .2s}.wc-n button:hover{border-color:var(--ink)}.wc-n button[aria-disabled="true"]{opacity:.38;cursor:default;border-color:#dcd3c9}.wc-n svg{width:22px;height:22px}.wc-n button:focus-visible,.wc-t:focus-visible{outline:2px solid var(--r);outline-offset:3px}.wc-t:focus-visible{outline-offset:-3px}
.wc-t{--pad:max(104px,calc(50% - 616px));display:flex;gap:20px;margin-top:22px;padding:18px var(--pad) 44px;scroll-padding:0 var(--pad);overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;scrollbar-width:none}.wc-t::-webkit-scrollbar{display:none}
.wc-t li{position:relative;display:flex;flex-direction:column;flex:0 0 calc((100% - 40px)/3);min-width:0;scroll-snap-align:start;filter:drop-shadow(0 8px 12px rgba(40,16,12,.06))}
.wc-t li:first-child:nth-last-child(2),.wc-t li:first-child:nth-last-child(2)~li{flex-basis:calc((100% - 20px)/2)}
.wc-m{--bl:11px;--br:11px;display:flex;flex-direction:column;flex:1;padding:12px 12px 22px;border-radius:22px 22px 0 0;background:#fff}
.wc-i{position:relative;aspect-ratio:16/10;border-radius:13px;overflow:hidden;background:#FFD0D5}.wc-i>img{width:100%;height:100%;object-fit:cover;transition:transform .5s cubic-bezier(.2,.7,.3,1)}
.wc-i:has(.wc-w)::after{content:"";position:absolute;inset:36% 0 0;background:linear-gradient(rgba(24,12,13,0),rgba(24,12,13,.62) 58%,rgba(24,12,13,.86))}
.wc h3{margin:20px 12px 0;font-size:20px;line-height:1.3;font-weight:500;letter-spacing:-.02em;text-wrap:pretty}.wc-s{margin:6px 12px 2px;font-size:14px;line-height:1.4;color:#4a4a4a;text-wrap:pretty}
.wc-w{position:absolute;z-index:1;left:14px;right:14px;bottom:14px;display:flex;align-items:center;gap:11px;color:#fff}.wc-a{position:relative;box-shadow:0 0 0 2px #fff;display:grid;place-items:center;flex:none;width:42px;height:42px;border-radius:50%;background:#FFD9DD;color:#A81C2A;font-size:14px;font-weight:400;overflow:hidden}.wc-a img{position:absolute;left:50%;top:-11px;height:98px;width:auto;max-width:none;transform:translateX(-49%)}
.wc-w b,.wc-e b{display:block;font-size:15px;line-height:1.3;font-weight:400;letter-spacing:-.01em}.wc-w p>span,.wc-e p>span{display:block;margin-top:2px;font-size:13px;line-height:1.35;color:var(--g6)}.wc-w p>span{color:#f0e8e8}
.wc-e{--tl:11px;--tr:11px;display:flex;align-items:center;gap:12px;margin-top:-1px;padding:20px 24px 24px;border-top:2px dashed #dcd5cd;border-radius:0 0 22px 22px;background:#fff}.wc-e p{flex:1;min-width:0;white-space:nowrap}
.wc .wb-f{font-size:36px}.wc .wb-b{height:46px;padding:0 17px;border-radius:9px;font-size:15px}
.wc-p{width:120px;height:3px;margin:-14px auto 0;border-radius:3px;background:#e3dad0;overflow:hidden}.wc-p i{display:block;height:100%;border-radius:3px;background:var(--ink)}@media(min-width:768px){.wc-p{display:none}}
@media(hover:hover){.wc-t li:hover .wc-i>img{transform:scale(1.035)}}
/* the button opens the popup, a click anywhere else on the card opens the webinar's page */
.wc-l{position:absolute;z-index:1;inset:0;border-radius:22px}.wc-e{position:relative;z-index:2;pointer-events:none}.wc .wb-b{pointer-events:auto}
@media(max-width:1300px){.wc-t{--pad:48px}.wc-e{gap:10px;padding:20px 20px 22px}.wc h3,.wc-s{margin-left:8px;margin-right:8px}}
@media(max-width:1239px){.wc-t li{flex-basis:calc((100% - 40px)/2.35)}}
@media(max-width:1099px){.wc{padding-top:60px}.wc-t{--pad:32px}}
@media(max-width:1000px){.wc-t li{flex-basis:calc((100% - 20px)/2)}.wc .wb-b{padding:0 14px}}
@media(max-width:819px){.wc-e{flex-wrap:wrap;gap:16px 12px}.wc .wb-b{flex:1 0 100%;height:48px}}
@media(max-width:767px){.wc{padding:52px 0 48px}.wc-n{display:none!important}.wc-t{--pad:16px;gap:12px;margin-top:10px;padding-top:14px;padding-bottom:40px}.wc-t li{flex-basis:min(84%,340px)}.wc-t li:only-child{flex-basis:100%}.wc-t li:first-child:nth-last-child(2),.wc-t li:first-child:nth-last-child(2)~li{flex-basis:min(84%,340px)}.wc-w p>span{font-size:12.500px}
.wc h3{margin:18px 10px 0;font-size:19px}.wc-s{margin:6px 10px 0}.wc-w{left:11px;right:8px;bottom:11px;gap:9px}.wc-a{width:36px;height:36px;font-size:12.500px}.wc-a img{top:-9px;height:84px}.wc-e{padding:18px 20px 20px}}
/* ---------------------------------------------------- */
'''
h,n=re.subn(r'<!-- NEW: webinar card -->.*?<!-- /NEW -->',lambda m:HTML,A,flags=re.S);assert n==1
a='\n/* domains */';assert h.count(a)==1
h=h.replace(a,'\n'+CSS+a.strip('\n'),1).replace('webinar card placement','webinar carousel')
# the popup, showing the webinar whose button opened it
pop,pjs=Z['HTML'],Z['JS']
for x,y in [('<h2>Find the scholarship that takes you there.</h2>','<h2 id="rp-ti"></h2>'),('Scholarships you qualify for','Free expert talk'),('Mon, 7 Dec, 7:30 PM IST','<span id="rp-d"></span>')]:
    assert pop.count(x)==1,x;pop=pop.replace(x,y)
x="whatsapp:inp('whatsapp').checked}";assert pjs.count(x)==1;pjs=pjs.replace(x,x[:-1]+',session:M.dataset.session}')
PICK='''<style>.rp-photo #rp-ti{text-wrap:balance}@media(max-width:819px){.rp-photo #rp-ti{max-width:none;font-size:18px}}</style>
<script>(function(){var M=document.getElementById('register'),d=M.querySelector('.rp-done'),f=M.querySelector('form');document.querySelectorAll('.wc [data-register]').forEach(function(a){a.addEventListener('click',function(){var t=a.dataset.t;if(!d.hidden&&M.dataset.session!==t){d.hidden=true;f.hidden=false;M.querySelector('.rp-card').dataset.step='details';M.setAttribute('aria-labelledby','rp-t1')}M.dataset.session=t;document.getElementById('rp-ti').textContent=t;document.getElementById('rp-d').textContent=a.dataset.d})})})();</script>'''
h=Z['put'](h,pop+'\n'+PICK,pjs,True)
open('study-abroad-b.html','w').write(h);print('study-abroad-b.html',len(W),'cards')
