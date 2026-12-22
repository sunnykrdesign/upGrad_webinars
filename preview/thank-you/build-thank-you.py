"""Build thank-you.html, the page people see after registering. Fonts, the split-flap timer and the footer
are taken from option-1g.html so both pages stay the same.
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
/* hero: the webinar page's hero, with the ticket in the speaker's place */
.hero{background:#F7F3EF;overflow:hidden}
.hero .g{display:grid;grid-template-columns:minmax(0,1fr) 600px;grid-template-rows:1fr auto auto 1fr;grid-template-areas:". art" "txt art" "cal art" ". art";column-gap:40px;min-height:clamp(520px,calc(100svh - 69px),720px)}
.txt{grid-area:txt}.cal{grid-area:cal}.art{grid-area:art;position:relative;display:flex;align-items:center}
.ok{display:grid;place-items:center;width:52px;height:52px;margin:9px 0 0 9px;border-radius:50%;background:var(--r);color:#fff;box-shadow:0 0 0 9px rgba(238,44,60,.12)}.ok svg{width:26px;height:26px}
.hero h1{margin-top:clamp(20px,3.6vh,32px);font-weight:600;line-height:.9;font-size:clamp(64px,min(11.32vh,7.08vw),102px)}
.hero h1 .k{display:block;font-size:.387em;line-height:1.378;letter-spacing:-.025em;margin-bottom:.142em}
.hero h1 em{display:block;position:relative;width:max-content;font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;letter-spacing:-.01em;color:var(--r);white-space:nowrap}
.hero h1 em svg{position:absolute;left:2%;bottom:-.06em;width:96%;height:.16em}
.sub{margin-top:clamp(14px,2.8vh,26px)!important;max-width:29rem;font-size:clamp(16px,2vh,18px);line-height:1.5;color:var(--g6);text-wrap:pretty}.sub b{font-weight:500;color:var(--ink)}
.cal{margin-top:clamp(20px,4vh,36px)}.cal p{font-size:14px;color:var(--g6)}.cal ul{display:flex;gap:10px;margin-top:12px}
.cal :is(a,button){display:inline-flex;align-items:center;justify-content:center;gap:9px;height:46px;padding:0 16px;border:1px solid #e2dad1;border-radius:10px;background:#fff;font-size:14px;font-weight:500;color:var(--ink);white-space:nowrap;transition:border-color .15s}.cal :is(a,button):hover{border-color:var(--ink)}.cal img{width:18px;height:18px}
.blk{position:absolute}.b1{left:42%;right:-100vw;top:0;height:62%;background:var(--r)}.b2{left:10%;bottom:0;width:54%;height:46%;background:#FFC9CE}.b3{left:calc(80% + 0px);right:-100vw;bottom:0;height:38%;background:var(--ink)}
.dots{position:absolute;left:14%;top:12%;width:120px;height:120px;background-image:radial-gradient(var(--r) 2px,transparent 2.5px);background-size:16px 16px}
/* ticket: the notches are cut out, so the colour blocks show through them */
.tkw{position:relative;z-index:2;width:100%;filter:drop-shadow(0 14px 26px rgba(40,16,12,.16))}
.tk{--s:150px;display:flex;border-radius:20px;overflow:hidden;background:#fff;-webkit-mask:radial-gradient(circle 11px at var(--s) 0,#0000 97%,#000),radial-gradient(circle 11px at var(--s) 100%,#0000 97%,#000);-webkit-mask-composite:source-in;mask:radial-gradient(circle 11px at var(--s) 0,#0000 97%,#000),radial-gradient(circle 11px at var(--s) 100%,#0000 97%,#000);mask-composite:intersect}
.stub{flex:0 0 var(--s);display:flex;flex-direction:column;justify-content:space-between;padding:28px 20px 26px 24px;background:var(--ink);color:#fff}
.stub small{display:block;font-size:12px;color:#a9a9a9}.stub b{display:block;margin-top:6px;font:500 30px/1.08 "Plus Jakarta Sans",Figtree,sans-serif;letter-spacing:-.03em}.stub span{font-size:13px;color:#d5d5d5}
.body{flex:1;min-width:0;padding:28px 28px 26px;border-left:2px dashed #dcd5cd;margin-left:-1px}
.body h2{margin-top:9px;font-size:23px;line-height:1.25;letter-spacing:-.02em;font-weight:600}.body .eb{font-size:11px}
.fx{display:flex;gap:30px;margin-top:20px!important}.fx dt{font-size:13px;line-height:1.3;color:var(--g6)}.fx dd{margin-top:3px;font-size:16px;line-height:1.3;font-weight:500;white-space:nowrap}.fx .y{color:#2F7A4E}
.cd{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:22px;padding-top:20px;border-top:1px solid #ece6df}.cd p{font-size:14px;line-height:1.35;color:var(--g6)}
.cd-b{display:flex;gap:9px}.cd-u{display:flex;flex-direction:column;align-items:center;gap:7px}.cd-u small{font-size:11px;line-height:1;color:#6b6b6b}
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
@media(max-width:1240px){.ty .wrap{padding:0 40px}.hero .g{grid-template-columns:minmax(0,1fr) 540px;column-gap:28px}.tk{--s:124px}.stub{padding-left:20px}.stub b{font-size:26px}.body{padding:26px 22px 24px}.fx{gap:22px}.cal .x{display:none}}
@media(max-width:1099px){.hero .g{grid-template-columns:1fr;grid-template-rows:none;grid-template-areas:"txt" "art" "cal";min-height:0;padding-bottom:40px}.txt{padding-top:44px}.art{justify-content:center;margin:36px -40px 0;padding:44px 40px}.tkw{max-width:600px}.b2{left:6%}.dots{display:none}.cal .x{display:inline}.tk{--s:150px}.wa .g{gap:40px}}
@media(max-width:767px){.ty .wrap{padding:0 16px}.ty h2{font-size:29px}.hd-ok{min-height:40px}
.txt{padding-top:24px}.ok{width:44px;height:44px;margin:7px 0 0 7px;box-shadow:0 0 0 7px rgba(238,44,60,.12)}.ok svg{width:22px;height:22px}.hero h1{margin-top:20px;font-size:clamp(62px,19vw,78px)}.sub{margin-top:16px!important;font-size:16px}
.art{margin:26px -16px 0;padding:26px 16px}.b1{left:38%;height:58%}.b2{left:0;width:56%;height:42%}.b3{left:56%;height:42%}
/* on phones the stub sits on top and the notches move to the sides */
.tk{--s:88px;flex-direction:column;border-radius:18px;-webkit-mask-image:radial-gradient(circle 10px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 10px at 100% var(--s),#0000 97%,#000);mask-image:radial-gradient(circle 10px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 10px at 100% var(--s),#0000 97%,#000)}
.stub{flex-direction:row;align-items:flex-end;padding:0 20px 18px}.stub b{margin-top:3px;font-size:24px}.stub b br{display:none}.stub span{padding-bottom:3px}
.body{margin:-1px 0 0;padding:22px 20px 22px;border-left:0;border-top:2px dashed #dcd5cd}.body h2{font-size:clamp(18px,5.4vw,21px);margin-top:8px}.fx{justify-content:space-between;gap:12px;margin-top:18px!important}
.cd{display:block;margin-top:18px;padding-top:16px}.cd p br{display:none}.cd-b{gap:8px;margin-top:12px}.cd-u{flex:1;min-width:0}.cd-f{width:100%}
.hero .g{padding-bottom:28px}.cal{margin-top:24px}.cal ul{gap:8px}.cal li{flex:1}.cal :is(a,button){width:100%;height:48px;padding:0 8px;gap:8px}.cal .x{display:none}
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
HTML=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>You're in! | Exclusive Scholarship Opportunities to Study Abroad | upGrad</title>
<meta name="description" content="Your seat for the free expert talk on study abroad scholarships is confirmed. Mon, 7 Dec, 7:30 PM IST.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#FFFFFF">
{fonts}
<style id="thank-you">{CSS}</style>
</head>
<body class="bg-white ty">
<header class="border-b border-system-stroke-default bg-white"><div class="mx-auto max-w-1440 px-4 md:px-spacing40 lg:px-spacing100 flex items-center justify-between py-spacing12">
<img class="h-[1.5rem] w-auto md:h-[1.75rem]" src="assets/img/upgrad-logo.png" alt="upGrad" width="784" height="201"><span class="hd-ok">{sv('<circle cx="12" cy="12" r="9"/><path d="m8.200 12.300 2.600 2.600 5-5.400"/>')}Seat confirmed</span></div></header>
<main>
<section class="hero"><div class="wrap"><div class="g">
<div class="txt"><span class="ok">{sv(TICK,2.6)}</span><h1><span class="k">Thanks for registering.</span> <em>You’re in!<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M3 14C70 5 180 3 297 10" fill="none" stroke="#EE2C3C" stroke-opacity=".38" stroke-width="5" stroke-linecap="round"/></svg></em></h1>
<p class="sub">Your seat for <b>Exclusive Scholarship Opportunities to Study Abroad</b> is confirmed. The Zoom link is on its way to your registered email.</p></div>
<div class="art"><i class="blk b1"></i><i class="blk b2"></i><i class="blk b3"></i><i class="dots"></i>
<div class="tkw"><div class="tk"><div class="stub"><div><small>Ticket type</small><b>Free <br>pass</b></div><span>Admit one</span></div>
<div class="body"><p class="eb">Free expert talk · Live on Zoom</p><h2>Exclusive Scholarship Opportunities to Study Abroad</h2>
<dl class="fx"><div><dt>Date</dt><dd>Mon, 7 Dec</dd></div><div><dt>Time</dt><dd>7:30 PM IST</dd></div><div><dt>Seat</dt><dd class="y">Confirmed</dd></div></dl>
<div class="cd" data-s="on"><p>Event <br>starts in</p><span class="sr" id="cd-sr"></span><div class="cd-b" aria-hidden="true">{cell('d','Days')}{cell('h','Hours')}{cell('m','Mins')}{cell('s','Secs')}</div></div></div></div></div></div>
<div class="cal"><p id="cal-l">Add to calendar</p><ul aria-labelledby="cal-l"><li><a id="c-g" href="#" target="_blank" rel="noopener">{im('google-calendar',18)}<span>Google<span class="x"> Calendar</span></span></a></li><li><a id="c-o" href="#" target="_blank" rel="noopener">{im('outlook',18)}Outlook</a></li><li><button type="button" id="c-a">{im('apple',18)}<span>Apple<span class="x"> / .ics</span></span></button></li></ul></div>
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
<script>{JS}</script>
</body>
</html>
'''
old=''
try: old=re.search(r'<!-- design-switcher.*?<!-- /design-switcher -->\n',open('thank-you.html').read(),re.S).group(0)
except Exception: pass
open('thank-you.html','w').write(HTML.replace('</body>',old+'</body>'))
print('built thank-you.html',len(HTML))
