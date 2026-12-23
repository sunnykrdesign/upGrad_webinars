"""Add the hero countdown to the webinar page and its options. Safe to run again.
Run from the repo root: python3 preview/hero-countdown/add-countdown.py

How it shows:
- Live rule: within 48 hours of EVENT the countdown replaces the date line by itself.
- Review: the design review panel (or ?view=countdown on the page) forces it on. Outside the live
  window it then counts to 7:30 PM IST tomorrow, so the design can be judged on any day."""
import re
PAGES=['index','option-1d','option-1e','option-1g']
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
for f in PAGES:
    p=f+'.html'; t=open(p).read()
    t=re.sub(r'<!-- hero-countdown -->[\s\S]*?<!-- /hero-countdown -->','',t)
    t=re.sub(r'<style id="hero-countdown">[\s\S]*?</style>\n','',t); t=re.sub(r'<script id="hero-countdown-js">[\s\S]*?</script>\n','',t)
    # straight after the date line, whichever tag it uses
    i=t.rfind('<',0,t.index('id="hero-facts"')); tag=re.match(r'<(\w+)',t[i:]).group(1); d=0
    for m in re.finditer(r'<%s\b|</%s>'%(tag,tag),t[i:]):
        d+=-1 if m.group(0).startswith('</') else 1
        if d==0: i+=m.end(); break
    t=t[:i]+HTML+t[i:]
    t=t.replace('</head>',CSS+'</head>',1); j=t.rindex('</body>'); t=t[:j]+JS+t[j:]
    open(p,'w').write(t)
print('countdown added to',len(PAGES),'pages')
