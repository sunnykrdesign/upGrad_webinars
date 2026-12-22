"""Build the page people see after registering, in two versions to compare: thank-you-c.html (centred headline on a
red band, one wide ticket) and thank-you-e.html (the speaker as a conference badge in the middle). Everything below the
hero is shared. Fonts, the split-flap timer and the footer are taken from option-1g.html so the pages stay the same.
Run from the repo root: python3 preview/thank-you/build-thank-you.py"""
import re
SRC=open('option-1g.html').read()
EVENT='2026-12-07T19:30:00+05:30'
WA='https://chat.whatsapp.com/YOUR-INVITE-CODE'   # TODO before launch: the real community invite (and rerun make-qr.py)
SHARE='index.html'                                # TODO before launch: the public webinar page address
fonts=re.search(r'<link rel="preconnect".*?<link rel="stylesheet" href="assets/css/v3.css">\s*<style>.*?</style>',SRC,re.S).group(0)
flap=re.search(r'/\* split-flap card \*/.*?(?=\n\.cd\.nod)',SRC,re.S).group(0)
i=SRC.index('<footer'); foot=SRC[i:SRC.index('</footer>')+9]
im=lambda n,s:f'<img src="assets/img/brand/{n}.svg" width="{s}" height="{s}" alt="">'
sv=lambda p,w=1.8:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
TICK='<path d="m5 12.500 4.500 4.500L19 7.500"/>'; MAIL='<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7.500 8 6 8-6"/>'; CHAT='<path d="M4 5h16v11H10l-5 4v-4H4z"/><path d="M8.500 9.500h7M8.500 12.500h4"/>'
FRND='<circle cx="9" cy="8" r="3.500"/><path d="M2.500 20c.4-3.800 3-6 6.500-6s6.100 2.200 6.500 6M18.500 8v6M15.500 11h6"/>'; SHR='<circle cx="6" cy="12" r="2.600"/><circle cx="17.500" cy="5.500" r="2.600"/><circle cx="17.500" cy="18.500" r="2.600"/><path d="m8.300 10.700 6.900-3.900M8.300 13.300l6.900 3.900"/>'
cell=lambda u,l:(f'<span class="cd-u" data-u="{u}"><span class="cd-f"><i class="t"><b>00</b></i><i class="m"><b>00</b></i><i class="lf"><b>00</b></i><i class="lb"><b>00</b></i><u></u></span><small>{l}</small></span>')
CSS='''
.ty{--r:#EE2C3C;--ink:#141414;--g6:#5f5f5f;color:var(--ink)}.ty *{box-sizing:border-box}:where(.ty main) :where(ul,dl,dd,p){margin:0;padding:0;list-style:none}
.ty .wrap{max-width:1440px;margin:0 auto;padding:0 100px}
.ty h2,.ty h3,.ty h1{font-family:"Plus Jakarta Sans",Figtree,sans-serif;text-wrap:balance}
.ty h2{font-size:42px;line-height:1.12;letter-spacing:-.03em;margin-top:10px}
.ty .eb{font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--r)}
.ty .btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:52px;padding:0 26px;border-radius:10px;font-weight:600;font-size:16px;white-space:nowrap;transition:background .2s}
.ty :is(a,button):focus-visible{outline:2px solid var(--r);outline-offset:3px}
.hd-ok{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-size:14px;font-weight:500;color:#333}.hd-ok svg{width:20px;height:20px;color:#3F9161}
/* hero pieces both versions share */
.hero{background:#F7F3EF;overflow:hidden}.hero .g{position:relative}
.ok{display:grid;place-items:center;width:46px;height:46px;margin:8px 0 0 8px;border-radius:50%;background:var(--r);color:#fff;box-shadow:0 0 0 8px rgba(238,44,60,.12)}.ok svg{width:23px;height:23px}
.hero h1{margin-top:20px;font-weight:600;line-height:.9;font-size:88px}
.hero h1 .k{display:block;font-size:.387em;line-height:1.378;letter-spacing:-.025em;margin-bottom:.142em}
.hero h1 em{display:block;position:relative;width:max-content;font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;letter-spacing:-.01em;color:var(--r);white-space:nowrap}
.hero h1 em svg{position:absolute;left:2%;bottom:-.06em;width:96%;height:.16em}
.sub{margin-top:16px!important;font-size:17px;line-height:1.5;color:var(--g6);text-wrap:pretty}.sub b{font-weight:500;color:var(--ink)}
.cal p{font-size:14px;color:var(--g6)}.cal ul{display:flex;gap:10px}
.cal :is(a,button){display:inline-flex;align-items:center;justify-content:center;gap:9px;height:46px;padding:0 16px;border:1px solid #e2dad1;border-radius:10px;background:#fff;font-size:14px;font-weight:500;color:var(--ink);white-space:nowrap;transition:border-color .15s}.cal :is(a,button):hover{border-color:var(--ink)}.cal img{width:18px;height:18px}
.sp{display:block;position:absolute;left:50%;width:auto;max-width:none;transform:translateX(-49%);user-select:none}
.who small{display:block;font-size:12px;line-height:1.3}.who b{display:block;margin-top:3px;font:600 20px/1.25 "Plus Jakarta Sans",Figtree,sans-serif;letter-spacing:-.02em}.who span{display:block;margin-top:4px;font-size:13px;line-height:1.4;text-wrap:balance}
/* ticket: the notches are cut out, so whatever is behind shows through. --s is where they sit */
.tkw{position:relative;filter:drop-shadow(0 14px 26px rgba(40,16,12,.16))}
.tk{border-radius:22px;overflow:hidden;background:#fff;-webkit-mask-composite:source-in!important;mask-composite:intersect!important}
.nx{-webkit-mask:radial-gradient(circle 11px at var(--s) 0,#0000 97%,#000),radial-gradient(circle 11px at var(--s) 100%,#0000 97%,#000);mask:radial-gradient(circle 11px at var(--s) 0,#0000 97%,#000),radial-gradient(circle 11px at var(--s) 100%,#0000 97%,#000)}
.ny{-webkit-mask:radial-gradient(circle 11px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 11px at 100% var(--s),#0000 97%,#000);mask:radial-gradient(circle 11px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 11px at 100% var(--s),#0000 97%,#000)}
.tk .eb{font-size:11px}.tk h2{margin-top:9px;line-height:1.25;letter-spacing:-.022em;font-weight:600}
.fx dt{font-size:13px;line-height:1.3;color:var(--g6)}.fx dd{margin-top:3px;font-size:16px;line-height:1.3;font-weight:500;white-space:nowrap}.fx .y{color:#2F7A4E}
.cd p{font-size:14px;line-height:1.35;color:var(--g6)}.cd-b{display:flex;gap:9px;margin-top:12px}.cd-u{display:flex;flex-direction:column;align-items:center;gap:7px}.cd-u small{font-size:11px;line-height:1;color:#6b6b6b}
FLAP
.cd[data-s="live"] .cd-b,.cd[data-s="over"] .cd-b{display:none}.cd[data-s="live"] p{color:var(--ink);font-weight:500}
/* WhatsApp community */
.wa{background:var(--ink);color:#fff;padding:80px 0}.wa .g{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:64px;align-items:center}.wa .eb{color:#FF8A95}
.wa .lead{margin-top:14px;max-width:34rem;font-size:17px;line-height:1.5;color:#b5b5b5}
.wa ul{display:grid;gap:13px;margin-top:28px}.wa li{display:flex;align-items:center;gap:12px;font-size:16px;line-height:1.4;color:#ededed}.wa li svg{flex:none;width:18px;height:18px;color:#FF8A95}
.wa .btn{margin-top:34px;background:#25D366;color:var(--ink)}.wa .btn:hover{background:#4BE083}.wa .btn img{width:20px;height:20px}
.qr{display:flex;flex-direction:column;align-items:center;gap:16px;width:284px;padding:28px 28px 20px;border-radius:22px;background:#fff;color:#333;font-size:14px}.qr img{display:block;width:228px;height:228px}
/* before the session */
.pre{padding:80px 0 88px}.pre ul{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:34px}
.pre li{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:40px;min-height:264px;padding:24px 26px 26px;border-radius:22px;background:#F7F3EF;overflow:hidden;isolation:isolate}
.pre .top{display:flex;align-items:center;justify-content:space-between}.pre .ic{display:grid;place-items:center;width:44px;height:44px;border-radius:13px;background:#fff;color:var(--r)}.pre .ic svg{width:21px;height:21px}.pre .no{font:500 15px/1 "Plus Jakarta Sans",Figtree,sans-serif;color:#857a70}
.pre h3{font-size:20px;font-weight:600;letter-spacing:-.015em;line-height:1.3}.pre li p{margin-top:7px;max-width:32ch;font-size:15px;line-height:1.5;color:var(--g6);text-wrap:pretty}
.pre .inv{background:linear-gradient(150deg,#F2404F,#C91A2A);color:#fff}.pre .inv::after{content:"";position:absolute;right:-70px;top:-70px;z-index:-1;width:260px;height:260px;border-radius:50%;border:44px solid rgba(255,255,255,.1)}
.pre .inv .ic{background:rgba(255,255,255,.18);color:#fff}.pre .inv .no{color:rgba(255,255,255,.85)}.pre .inv p{color:#FFF1F2}.pre .inv .btn{height:46px;margin-top:20px;padding:0 20px;background:#fff;color:#BE2330;font-size:15px}.pre .inv .btn:hover{background:#FFE9EB}.pre .inv .btn svg{width:18px;height:18px}.pre .inv .btn:focus-visible{outline-color:#fff}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
@media(prefers-reduced-motion:no-preference){.ok{animation:pop .5s cubic-bezier(.2,1.4,.4,1) both}.ok path{stroke-dasharray:24;animation:draw .4s .3s ease-out both}.tkw{animation:rise .6s .1s cubic-bezier(.2,.8,.2,1) both}@keyframes pop{from{transform:scale(.4);opacity:0}}@keyframes draw{from{stroke-dashoffset:24}to{stroke-dashoffset:0}}@keyframes rise{from{opacity:0;transform:translateY(22px)}}}
@media(max-width:1240px){.ty .wrap{padding:0 40px}}
@media(max-width:1099px){.wa .g{gap:40px}}
@media(max-width:767px){.ty .wrap{padding:0 16px}.ty h2{font-size:29px}.hd-ok{min-height:40px}
.hero h1{font-size:clamp(62px,19vw,78px)}.sub{font-size:16px}.fx dd{font-size:15.5px}
.cd-b{gap:8px}.cd-u{flex:1;min-width:0}.cd-f{width:100%}.cal ul{gap:8px;margin-top:12px}.cal li{flex:1}.cal :is(a,button){width:100%;height:48px;padding:0 8px;gap:8px}.cal .x{display:none}
.wa{padding:52px 0}.wa .g{display:block}.wa .lead{font-size:15px}.wa ul{margin-top:22px}.wa li{font-size:15px}.wa .btn{width:100%;margin-top:28px}.qr{display:none}
.pre{padding:52px 0 56px}.pre ul{grid-template-columns:1fr;gap:10px;margin-top:22px}.pre li{min-height:0;gap:22px;padding:20px}.pre h3{font-size:18px}.pre .inv .btn{width:100%;height:48px}}
@media(min-width:768px) and (max-width:1099px){.pre li{padding:20px;min-height:250px}}
footer{padding-bottom:32px!important}
'''.replace('FLAP',flap)
JS=r'''(function(){var EV=Date.parse("'''+EVENT+r'''"),H=36e5,c=document.querySelector('.cd'),lab=c.querySelector('p'),sr=document.getElementById('cd-sr'),tm;
var ist=function(t){return Math.floor((t+5.5*H)/864e5)},demo=/[?&]view=countdown/.test(location.search);
/* review only: once the event has passed, ?view=countdown runs the timer to 7:30 PM IST three days from now */
function target(){var n=Date.now();return demo&&EV-n<=0?(ist(n)+3)*864e5+14*H:EV}
var calm=matchMedia('(prefers-reduced-motion:reduce)'),F={};[].slice.call(c.querySelectorAll('.cd-u')).forEach(function(x){var f=x.querySelector('.cd-f'),q=function(s){return f.querySelector(s+' b')};F[x.dataset.u]={f:f,t:q('.t'),m:q('.m'),lf:q('.lf'),lb:q('.lb'),v:null}});
function put(u,v){var s=(v<10?'0':'')+v,o=F[u];if(o.v===s)return;var old=o.v;o.v=s;clearTimeout(o.k);o.f.classList.remove('flip');o.t.textContent=s;
 if(old===null||calm.matches){o.m.textContent=s;return}o.m.textContent=o.lf.textContent=old;o.lb.textContent=s;void o.f.offsetWidth;o.f.classList.add('flip');o.k=setTimeout(function(){o.m.textContent=s;o.f.classList.remove('flip')},600)}
function say(el,t){if(el.textContent!==t)el.textContent=t}
function tick(){var left=target()-Date.now(),l=Math.max(0,Math.floor(left/1000)),d=Math.floor(l/86400),h=Math.floor(l/3600)%24,s=left>0?'on':left>-H?'live':'over';c.dataset.s=s;
 if(s==='live'){say(lab,"We're live now. Open the Zoom link in your email to join.");say(sr,'');return}
 if(s==='over'){say(lab,'This session has ended.');say(sr,'');clearInterval(tm);return}
 put('d',d);put('h',h);put('m',Math.floor(l/60)%60);put('s',l%60);say(sr,d+' days '+h+' hours')}
tick();tm=setInterval(tick,1000);
/* calendar */
var T='Free Expert Talk: Exclusive Scholarship Opportunities to Study Abroad',B='Live session with Q&A. The Zoom link will be sent to your registered email.',L='Zoom (link in your email)',Z=function(ms){return new Date(ms).toISOString().replace(/[-:]|\.\d+/g,'')},e=encodeURIComponent;
document.getElementById('c-g').href='https://calendar.google.com/calendar/render?action=TEMPLATE&text='+e(T)+'&dates='+Z(EV)+'/'+Z(EV+H)+'&details='+e(B)+'&location='+e(L);
document.getElementById('c-o').href='https://outlook.live.com/calendar/0/deeplink/compose?path=/calendar/action/compose&rru=addevent&subject='+e(T)+'&startdt='+e(new Date(EV).toISOString())+'&enddt='+e(new Date(EV+H).toISOString())+'&body='+e(B)+'&location='+e(L);
document.getElementById('c-a').addEventListener('click',function(){var esc=function(s){return s.replace(/([,;\\])/g,'\\$1')},ics=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//upGrad//Webinar//EN','BEGIN:VEVENT','UID:scholarships-'+Date.now()+'@upgrad','DTSTAMP:'+Z(Date.now()),'DTSTART:'+Z(EV),'DTEND:'+Z(EV+H),'SUMMARY:'+esc(T),'DESCRIPTION:'+esc(B),'LOCATION:'+esc(L),'END:VEVENT','END:VCALENDAR'].join('\r\n'),a=document.createElement('a');a.href=URL.createObjectURL(new Blob([ics],{type:'text/calendar'}));a.download='upgrad-scholarship-webinar.ics';document.body.appendChild(a);a.click();a.remove()});
/* share: the phone's share sheet where there is one, otherwise copy the link */
var sb=document.getElementById('share'),sl=sb.querySelector('span'),st=document.getElementById('share-s'),k;
function done(ok,u){say(sl,ok?'Link copied':'Share webinar link');st.textContent=ok?'Link copied':'';if(!ok)window.prompt('Copy this link',u);clearTimeout(k);k=setTimeout(function(){say(sl,'Share webinar link');st.textContent=''},2400)}
function old(u){var i=document.createElement('textarea'),r=false;i.value=u;i.style.cssText='position:fixed;opacity:0';document.body.appendChild(i);i.select();try{r=document.execCommand('copy')}catch(x){}i.remove();sb.focus();return r}
sb.addEventListener('click',function(){var u=new URL("'''+SHARE+r'''",location.href).href;if(navigator.share&&matchMedia('(pointer:coarse)').matches){navigator.share({title:T,url:u}).catch(function(x){if(x.name!=='AbortError')done(old(u),u)});return}
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(function(){done(true)},function(){done(old(u),u)});else done(old(u),u)});
/* the community link is not set yet, so it does not lead anywhere */
var w=document.getElementById('wa');if(/YOUR-INVITE-CODE/.test(w.href))w.addEventListener('click',function(x){x.preventDefault()});
})();'''

