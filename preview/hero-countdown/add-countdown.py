"""Add the hero countdown to the webinar page and its options. Safe to run again.
Run from the repo root: python3 preview/hero-countdown/add-countdown.py

How it shows:
- Live rule: within 48 hours of EVENT the countdown replaces the date line by itself.
- Review: the design review panel (or ?view=countdown on the page) forces it on. Outside the live
  window it then counts to 7:30 PM IST tomorrow, so the design can be judged on any day."""
import re
PAGES=['index','option-1d','option-1e']  # option 1G has its own date row and flip timer, kept in preview/speakers/webinar-page-base.html
EVENT='2026-12-07T19:30:00+05:30'
# One unit: a plain number with its label underneath.
cell=lambda u,l:f'<span class="cd-u" data-u="{u}"><b>00</b><small>{l}</small></span>'
HTML=('<!-- hero-countdown --><div class="cd" role="group" aria-labelledby="cd-t"><p class="cd-h"><span class="cd-dot" aria-hidden="true"></span><span id="cd-t" class="cd-t">Starts tomorrow</span><span class="cd-w">7:30 PM IST</span></p>'
 '<div class="cd-b" aria-hidden="true">'+cell('d','Days')+cell('h','Hours')+cell('m','Minutes')+cell('s','Seconds')+'</div></div><!-- /hero-countdown -->')
CSS='''<style id="hero-countdown">
.cd{display:none;margin-top:clamp(14px,3vh,28px);width:max-content;max-width:100%}
html[data-hero="countdown"] .cd{display:block}
html[data-hero="countdown"] .o1 .when,html[data-hero="countdown"] #hero-facts{display:none}
.cd-h{display:flex;align-items:center;gap:9px;margin:0;font-size:14px;line-height:1.3;color:#5f5f5f}
.cd-t{font-weight:500;color:#141414}.cd-w{padding-left:10px;border-left:1px solid #d3cac1}
.cd-dot{width:8px;height:8px;border-radius:50%;background:#EE2C3C;animation:cdp 2s infinite}
@keyframes cdp{0%{box-shadow:0 0 0 0 rgba(238,44,60,.45)}70%,100%{box-shadow:0 0 0 9px rgba(238,44,60,0)}}
/* countdown numbers */
.cd-b{display:flex;margin-top:15px}.cd-u+.cd-u{margin-left:22px;padding-left:22px;border-left:1px solid #d8d0c8}
.cd-u b{display:block;min-width:1.2em;font-size:34px;line-height:1;font-weight:500;letter-spacing:-.02em;font-variant-numeric:tabular-nums;color:#141414}
.cd-u small{display:block;margin-top:8px;font-size:13px;line-height:1;color:#5f5f5f}
.cd.nod [data-u="d"],.cd.live .cd-b{display:none}.cd.nod [data-u="d"]+.cd-u{margin-left:0;padding-left:0;border-left:0}
@media(max-width:767px){.cd{width:100%;margin-top:18px}.cd-u+.cd-u{margin-left:clamp(14px,5.4vw,22px);padding-left:clamp(14px,5.4vw,22px)}}
@media(prefers-reduced-motion:reduce){.cd-dot{animation:none}}
/* breathing room: the intro fits two lines on desktop and never leaves one word alone; the line saved goes into the gaps */
.ov.o1 .sub{max-width:30rem;text-wrap:balance}#about h1+p{text-wrap:balance}
/* extra space between the timer and the button (padding, so it never collapses into the button margin) */
.cd{padding-bottom:clamp(10px,1.8vh,16px)}
@media(min-width:768px){.ov.o1 .sub{margin-top:clamp(12px,2.4vh,22px)}.ov.o1 .when,.ov.o1 .cd{margin-top:clamp(18px,3.9vh,36px)}.ov.o1 .cta{margin-top:clamp(18px,3.9vh,36px)}}
@media(max-width:767px){.ov.o1 .cd{margin-top:22px}.ov.o1 .cta{margin-top:22px}}
/* date line: medium, not bold */
.ov .hero .when b{font-weight:500!important}#hero-facts{font-weight:400}
</style>
'''
JS='''<script id="hero-countdown-js">(function(){var EV=Date.parse("'''+EVENT+'''"),H=36e5,R=document.documentElement,c=document.querySelector('.cd');if(!c)return;
var ist=function(t){return Math.floor((t+5.5*H)/864e5)},mode=/[?&]view=countdown/.test(location.search)?'countdown':'auto',tm;
function target(){var n=Date.now(),left=EV-n;return left>-H&&left<48*H?EV:(ist(n)+1)*864e5+14*H}
var F={};[].slice.call(c.querySelectorAll('.cd-u')).forEach(function(x){F[x.dataset.u]=x.querySelector('b')});
function put(u,v){var s=(v<10?'0':'')+v;if(F[u].textContent!==s)F[u].textContent=s}
function tick(){var n=Date.now(),t=target(),l=Math.max(0,Math.floor((t-n)/1000)),dd=ist(t)-ist(n);
 c.classList.toggle('live',l===0);c.classList.toggle('nod',l<86400);
 c.querySelector('.cd-t').textContent=l===0?"We're live now":dd===0?'Starts today':dd===1?'Starts tomorrow':'Starts in '+dd+' days';
 put('d',Math.floor(l/86400));put('h',Math.floor(l/3600)%24);put('m',Math.floor(l/60)%60);put('s',l%60);}
function apply(){var left=EV-Date.now(),on=mode==='countdown'||(mode==='auto'&&left>-H&&left<48*H);R.setAttribute('data-hero',on?'countdown':'date');clearInterval(tm);if(on){tick();tm=setInterval(tick,1000);}}
addEventListener('message',function(e){if(e.source===parent&&e.data&&(e.data.hero==='countdown'||e.data.hero==='date')){mode=e.data.hero;apply();}});
apply();})();</script>
'''

