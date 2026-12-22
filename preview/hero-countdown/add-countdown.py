"""Add the hero countdown to the webinar page and its options. Safe to run again.
Run from the repo root: python3 preview/hero-countdown/add-countdown.py

How it shows:
- Live rule: within 48 hours of EVENT the countdown replaces the date line by itself.
- Review: the design review panel (or ?view=countdown on the page) forces it on. Outside the live
  window it then counts to 7:30 PM IST tomorrow, so the design can be judged on any day."""
import re
PAGES=['index','option-1b','option-1d','option-1e','option-1f','option-1g']
EVENT='2026-12-07T19:30:00+05:30'
cell=lambda u,l:f'<span class="cd-u" data-u="{u}"><span class="cd-n"><i><b>0</b></i><i><b>0</b></i></span><small>{l}</small></span>'
sep='<span class="cd-s"></span>'
HTML=('<!-- hero-countdown --><div class="cd" role="group" aria-labelledby="cd-t"><p class="cd-h"><span class="cd-dot" aria-hidden="true"></span><span id="cd-t" class="cd-t">Starts tomorrow</span><span class="cd-w">7:30 PM IST</span></p>'
 '<div class="cd-b" aria-hidden="true">'+cell('d','Days')+sep.replace('cd-s','cd-s cd-sd')+cell('h','Hours')+sep+cell('m','Minutes')+sep+cell('s','Seconds')+'</div></div><!-- /hero-countdown -->')
CSS='''<style id="hero-countdown">
.cd{display:none;margin-top:clamp(14px,3vh,28px);width:max-content;max-width:100%}
html[data-hero="countdown"] .cd{display:block}
html[data-hero="countdown"] .o1 .when,html[data-hero="countdown"] #hero-facts{display:none}
.cd-h{display:flex;align-items:center;gap:9px;margin:0;font-size:15px;line-height:1.3;color:#5f5f5f}
.cd-t{font-weight:500;color:#141414}.cd-w{padding-left:10px;border-left:1px solid #d3cac1}
.cd-dot{width:8px;height:8px;border-radius:50%;background:#EE2C3C;animation:cdp 2s infinite}
@keyframes cdp{0%{box-shadow:0 0 0 0 rgba(238,44,60,.45)}70%,100%{box-shadow:0 0 0 9px rgba(238,44,60,0)}}
.cd-b{display:flex;align-items:flex-start;margin-top:12px}
.cd-u{display:flex;flex-direction:column;align-items:center;gap:7px}
.cd-n{display:flex;justify-content:center;align-items:center;width:82px;height:74px;border-radius:18px;background:#fff;border:1px solid #ebe3da;box-shadow:0 14px 26px -18px rgba(60,30,20,.4);font-size:40px;font-weight:500;line-height:1;letter-spacing:-.02em;color:#141414;overflow:hidden}
.cd-n i{position:relative;display:block;width:.64em;height:1.2em;overflow:hidden;font-style:normal}
.cd-n b{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:inherit}
.cd-n b.in{animation:cdin .42s cubic-bezier(.2,.8,.2,1)}.cd-n b.out{animation:cdout .42s cubic-bezier(.2,.8,.2,1) forwards}
@keyframes cdin{from{transform:translateY(100%);opacity:0}}@keyframes cdout{to{transform:translateY(-100%);opacity:0}}
.cd-u small{font-size:12px;line-height:1.2;color:#6b6b6b}
.cd-u[data-u="s"] .cd-n{background:linear-gradient(160deg,#F2404F,#D11F2F);border-color:#D11F2F;color:#fff;box-shadow:0 16px 28px -16px rgba(209,31,47,.75)}
.cd-s{position:relative;width:18px;height:74px;flex:none}.cd-s::before,.cd-s::after{content:"";position:absolute;left:50%;width:4px;height:4px;margin-left:-2px;border-radius:50%;background:#c9bfb5}.cd-s::before{top:30px}.cd-s::after{top:42px}
.cd.nod [data-u="d"],.cd.nod .cd-sd{display:none}
.cd.live .cd-b{display:none}
@media(max-width:767px){.cd{width:100%;margin-top:16px}.cd-u{flex:1;min-width:0}.cd-n{width:100%;height:62px;border-radius:15px;font-size:32px}.cd-s{width:12px;height:62px}.cd-s::before{top:25px}.cd-s::after{top:35px}.cd-h{font-size:14px}}
@media(min-width:1024px) and (max-height:800px){.cd-n{height:64px;width:76px;font-size:34px;border-radius:16px}.cd-s{height:64px}.cd-s::before{top:25px}.cd-s::after{top:36px}}
@media(prefers-reduced-motion:reduce){.cd-dot,.cd-n b.in,.cd-n b.out{animation:none}.cd-n b.out{display:none}}
/* date line: medium, not bold */
.ov .hero .when b{font-weight:500!important}#hero-facts{font-weight:400}
</style>
'''
JS='''<script id="hero-countdown-js">(function(){var EV=Date.parse("'''+EVENT+'''"),H=36e5,R=document.documentElement,c=document.querySelector('.cd');if(!c)return;
var ist=function(t){return Math.floor((t+5.5*H)/864e5)},mode=/[?&]view=countdown/.test(location.search)?'countdown':'auto',tm;
function target(){var n=Date.now(),left=EV-n;return left>-H&&left<48*H?EV:(ist(n)+1)*864e5+14*H}
function put(u,v){var s=(v<10?'0':'')+v,el=c.querySelectorAll('[data-u="'+u+'"] i');for(var k=0;k<2;k++){var i=el[k],b=i.lastElementChild;if(b.textContent===s[k])continue;[].slice.call(i.querySelectorAll('.out')).forEach(function(x){x.remove()});
 if(!i.dataset.on){b.textContent=s[k];i.dataset.on=1;continue}b.className='out';var a=document.createElement('b');a.className='in';a.textContent=s[k];i.appendChild(a);b.addEventListener('animationend',function(){this.remove()});}}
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