# ---- the two heroes ----
NAME,ROLE='Dr. Meera Krishnan','Head of Scholarships &amp; Admissions, upGrad Abroad'
IMG=f'<img class="sp" src="assets/img/speaker-cutout.webp" width="640" height="897" alt="{NAME}">'
WHO=f'<div class="who"><small>Your speaker</small><b>{NAME}</b><span>{ROLE}</span></div>'
STROKE=lambda c,o:f'<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M3 14C70 5 180 3 297 10" fill="none" stroke="{c}" stroke-opacity="{o}" stroke-width="5" stroke-linecap="round"/></svg>'
TXT=lambda s:f'<div class="txt"><span class="ok">{sv(TICK,2.6)}</span><h1><span class="k">Thanks for registering.</span> <em>You’re in!{s}</em></h1>\n<p class="sub">Your seat for <b>Exclusive Scholarship Opportunities to Study Abroad</b> is confirmed. The Zoom link is on its way to your registered email.</p></div>'
HEAD='<p class="eb">Free expert talk · Live on Zoom</p><h2>Exclusive Scholarship Opportunities to Study Abroad</h2>'
FX='<dl class="fx"><div><dt>Date</dt><dd>Mon, 7 Dec</dd></div><div><dt>Time</dt><dd>7:30 PM IST</dd></div><div><dt>Seat</dt><dd class="y">Confirmed</dd></div><div><dt>Ticket</dt><dd>Free pass</dd></div></dl>'
CD=f'<div class="cd" data-s="on"><p>Event starts in</p><span class="sr" id="cd-sr"></span><div class="cd-b" aria-hidden="true">{cell("d","Days")}{cell("h","Hours")}{cell("m","Mins")}{cell("s","Secs")}</div></div>'
CAL=f'<div class="cal"><p id="cal-l">Add to calendar</p><ul aria-labelledby="cal-l"><li><a id="c-g" href="#" target="_blank" rel="noopener">{im("google-calendar",18)}<span>Google<span class="x"> Calendar</span></span></a></li><li><a id="c-o" href="#" target="_blank" rel="noopener">{im("outlook",18)}Outlook</a></li><li><button type="button" id="c-a">{im("apple",18)}<span>Apple<span class="x"> / .ics</span></span></button></li></ul></div>'
C_CSS='''
/* version C: centred headline on a red band, one wide ticket across its edge */
.hero .g{display:flex;flex-direction:column;align-items:center;padding:clamp(22px,4.2vh,34px) 0 clamp(30px,5vh,44px)}
.txt{position:relative;z-index:1;text-align:center;color:#fff}.ok{margin:7px auto 0;background:#fff;color:#D9202E;box-shadow:0 0 0 7px rgba(255,255,255,.2)}
.hero h1{margin-top:18px;font-size:clamp(80px,10.4vh,92px)}.hero h1 em{margin:0 auto;color:#fff}.sub{max-width:560px;margin-left:auto!important;margin-right:auto!important;color:#fff}.sub b{color:#fff}
.wide{--x:79px;--w:290px;--e:0px;--up:92px;position:relative;z-index:0;width:100%;margin-top:52px}
.band{position:absolute;z-index:-1;left:-100vw;right:-100vw;top:-640px;height:calc(640px + var(--x));background:linear-gradient(to top,#CF1D2C,#DF2433 440px)}
.hd{position:absolute;z-index:1;top:34px;width:128px;height:128px;background-image:radial-gradient(rgba(255,255,255,.5) 2px,transparent 2.5px);background-size:16px 16px}.hd.l{left:0}.hd.r{right:0}
.tk{--s:calc(100% - 330px);display:grid;grid-template-columns:var(--w) minmax(0,1fr) 330px;min-height:248px}
.ph{background:linear-gradient(#FFD6DA,#FFBCC3)}
.pop{position:absolute;left:0;bottom:var(--e);width:var(--w);height:calc(100% - var(--e) + var(--up));overflow:hidden;border-radius:0 0 0 22px}.pop .sp{top:-52px;height:500px}.pop::after{content:"";position:absolute;inset:48% 0 0;background:linear-gradient(rgba(20,20,20,0),rgba(20,20,20,.9) 60%,#141414)}
.who{position:absolute;left:24px;bottom:calc(var(--e) + 20px);width:calc(var(--w) - 40px);color:#fff}.who small,.who span{color:#dcdcdc}
.mid{display:flex;flex-direction:column;justify-content:space-between;gap:20px;padding:32px 32px 30px}.tk h2{font-size:26px}.fx{display:flex;justify-content:space-between;gap:12px;padding-top:22px!important;border-top:1px solid #ece6df}
.end{display:flex;flex-direction:column;justify-content:center;padding:24px 30px 24px 40px;border-left:2px dashed #dcd5cd;margin-left:-1px}
.cal{display:flex;align-items:center;gap:18px;margin-top:28px}
@media(max-width:1240px){.wide{--w:262px}.tk{--s:calc(100% - 304px);grid-template-columns:var(--w) minmax(0,1fr) 304px}.end{padding:24px 26px 24px 32px}.mid{padding:30px 26px 28px}.tk h2{font-size:23px}.fx dd{font-size:15px}}
@media(max-width:1130px){.wide{--w:244px}.tk{--s:calc(100% - 290px);grid-template-columns:var(--w) minmax(0,1fr) 290px}.end{padding:24px 22px 24px 24px}.mid{padding:28px 22px 26px}.fx dd{font-size:14.5px}.tk h2{font-size:22px}}
@media(max-width:1039px){.hd{display:none}.wide{--e:120px;margin-top:88px}.tk{--s:calc(100% - 120px);grid-template-columns:var(--w) minmax(0,1fr);grid-template-rows:auto 120px;-webkit-mask-image:radial-gradient(circle 11px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 11px at 100% var(--s),#0000 97%,#000);mask-image:radial-gradient(circle 11px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 11px at 100% var(--s),#0000 97%,#000)}.ph,.mid{min-height:250px}.pop{border-radius:0}
.end{grid-column:1/-1;padding:0 30px;border-left:0;border-top:2px dashed #dcd5cd;margin:-1px 0 0}.end .cd{display:flex;align-items:center;justify-content:space-between}.end .cd-b{margin:0}}
@media(max-width:767px){.hero .g{padding:24px 0 28px}.ok{width:44px;height:44px;margin-top:7px}.hero h1{font-size:clamp(62px,19vw,78px)}
.wide{--x:139px;--w:100%;--e:0px;margin-top:62px}.tk{--s:calc(100% - 136px);display:block;border-radius:20px}.ph{height:226px;min-height:0}.pop{top:-44px;bottom:auto;height:270px}.pop .sp{top:-50px;height:440px}.who{left:20px;right:20px;bottom:auto;top:146px;width:auto}.who span{font-size:clamp(11.5px,3.4vw,13px)}
.mid{display:block;min-height:0;padding:20px}.tk h2{font-size:clamp(18px,5.4vw,21px)}.fx{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px!important;padding-top:16px!important}.end{height:136px;padding:0 20px}.end .cd{display:block}.end .cd-b{margin-top:10px}.cal{display:block;width:100%;margin-top:24px}}
'''
C=f'''{TXT(STROKE("#fff",".45"))}<i class="hd l"></i><i class="hd r"></i>
<div class="wide"><i class="band"></i><div class="tkw"><div class="tk nx"><div class="ph"></div><div class="mid"><div>{HEAD}</div>{FX}</div><div class="end">{CD}</div></div><div class="pop">{IMG}</div>{WHO}</div></div>
{CAL}'''
E_CSS='''
/* version E: the speaker as a conference badge in the middle, message and ticket either side */
.hero .g{display:grid;grid-template-columns:minmax(0,1fr) 344px minmax(0,1fr);grid-template-rows:1fr auto auto 1fr;grid-template-areas:". bad tic" "txt bad tic" "cal bad tic" ". bad tic";column-gap:40px;min-height:clamp(650px,calc(100svh - 69px),720px)}
.txt{grid-area:txt;position:relative;z-index:1}.cal{grid-area:cal;position:relative;z-index:1;margin-top:28px}.cal ul{gap:8px;margin-top:12px}.cal .x{display:none}.hero h1{font-size:clamp(80px,6.1vw,88px)}.stage{display:contents}
.blk{position:absolute}.b1{left:calc(50% - 186px);width:372px;top:0;height:68%;background:var(--r)}.b2{left:calc(50% + 120px);width:300px;bottom:0;height:47%;background:#FFC9CE}.b3{left:calc(50% + 420px);right:-100vw;bottom:0;height:34%;background:var(--ink)}
.dots{position:absolute;right:0;top:44px;width:128px;height:112px;background-image:radial-gradient(var(--r) 2px,transparent 2.5px);background-size:16px 16px}
.lan{will-change:transform;grid-area:bad;position:relative;z-index:3;display:flow-root;align-self:start;width:344px;transform:rotate(-2deg);transform-origin:50% -60px}
/* lanyard drawing: 72 x 206, lined up so the clip meets the middle of the slot */
.hw{position:absolute;left:50%;top:-70px;z-index:2;width:72px;height:206px;margin-left:-36px;pointer-events:none;overflow:visible}
.badge{position:relative;margin-top:104px;perspective:1100px;--h:0;--mx:50%;--my:30%;--fx:50%}
.flip{position:relative;transform-style:preserve-3d;will-change:transform}.face{position:relative;overflow:hidden;border-radius:26px;background:#fff;box-shadow:0 18px 40px rgba(40,16,12,.2);-webkit-backface-visibility:hidden;backface-visibility:hidden}.ft{padding:44px 14px 14px}
.face::before{content:"";position:absolute;z-index:1;left:50%;top:16px;width:68px;height:13px;margin-left:-34px;border-radius:7px;background:linear-gradient(#8C1420,#D32735 75%);box-shadow:inset 0 2px 3px rgba(48,0,6,.55),inset 0 0 0 .5px rgba(48,0,6,.35),0 1px 0 rgba(255,255,255,.9)}
/* the shine: upGrad coral, pink, cream and the soft lilac from the input focus gradient. It slides with the pointer */
.foil,.glare{position:absolute;inset:0;pointer-events:none}.foil{background:linear-gradient(118deg,#FFA9B2 0%,#FFD3CC 14%,#FFF6EC 27%,#FFDCE1 39%,#FFB7C0 50%,#FFE3D3 62%,#FFFDFA 73%,#EFE1F6 85%,#FFA9B2 100%) var(--fx) 50%/260% 100%;opacity:var(--h)}
.glare{z-index:2;opacity:var(--h);background:linear-gradient(118deg,transparent 41%,rgba(255,236,232,.2) 47%,rgba(255,255,255,.3) 50%,rgba(255,226,212,.2) 53%,transparent 59%) var(--fx) 50%/260% 100%}
.pic::before{content:"";position:absolute;inset:0;opacity:var(--h);background:radial-gradient(circle at var(--mx) var(--my),rgba(255,255,255,.95),rgba(255,240,232,.5) 26%,transparent 56%),linear-gradient(118deg,#FFA9B2 20%,#FFD9CC 34%,#FFF3EA 43%,#FFFFFF 50%,#F3E6F8 57%,#FFC2CA 68%,#FFA9B2 82%) var(--fx) 50%/260% 100%}
.bk .glare{z-index:0;opacity:calc(var(--h)*.8);background:radial-gradient(circle at var(--mx) var(--my),rgba(255,255,255,.8),rgba(255,240,232,.4) 26%,transparent 56%)}
.ft .who{position:relative;z-index:3;margin-top:-1px;overflow:hidden}.ft .who::before{content:"";position:absolute;inset:0;opacity:var(--h);background:radial-gradient(130% 150% at var(--mx) 125%,rgba(238,44,60,.62),rgba(238,44,60,.2) 42%,transparent 72%)}.ft .who>*{position:relative}
.turn{position:absolute;inset:0;z-index:4;border:0;border-radius:26px;background:none;cursor:pointer;touch-action:pan-y;-webkit-tap-highlight-color:transparent}.turn:focus-visible{outline:2px solid var(--ink);outline-offset:4px;box-shadow:0 0 0 4px #fff}
.ti{position:absolute;z-index:3;right:26px;top:56px;display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:#fff;color:var(--ink);transition:background-color .2s,color .2s}.ti svg{width:17px;height:17px}.turn:hover~.flip .ti,.turn:focus-visible~.flip .ti{background:var(--r);color:#fff}
.bk{position:absolute;inset:0;display:flex;flex-direction:column;padding:50px 26px 22px;transform:rotateY(180deg);color:var(--ink);text-align:left}.bk .foil{opacity:1}.bk>:not(i){position:relative;z-index:1}
.by{display:flex;align-items:center;gap:12px}.av{flex:none;position:relative;width:52px;height:52px;border-radius:50%;overflow:hidden;background:#FFBCC3;box-shadow:0 0 0 2px #fff}.av img{position:absolute;left:50%;top:-10px;height:138px;width:auto;max-width:none;transform:translateX(-50%)}
.by b{display:block;font:600 17px/1.25 "Plus Jakarta Sans",Figtree,sans-serif;letter-spacing:-.02em}.by span{display:block;margin-top:2px;font-size:12.5px;line-height:1.35;color:#4d4446}
.bk h3{margin-top:26px!important;font:600 18px/1.3 "Plus Jakarta Sans",Figtree,sans-serif;letter-spacing:-.02em}.bk ul{margin-top:10px!important}.bk li{padding:15px 0;font-size:15.5px;line-height:1.35;border-top:1px solid rgba(110,40,48,.16)}.bk li:first-child{border-top:0}
.bt{display:flex;align-items:center;justify-content:space-between;margin-top:auto}.bt img{height:19px;width:auto}.bt .ti{position:static;background:var(--ink);color:#fff}
.pic{position:relative;height:350px;overflow:hidden;border-radius:14px 14px 0 0;background:linear-gradient(#FFD6DA,#FFBCC3)}.pic .sp{top:-50px;height:610px}
.who{padding:16px 16px 18px;border-radius:0 0 14px 14px;background:var(--ink);color:#fff;text-align:center}.who small{color:#FF8A95}.who span{color:#c4c4c4}
.tkw{grid-area:tic;z-index:2;align-self:center;justify-self:end;width:100%;max-width:372px}.tk{--s:calc(100% - 136px)}.up{padding:26px 26px 24px}.tk h2{font-size:21px}.fx{display:grid;grid-template-columns:1fr 1fr;gap:14px 20px;margin-top:18px!important}
.lo{display:flex;flex-direction:column;justify-content:center;height:136px;padding:0 26px;border-top:2px dashed #dcd5cd}.lo .cd p{font-size:13px}.lo .cd-b{margin-top:9px}.lo .cd-u{flex:1}.lo .cd-f{width:100%}
@media(max-width:1300px){.hero .g{column-gap:28px;grid-template-columns:minmax(0,1fr) 330px minmax(0,1fr)}.lan{width:330px}.tkw{max-width:342px}.tk h2{font-size:20px}.up,.lo{padding-left:22px;padding-right:22px}.b3{left:calc(50% + 380px)}.b2{width:260px}}
@media(max-width:1179px){.hero .g{column-gap:36px;grid-template-columns:minmax(0,1fr) 296px minmax(0,1fr)}.lan{width:296px}.pic{height:320px}.pic .sp{height:560px}.bk{padding:46px 20px 18px}.bk h3{margin-top:22px!important}.bk li{padding:13px 0;font-size:14px}.hero h1{font-size:74px}.sub{font-size:16px}.tk h2{font-size:clamp(17.5px,1.72vw,20px)}.up,.lo{padding-left:20px;padding-right:20px}.lo .cd-b{gap:7px}.fx{gap:14px}.fx dd{font-size:15px}.cal ul{gap:6px}.cal :is(a,button){padding:0 11px;gap:7px;font-size:13.5px}.b1{left:calc(50% - 170px);width:340px}.b2{width:220px}.b3{left:calc(50% + 340px)}}
@media(max-width:1049px){.hero .g{display:block;min-height:0;padding:36px 0 40px}.txt{max-width:560px;margin:0 auto;text-align:center}.ok,.hero h1 em{margin-left:auto;margin-right:auto}.hero h1{font-size:88px}.sub{font-size:17px}.cal ul{gap:8px}.cal :is(a,button){padding:0 16px;gap:9px;font-size:14px}.tk h2{font-size:20px}
.stage{position:relative;display:flex;align-items:center;justify-content:center;gap:40px;overflow:hidden;margin:32px -40px 0;padding:0 40px 44px}.lan{flex:none;width:310px}.pic{height:300px}.pic .sp{height:530px;top:-44px}.tkw{flex:0 1 372px;max-width:372px;margin-top:60px}.dots{display:none}
.b1{left:calc(50% - 380px);width:372px;height:70%}.b2{left:calc(50% - 40px);width:300px;height:44%}.b3{left:calc(50% + 260px);height:34%}.cal{display:flex;align-items:center;justify-content:center;gap:18px;margin-top:28px}.cal ul{margin:0}}
@media(max-width:767px){.hero .g{padding:24px 0 28px}.ok{width:44px;height:44px;margin-top:7px}.hero h1{font-size:clamp(62px,19vw,78px)}.sub{font-size:16px}.cal :is(a,button){padding:0 8px;gap:8px}
.stage{display:block;margin:22px -16px 0;padding:0 16px 26px}.lan{width:264px;margin:0 auto}.hw{top:-77px;width:57.600px;height:164.800px;margin-left:-28.800px}.badge{margin-top:62px}.ft{padding:36px 12px 12px}.face,.turn{border-radius:22px}.face::before{top:13px;width:56px;height:11px;margin-left:-28px}.ti{right:20px;top:44px;width:32px;height:32px}.bk{padding:36px 18px 14px}.av{width:42px;height:42px}.av img{height:112px;top:-8px}.by{gap:10px}.by b{font-size:15.5px}.by span{font-size:11.5px}.bk h3{margin-top:14px!important;font-size:15.5px}.bk ul{margin-top:4px!important}.bk li{padding:10px 0;font-size:13.5px;line-height:1.3}.bt img{height:16px}.pic{height:232px}.pic .sp{top:-34px;height:390px}.who{padding:13px 14px 15px}.who b{font-size:18px}
.tkw{max-width:none;margin-top:22px}.tk{border-radius:20px}.up{padding:22px 20px 20px}.lo{padding:0 20px}.tk h2{font-size:clamp(18px,5.4vw,21px)}.b1{left:19%;width:62%;height:62%}.b2{left:0;width:50%;height:36%}.b3{left:62%;right:0;height:38%}.cal{display:block;margin-top:24px}.cal ul{margin-top:12px}}
'''
CLASP='M36 154.500c-7.800 0-10 5.500-10 13.500v19.500a10 10 0 0 0 20 0V168c0-8-2.200-13.500-10-13.500Z'
HW=f'''<svg class="hw" viewBox="0 0 72 206" aria-hidden="true"><defs>
<linearGradient id="lw-r"><stop stop-color="#08080a"/><stop offset=".07" stop-color="#1d1d20"/><stop offset=".3" stop-color="#46464c"/><stop offset=".46" stop-color="#2a2a2e"/><stop offset=".72" stop-color="#17171a"/><stop offset=".92" stop-color="#26262a"/><stop offset="1" stop-color="#060607"/></linearGradient>
<linearGradient id="lw-s" x2="0" y2="1"><stop offset=".45" stop-opacity="0"/><stop offset="1" stop-opacity=".62"/></linearGradient>
<pattern id="lw-w" width="5" height="3.200" patternUnits="userSpaceOnUse" patternTransform="translate(16)"><path d="M-.500 3.600 2.500.6 5.500 3.600" fill="none" stroke="#000" stroke-opacity=".6" stroke-width="1"/><path d="M-.500 2.500 2.500-.500 5.500 2.500" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width=".8"/></pattern>
<linearGradient id="lw-c" x2="0" y2="1"><stop stop-color="#fff"/><stop offset=".12" stop-color="#e3e6ea"/><stop offset=".36" stop-color="#a5abb3"/><stop offset=".52" stop-color="#f6f7f9"/><stop offset=".7" stop-color="#c2c7cd"/><stop offset=".92" stop-color="#777d86"/><stop offset="1" stop-color="#b9bec5"/></linearGradient>
<linearGradient id="lw-x"><stop stop-color="#3f444c" stop-opacity=".55"/><stop offset=".14" stop-color="#fff" stop-opacity=".1"/><stop offset=".3" stop-color="#fff" stop-opacity=".85"/><stop offset=".42" stop-color="#fff" stop-opacity="0"/><stop offset=".7" stop-color="#5a606a" stop-opacity=".3"/><stop offset=".84" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#3f444c" stop-opacity=".6"/></linearGradient>
<linearGradient id="lw-b"><stop stop-color="#5c626b"/><stop offset=".26" stop-color="#fff"/><stop offset=".5" stop-color="#b4bac1"/><stop offset=".78" stop-color="#6c727b"/><stop offset="1" stop-color="#d5d8dc"/></linearGradient>
<linearGradient id="lw-m" gradientUnits="userSpaceOnUse" x1="25" y1="153" x2="47" y2="199"><stop stop-color="#fdfdfe"/><stop offset=".16" stop-color="#c3c8ce"/><stop offset=".3" stop-color="#7f868f"/><stop offset=".42" stop-color="#eef0f2"/><stop offset=".58" stop-color="#b9bfc6"/><stop offset=".72" stop-color="#7a808a"/><stop offset=".84" stop-color="#e8eaed"/><stop offset="1" stop-color="#8b7f86"/></linearGradient>
<radialGradient id="lw-d" cx=".4" cy=".35"><stop stop-color="#666c75"/><stop offset=".6" stop-color="#9aa1a9"/><stop offset="1" stop-color="#eceef1"/></radialGradient>
<filter id="lw-f" x="-60%" y="-20%" width="220%" height="150%"><feGaussianBlur stdDeviation="2.600"/></filter><filter id="lw-g"><feGaussianBlur stdDeviation=".35"/></filter></defs>
<path d="M19 0h40v132H19z" fill="#5a0009" opacity=".34" filter="url(#lw-f)"/><path d="{CLASP}" transform="translate(2 3)" fill="none" stroke="#4a0a12" stroke-opacity=".42" stroke-width="5" filter="url(#lw-f)"/>
<path d="M16 0h40v132H16z" fill="url(#lw-r)"/><path d="M16 0h40v132H16z" fill="url(#lw-w)"/><path d="M18.700 0v132M53.300 0v132" stroke="#000" stroke-opacity=".55" stroke-width=".8"/><path d="M17.200 0v132M54.800 0v132" stroke="#fff" stroke-opacity=".2" stroke-width=".9" stroke-dasharray="1.600 1.200"/>
<path d="M16 92h40v40H16z" fill="url(#lw-s)"/><path d="M21 120.500h30.500" stroke="#000" stroke-opacity=".7" stroke-width="1.600" stroke-dasharray="3.400 1.800" transform="translate(0 .9)"/><path d="M21 120.500h30.500" stroke="#a9a9b0" stroke-width="1.200" stroke-dasharray="3.400 1.800"/>
<path d="M32.500 142h7v6h-7z" fill="url(#lw-b)"/>
<rect x="13" y="127" width="46" height="16" rx="3" fill="url(#lw-c)"/><rect x="13" y="127" width="46" height="16" rx="3" fill="url(#lw-x)"/><path d="M14 131h44M14 133.500h44M14 136h44M14 138.500h44" stroke="#4a5059" stroke-opacity=".13" stroke-width=".5"/><rect x="13.300" y="127.300" width="45.400" height="15.400" rx="2.700" fill="none" stroke="#4d535c" stroke-opacity=".6" stroke-width=".6"/><path d="M15.500 128.100h41" stroke="#fff" stroke-width=".9" stroke-linecap="round"/>
<circle cx="20.500" cy="135" r="2" fill="url(#lw-d)"/><circle cx="51.500" cy="135" r="2" fill="url(#lw-d)"/>
<path d="{CLASP}" fill="none" stroke="#4c525b" stroke-width="5.600"/><path d="{CLASP}" fill="none" stroke="url(#lw-m)" stroke-width="4.700"/><path d="{CLASP}" fill="none" stroke="#2f343b" stroke-opacity=".38" stroke-width="1.100" transform="translate(1 .8)" filter="url(#lw-g)"/><path d="{CLASP}" fill="none" stroke="#fff" stroke-opacity=".92" stroke-width="1.200" transform="translate(-.8 -.7)" filter="url(#lw-g)"/>
<path d="M43.300 163.500h5.400M43.300 182h5.400" stroke="#3f444c" stroke-opacity=".75" stroke-width=".8"/><rect x="47.200" y="165.500" width="4.600" height="7.600" rx="2" fill="url(#lw-c)" stroke="#565c65" stroke-width=".5"/>
<rect x="29" y="146" width="14" height="10" rx="2.600" fill="url(#lw-b)" stroke="#4d535c" stroke-opacity=".7" stroke-width=".6"/><path d="M29.500 149h13M29.500 153h13" stroke="#3f444c" stroke-opacity=".5" stroke-width=".6"/><path d="M29.800 149.700h12.400" stroke="#fff" stroke-opacity=".6" stroke-width=".5"/>
</svg>'''
TURN='<path d="M20 11a8 8 0 0 0-14.300-4L4 9"/><path d="M4 4.500V9h4.500"/><path d="M4 13a8 8 0 0 0 14.300 4L20 15"/><path d="M20 19.500V15h-4.500"/>'
# the badge behaves like a real one on a lanyard: a small spring simulation for swing, tilt and flip. It only runs while something moves
E_JS='''
(function(){var lan=document.getElementById('lan'),bd=document.getElementById('badge'),fl=bd.querySelector('.flip'),bt=document.getElementById('turn'),ft=bd.querySelector('.ft'),bk=bd.querySelector('.bk');
var calm=matchMedia('(prefers-reduced-motion:reduce)'),REST=-2,a=REST,av=0,y=0,yv=0,p=0,pv=0,h=0,mx=.5,my=.3,on=false,back=false,tx=0,ty=0,px=null,last=0,raf=0,show=0,acc=0;
function draw(){var s=(mx-.5)+Math.sin(y*Math.PI/180)*.5;lan.style.transform='rotate('+a.toFixed(3)+'deg)';fl.style.transform='rotateX('+p.toFixed(3)+'deg) rotateY('+y.toFixed(3)+'deg)';
var m=Math.cos(y*Math.PI/180)<0?1-mx:mx;bd.style.setProperty('--h',h.toFixed(3));bd.style.setProperty('--mx',(m*100).toFixed(1)+'%');bd.style.setProperty('--my',(my*100).toFixed(1)+'%');bd.style.setProperty('--fx',Math.max(0,Math.min(100,50+s*78)).toFixed(1)+'%')}
function step(d){var yt=(back?180:0)+tx*15,pt=-ty*9,ar=REST-tx*1.6;av+=(-(a-ar)*46-av*2.6)*d;a+=av*d;if(a>15){a=15;av*=-.3}if(a<-19){a=-19;av*=-.3}
yv+=(-(y-yt)*62-yv*10.5)*d;y+=yv*d;pv+=(-(p-pt)*90-pv*13)*d;p+=pv*d}
function tick(t){raf=0;var d=Math.min(.05,(t-(last||t-16))/1000);last=t;
if(show){var k=(t-show)/1300;if(k>=1){show=0;tx=0;ty=0}else{tx=Math.sin(k*Math.PI*2)*.8;mx=-.15+k*1.3;my=.35}}
for(acc+=d;acc>=1/120;acc-=1/120)step(1/120);
if(on){mx+=((tx+1)/2-mx)*Math.min(1,d*14);my+=((ty+1)/2-my)*Math.min(1,d*14)}
var ht=on||show?1:Math.min(1,Math.abs(yv)/160);h+=(ht-h)*Math.min(1,d*(ht>h?11:4.5));draw();
var yt=(back?180:0)+tx*15;if(on||show||h>.004||Math.abs(av)>.05||Math.abs(a-REST+tx*1.6)>.02||Math.abs(yv)>.05||Math.abs(y-yt)>.02||Math.abs(pv)>.05||Math.abs(p+ty*9)>.02)go();else{h=0;a=REST;y=yt;p=0;last=0;draw()}}
function go(){if(!raf)raf=requestAnimationFrame(tick)}
function at(e){var b=bd.getBoundingClientRect();tx=Math.max(-1,Math.min(1,(e.clientX-b.left)/b.width*2-1));ty=Math.max(-1,Math.min(1,(e.clientY-b.top)/b.height*2-1))}
function enter(e){on=true;show=0;px=e.clientX;if(calm.matches){h=1;mx=.5;draw();return}at(e);if(h<.05){mx=(tx+1)/2;my=(ty+1)/2}go()}
function leave(){if(!on)return;on=false;px=null;tx=ty=0;if(calm.matches){h=0;draw();return}go()}
bt.addEventListener('pointerenter',function(e){if(e.pointerType!=='touch')enter(e)});bt.addEventListener('pointerdown',function(e){if(e.pointerType==='touch')enter(e)});
bt.addEventListener('pointermove',function(e){if(!on||calm.matches)return;at(e);if(px!==null)av-=Math.max(-26,Math.min(26,(e.clientX-px)*.95));px=e.clientX;go()});
bt.addEventListener('pointerleave',leave);bt.addEventListener('pointercancel',leave);bt.addEventListener('pointerup',function(e){if(e.pointerType==='touch')leave()});
function turn(){back=!back;show=0;bt.setAttribute('aria-expanded',back);bt.setAttribute('aria-label',back?'Turn the badge back to the speaker':"Turn the badge over to see what you'll walk away with");ft.setAttribute('aria-hidden',back);bk.setAttribute('aria-hidden',!back);if(calm.matches){y=back?180:0;draw();return}av+=back?-34:34;go()}
bt.addEventListener('click',turn);bt.addEventListener('keydown',function(e){if(e.key==='Escape'&&back)turn()});
bt.hidden=false;if(!calm.matches){av=52;go();if('IntersectionObserver' in window){var io=new IntersectionObserver(function(s){if(s[0].isIntersecting){io.disconnect();setTimeout(function(){if(!on&&!back&&!calm.matches){show=performance.now();go()}},1500)}},{threshold:.5});io.observe(bd)}}
})();'''
E=f'''{TXT(STROKE("#EE2C3C",".38"))}
<div class="stage"><i class="blk b1"></i><i class="blk b2"></i><i class="blk b3"></i><i class="dots"></i>
<div class="lan" id="lan">{HW}<div class="badge" id="badge"><button type="button" class="turn" id="turn" hidden aria-expanded="false" aria-controls="badge-back" aria-label="Turn the badge over to see what you'll walk away with"></button><div class="flip">
<div class="face ft"><i class="foil"></i><div class="pic">{IMG}</div>{WHO}<i class="glare"></i><span class="ti" aria-hidden="true">{sv(TURN,2)}</span></div>
<div class="face bk" id="badge-back" aria-hidden="true"><i class="foil"></i><i class="glare"></i><div class="by"><span class="av"><img src="assets/img/speaker-cutout.webp" width="640" height="897" alt=""></span><div><b>{NAME}</b><span>{ROLE}</span></div></div>
<h3>What you'll walk away with</h3><ul><li>Spot the scholarships you qualify for</li><li>Write an application that wins funding</li><li>Never miss a deadline</li><li>Stack your funding smartly</li></ul>
<div class="bt"><img src="assets/img/upgrad-logo.png" width="784" height="201" alt=""><span class="ti" aria-hidden="true">{sv(TURN,2)}</span></div></div></div></div></div>
<div class="tkw"><div class="tk ny"><div class="up">{HEAD}{FX}</div><div class="lo">{CD}</div></div></div></div>
{CAL}'''