# ---------- Option 1G (the final webinar page): the countdown view is a small flip timer under the date and time ----------
FLIP_PAGE='preview/speakers/webinar-page-base'
fcell=lambda u,l:(f'<span class="cd-u" data-u="{u}"><small>{l}</small><span class="cd-f"><i class="t"><b>00</b></i><i class="m"><b>00</b></i>'
 '<i class="lf"><b>00</b></i><i class="lb"><b>00</b></i><u></u></span></span>')
FLIP_HTML=('<!-- hero-countdown --><div class="cd" role="group" aria-labelledby="cd-t"><p class="cd-h"><span class="cd-dot" aria-hidden="true"></span><span id="cd-t" class="cd-t">Mon, 7 Dec</span><span class="cd-w">7:30 PM IST</span></p><div class="cd-b" aria-hidden="true">'
 +fcell('d','Days')+fcell('h','Hours')+fcell('m','Mins')+fcell('s','Secs')+'</div></div><!-- /hero-countdown -->')
FLIP_CSS='''<style id="hero-countdown">
.cd{display:none}html[data-hero="countdown"] .cd{display:block}html[data-hero="countdown"] #hero-facts,.cd.live .cd-b,.cd.nod [data-u="d"]{display:none}
.cd-h{display:flex;align-items:center;gap:9px;margin:0;font-size:16px;line-height:1.3;color:#141414}.cd-t{font-weight:500}.cd-w{padding-left:10px;border-left:1px solid #d3cac1}
.cd-dot{width:8px;height:8px;border-radius:50%;background:#EE2C3C;animation:cdp 2s infinite}@keyframes cdp{0%{box-shadow:0 0 0 0 rgba(238,44,60,.45)}70%,100%{box-shadow:0 0 0 9px rgba(238,44,60,0)}}@media(prefers-reduced-motion:reduce){.cd-dot{animation:none}}
.cd-b{display:flex;gap:8px;margin-top:14px}.cd-u{display:flex;flex-direction:column;align-items:center;gap:6px}.cd-u small{font-size:11px;line-height:1;color:#5f5f5f}
/* split-flap card */
.cd-f{--h:34px;position:relative;display:block;width:42px;height:var(--h);border-radius:7px;perspective:260px;box-shadow:0 2px 0 #0c0c0d,0 8px 12px -8px rgba(40,20,15,.35);font-variant-numeric:tabular-nums}
.cd-f i{position:absolute;left:0;right:0;height:50%;overflow:hidden;font-style:normal;backface-visibility:hidden}
.cd-f b{position:absolute;left:0;right:0;height:var(--h);line-height:var(--h);text-align:center;font-size:20px;font-weight:600;letter-spacing:-.02em;color:#f4f4f4}
.cd-f .t,.cd-f .lf{top:0;border-radius:7px 7px 0 0;background:linear-gradient(#2b2b2e,#1b1b1d)}.cd-f .t b,.cd-f .lf b{top:0}
.cd-f .m,.cd-f .lb{bottom:0;border-radius:0 0 7px 7px;background:linear-gradient(#1b1b1d,#2b2b2e)}.cd-f .m b,.cd-f .lb b{bottom:0}
.cd-f .lf,.cd-f .lb{z-index:2;visibility:hidden}.cd-f .lf{transform-origin:50% 100%;box-shadow:0 -1px 0 rgba(255,255,255,.12)}.cd-f .lb{transform-origin:50% 0}
.cd-f.flip .lf{visibility:visible;animation:cdfold .26s ease-in forwards}.cd-f.flip .lb{visibility:visible;animation:cdland .3s .26s cubic-bezier(.3,1.3,.6,1) both}
@keyframes cdfold{to{transform:rotateX(-90deg)}}@keyframes cdland{from{transform:rotateX(90deg)}}
.cd-f u{position:absolute;z-index:3;left:0;right:0;top:50%;height:1px;background:rgba(0,0,0,.75)}
.cd-f u::before,.cd-f u::after{content:"";position:absolute;top:-3px;width:2px;height:6px;border-radius:2px;background:#77777b}.cd-f u::before{left:-1px}.cd-f u::after{right:-1px}
/* the intro is four compact, even lines */
.ov.o1 .sub{max-width:26em;font-size:16px;line-height:1.5;text-wrap:balance}@media(max-width:767px){.ov.o1 .sub{max-width:27em;font-size:clamp(13.5px,3.85vw,15px);line-height:1.45}}
.ov.o1 .when,.ov.o1 .cd,.ov.o1 .cta{margin-top:clamp(18px,3.9vh,36px)}
@media(max-width:767px){.ov.o1 .when,.ov.o1 .cd{margin-top:18px}.ov.o1 .cta{margin-top:24px}}
/* date line: medium, not bold */
.ov .hero .when b{font-weight:500!important}#hero-facts{font-weight:400}
</style>
'''
FLIP_JS='''<script id="hero-countdown-js">(function(){var EV=Date.parse("'''+EVENT+'''"),H=36e5,R=document.documentElement,c=document.querySelector('.cd');if(!c)return;
var ist=function(t){return Math.floor((t+5.5*H)/864e5)},mode=/[?&]view=countdown/.test(location.search)?'countdown':'auto',tm;
function target(){var n=Date.now(),left=EV-n;return left>-H&&left<48*H?EV:(ist(n)+1)*864e5+14*H}
var calm=matchMedia('(prefers-reduced-motion:reduce)'),F={};[].slice.call(c.querySelectorAll('.cd-u')).forEach(function(x){var f=x.querySelector('.cd-f'),q=function(s){return f.querySelector(s+' b')};F[x.dataset.u]={f:f,t:q('.t'),m:q('.m'),lf:q('.lf'),lb:q('.lb'),v:null}});
function put(u,v){var s=(v<10?'0':'')+v,o=F[u];if(o.v===s)return;var old=o.v;o.v=s;clearTimeout(o.k);o.f.classList.remove('flip');o.t.textContent=s;
 if(old===null||calm.matches){o.m.textContent=s;return}o.m.textContent=o.lf.textContent=old;o.lb.textContent=s;void o.f.offsetWidth;o.f.classList.add('flip');o.k=setTimeout(function(){o.m.textContent=s;o.f.classList.remove('flip')},600);}
function tick(){var n=Date.now(),t=target(),l=Math.max(0,Math.floor((t-n)/1000));
 c.classList.toggle('live',l===0);c.classList.toggle('nod',l<86400);
 c.querySelector('.cd-t').textContent=l===0?"We're live now":'Mon, 7 Dec';
 put('d',Math.floor(l/86400));put('h',Math.floor(l/3600)%24);put('m',Math.floor(l/60)%60);put('s',l%60);}
function apply(){var left=EV-Date.now(),on=mode==='countdown'||(mode==='auto'&&left>-H&&left<48*H);R.setAttribute('data-hero',on?'countdown':'date');clearInterval(tm);if(on){tick();tm=setInterval(tick,1000);}}
addEventListener('message',function(e){if(e.source===parent&&e.data&&(e.data.hero==='countdown'||e.data.hero==='date')){mode=e.data.hero;apply();}});
apply();})();</script>
'''
for f in PAGES:
    html,css,js=(FLIP_HTML,FLIP_CSS,FLIP_JS) if f==FLIP_PAGE else (HTML,CSS,JS)
    p=f+'.html'; t=open(p).read()
    t=re.sub(r'<!-- hero-countdown -->[\s\S]*?<!-- /hero-countdown -->','',t)
    t=re.sub(r'<style id="hero-countdown">[\s\S]*?</style>\n','',t); t=re.sub(r'<script id="hero-countdown-js">[\s\S]*?</script>\n','',t)
    # straight after the date line, whichever tag it uses
    i=t.rfind('<',0,t.index('id="hero-facts"')); tag=re.match(r'<(\w+)',t[i:]).group(1); d=0
    for m in re.finditer(r'<%s\b|</%s>'%(tag,tag),t[i:]):
        d+=-1 if m.group(0).startswith('</') else 1
        if d==0: i+=m.end(); break
    t=t[:i]+html+t[i:]
    t=t.replace('</head>',css+'</head>',1); j=t.rindex('</body>'); t=t[:j]+js+t[j:]
    open(p,'w').write(t)
print('countdown added to',len(PAGES),'pages')