page=lambda hero,css,js='':f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>You're in! | Exclusive Scholarship Opportunities to Study Abroad | upGrad</title>
<meta name="description" content="Your seat for the free expert talk on study abroad scholarships is confirmed. Mon, 7 Dec, 7:30 PM IST.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#FFFFFF">
{fonts}
<style id="thank-you">{CSS}{css}</style>
</head>
<body class="bg-white ty">
<header class="border-b border-system-stroke-default bg-white"><div class="mx-auto max-w-1440 px-4 md:px-spacing40 lg:px-spacing100 flex items-center justify-between py-spacing12">
<img class="h-[1.5rem] w-auto md:h-[1.75rem]" src="assets/img/upgrad-logo.png" alt="upGrad" width="784" height="201"><span class="hd-ok">{sv('<circle cx="12" cy="12" r="9"/><path d="m8.200 12.300 2.600 2.600 5-5.400"/>')}Seat confirmed</span></div></header>
<main>
<section class="hero"><div class="wrap"><div class="g">
{hero}
</div></div></section>
<section class="wa"><div class="wrap g"><div><p class="eb">Next step · Don't skip this</p><h2>Join our WhatsApp community</h2><p class="lead">Get session reminders, the joining link and <span style="white-space:nowrap">post-webinar</span> resources, straight on WhatsApp.</p>
<ul><li>{sv(TICK,2.2)}Reminder before the session goes live</li><li>{sv(TICK,2.2)}Session slides and resources after the talk</li><li>{sv(TICK,2.2)}First to hear about upcoming expert talks</li></ul>
<a class="btn" id="wa" href="{WA}" target="_blank" rel="noopener">{im('whatsapp',20)}Join WhatsApp community</a></div>
<div class="qr"><img src="assets/img/whatsapp-qr.svg" width="228" height="228" alt="QR code to join the WhatsApp community">On desktop? Scan with your phone</div></div></section>
<section class="pre"><div class="wrap"><p class="eb">Before the session</p><h2>Make the most of your hour</h2><ul>
<li><div class="top"><span class="ic">{sv(MAIL)}</span><span class="no" aria-hidden="true">1</span></div><div><h3>Check your inbox</h3><p>Look for the Zoom link from us. Not there? Check spam or promotions.</p></div></li>
<li><div class="top"><span class="ic">{sv(CHAT)}</span><span class="no" aria-hidden="true">2</span></div><div><h3>Bring your questions</h3><p>Note your target country, course and budget. The expert answers live in the Q&amp;A.</p></div></li>
<li class="inv"><div class="top"><span class="ic">{sv(FRND)}</span><span class="no" aria-hidden="true">3</span></div><div><h3>Bring your +1</h3><p>Know someone planning to study abroad? Share the webinar link and bring them along.</p><button type="button" class="btn" id="share">{sv(SHR)}<span>Share webinar link</span></button><span class="sr" id="share-s" role="status"></span></div></li>
</ul></div></section>
</main>
{foot}
<script>{JS}{js}</script>
</body>
</html>
'''
for f,hero,css,js in (('thank-you-c.html',C,C_CSS,''),('thank-you-e.html',E,E_CSS,E_JS)):
    old=''
    try: old=re.search(r'<!-- design-switcher.*?<!-- /design-switcher -->\n',open(f).read(),re.S).group(0)
    except Exception: pass
    h=page(hero,css,js).replace('</body>',old+'</body>'); open(f,'w').write(h); print('built',f,len(h))
