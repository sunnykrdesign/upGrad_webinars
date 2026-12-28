"""Build the page people see after registering, in two versions to compare: thank-you-c.html (centred headline on a
red band, one wide ticket) and thank-you-e.html (the speaker as a conference badge in the middle). Version E also comes
with a wide badge for two or three speakers: thank-you-e-2-speakers.html and thank-you-e-3-speakers.html. Names, roles
and the blank picture frames for those come from preview/speakers/build-speakers.py, so they match the webinar pages. Everything below the
hero is shared. Fonts, the countdown numbers and the footer are taken from option-1e.html so the pages stay the same.
Run from the repo root: python3 preview/thank-you/build-thank-you.py"""
import re
SRC=open('option-1e.html').read()
EVENT='2026-12-07T19:30:00+05:30'
WA='https://chat.whatsapp.com/YOUR-INVITE-CODE'   # TODO before launch: the real community invite (and rerun make-qr.py)
SHARE='index.html'                                # TODO before launch: the public webinar page address
fonts=re.search(r'<link rel="preconnect".*?<link rel="stylesheet" href="assets/css/v3.css">\s*<style>.*?</style>',SRC,re.S).group(0)
x='&family=Plus+Jakarta+Sans:wght@500;600&family=Instrument+Serif:ital@1';assert x in fonts;fonts=fonts.replace(x,'')  # option 1E's heading fonts are not used here
nums=re.search(r'/\* countdown numbers \*/.*?(?=\n\.cd\.nod)',SRC,re.S).group(0)
i=SRC.index('<footer'); foot=SRC[i:SRC.index('</footer>')+9]
im=lambda n,s:f'<img src="assets/img/brand/{n}.svg" width="{s}" height="{s}" alt="">'
sv=lambda p,w=1.8:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
TICK='<path d="m5 12.500 4.500 4.500L19 7.500"/>'; MAIL='<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7.500 8 6 8-6"/>'
SHR='<circle cx="6" cy="12" r="2.600"/><circle cx="17.500" cy="5.500" r="2.600"/><circle cx="17.500" cy="18.500" r="2.600"/><path d="m8.300 10.700 6.900-3.900M8.300 13.300l6.900 3.900"/>'
# the confirmation tick: a twelve-point seal, red on the light page and white on the red band
DOC='<svg viewBox="0 0 34 42"><path d="M4 0h18l12 12v26a4 4 0 0 1-4 4H4a4 4 0 0 1-4-4V4a4 4 0 0 1 4-4Z" fill="#EE2C3C"/><path d="M22 0v8a4 4 0 0 0 4 4h8Z" fill="#FF9AA3"/><path d="M8 22h18M8 28h18M8 34h11" stroke="#fff" stroke-width="2.400" stroke-linecap="round"/></svg>'
SEAL='<svg viewBox="0 0 100 100" aria-hidden="true"><path class="sl" d="M44.94 4.12Q50 0 55.06 4.12L57.92 6.44Q61 8.95 64.92 8.32L68.56 7.73Q75 6.7 77.32 12.79L78.64 16.24Q80.05 19.95 83.76 21.36L87.21 22.68Q93.3 25 92.27 31.44L91.68 35.08Q91.05 39 93.56 42.08L95.88 44.94Q100 50 95.88 55.06L93.56 57.92Q91.05 61 91.68 64.92L92.27 68.56Q93.3 75 87.21 77.32L83.76 78.64Q80.05 80.05 78.64 83.76L77.32 87.21Q75 93.3 68.56 92.27L64.92 91.68Q61 91.05 57.92 93.56L55.06 95.88Q50 100 44.94 95.88L42.08 93.56Q39 91.05 35.08 91.68L31.44 92.27Q25 93.3 22.68 87.21L21.36 83.76Q19.95 80.05 16.24 78.64L12.79 77.32Q6.7 75 7.73 68.56L8.32 64.92Q8.95 61 6.44 57.92L4.12 55.06Q0 50 4.12 44.94L6.44 42.08Q8.95 39 8.32 35.08L7.73 31.44Q6.7 25 12.79 22.68L16.24 21.36Q19.95 19.95 21.36 16.24L22.68 12.79Q25 6.7 31.44 7.73L35.08 8.32Q39 8.95 42.08 6.44Z"/><path class="ck" pathLength="1" d="m32.500 51.500 12 11.800L68 39.300"/></svg>'
cell=lambda u,l:f'<span class="cd-u" data-u="{u}"><b>00</b><small>{l}</small></span>'
CSS='''
.ty{--r:#EE2C3C;--ink:#141414;--g6:#5f5f5f;color:var(--ink)}.ty *{box-sizing:border-box}:where(.ty main) :where(ul,dl,dd,p){margin:0;padding:0;list-style:none}
.ty .wrap{max-width:1440px;margin:0 auto;padding:0 100px}
/* one font everywhere, the design system one, as on the webinar page */
.ty h2,.ty h3,.ty h1{font-family:"CircularXX TT",Figtree,"Noto Sans",sans-serif;text-wrap:balance}
.ty h2{font-weight:500;font-size:42px;line-height:1.12;letter-spacing:-.03em;margin-top:10px}
.ty .eb{font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--r)}
.ty .btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:52px;padding:0 26px;border-radius:10px;font-weight:600;font-size:16px;white-space:nowrap;transition:background .2s}
.ty :is(a,button):focus-visible{outline:2px solid var(--r);outline-offset:3px}
.hd-ok{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-size:14px;font-weight:500;color:#333}.hd-ok svg{width:20px;height:20px;color:#3F9161}
/* hero pieces both versions share */
.hero{background:#F7F3EF;overflow:hidden}.hero .g{position:relative}
.ok{display:block;width:70px;height:70px;--sl:var(--r);--ck:#fff}.ok svg{display:block;width:100%;height:100%;overflow:visible}.ok .sl{fill:var(--sl)}.ok .ck{fill:none;stroke:var(--ck);stroke-width:9.5;stroke-linecap:round;stroke-linejoin:round}
.hero h1{margin-top:20px;font-weight:600;line-height:.9;font-size:88px}
.hero h1 .k{display:block;font-size:.387em;line-height:1.378;letter-spacing:-.025em;margin-bottom:.142em}
.hero h1 em{display:block;position:relative;width:max-content;font-style:normal;font-size:.78em;line-height:1.1;letter-spacing:-.035em;color:var(--r);white-space:nowrap}
.hero h1 em svg{position:absolute;left:2%;bottom:-.06em;width:96%;height:.16em}
.sub{margin-top:16px!important;font-size:17px;line-height:1.5;color:var(--g6);text-wrap:pretty}.sub b{font-weight:500;color:var(--ink)}
/* the one thing to remember: where the Zoom link goes */
.zl{display:flex;align-items:flex-start;gap:11px;margin-top:16px!important;font-size:19px;line-height:1.38;font-weight:600;letter-spacing:-.012em;color:var(--ink)}.zl svg{flex:none;width:24px;height:24px;margin-top:1px;color:var(--r)}.zt{width:min-content}.zt span{white-space:nowrap}
@media(max-width:1049px){.zl{justify-content:center;text-align:left}.zt{width:auto}}@media(max-width:767px){.zl{font-size:18px}.zt{width:min-content}}
.sp{display:block;position:absolute;left:50%;width:auto;max-width:none;transform:translateX(-49%);user-select:none}
.who small{display:block;font-size:12px;line-height:1.3}.who b{display:block;margin-top:3px;font:600 20px/1.25 "CircularXX TT",Figtree,"Noto Sans",sans-serif;letter-spacing:-.02em}.who span{display:block;margin-top:4px;font-size:13px;line-height:1.4;text-wrap:balance}
/* ticket: the notches are cut out, so whatever is behind shows through. --s is where they sit */
.tkw{position:relative;filter:drop-shadow(0 14px 26px rgba(40,16,12,.16))}
.tk{border-radius:22px;overflow:hidden;background:#fff;-webkit-mask-composite:source-in!important;mask-composite:intersect!important}
.nx{-webkit-mask:radial-gradient(circle 11px at var(--s) 0,#0000 97%,#000),radial-gradient(circle 11px at var(--s) 100%,#0000 97%,#000);mask:radial-gradient(circle 11px at var(--s) 0,#0000 97%,#000),radial-gradient(circle 11px at var(--s) 100%,#0000 97%,#000)}
.ny{-webkit-mask:radial-gradient(circle 11px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 11px at 100% var(--s),#0000 97%,#000);mask:radial-gradient(circle 11px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 11px at 100% var(--s),#0000 97%,#000)}
.tk .eb{font-size:11px}.tk h2{margin-top:9px;line-height:1.25;letter-spacing:-.022em;font-weight:600}
.fx dt{font-size:13px;line-height:1.3;color:var(--g6)}.fx dd{margin-top:3px;font-size:16px;line-height:1.3;font-weight:500;white-space:nowrap}.fx .y{color:#2F7A4E}
.cd p{font-size:14px;line-height:1.35;color:var(--g6)}
NUMS
.cd-b{margin-top:14px}.cd-u{flex:1}.cd-u+.cd-u{margin-left:16px;padding-left:16px;border-color:#e6dfd7}.cd-u b{font-size:30px}
.cd[data-s="live"] .cd-b,.cd[data-s="over"] .cd-b{display:none}.cd[data-s="live"] p{color:var(--ink);font-weight:500}
/* WhatsApp community: the message, a phone showing what arrives, and the code to scan. The phone is decoration (the list says the same), so it is hidden from screen readers */
.wa{background:var(--ink);color:#fff;overflow:hidden}.wa .g{display:grid;grid-template-columns:minmax(0,1fr) 336px 212px;gap:56px;align-items:center;min-height:608px}.wa .tx{padding:64px 0}.wa .eb{color:#FF8A95}
.wa .lead{margin-top:14px;max-width:33rem;font-size:17px;line-height:1.5;color:#b9b9b9;text-wrap:pretty}
.wa ul{display:grid;gap:13px;margin-top:28px}.wa li{display:flex;align-items:center;gap:12px;font-size:16px;line-height:1.4;color:#ededed}.wa li svg{flex:none;width:18px;height:18px;color:#25D366}
.wa .btn{margin-top:32px;background:#25D366;color:var(--ink)}.wa .btn:hover{background:#4BE083}.wa .btn img{width:20px;height:20px}
.qr{display:flex;flex-direction:column;align-items:center;gap:12px;padding:20px 20px 16px;border-radius:22px;background:#fff;color:#333;font-size:13.5px;line-height:1.4;text-align:center}.qr img{display:block;width:100%;height:auto}
.wp{align-self:end;height:560px;padding:10px 10px 0;border-radius:46px 46px 0 0;background:#2b2b2e;box-shadow:inset 0 0 0 1.500px #56565b;user-select:none;color:var(--ink)}.wp-s{display:flex;flex-direction:column;height:100%;border-radius:37px 37px 0 0;overflow:hidden;background:linear-gradient(#fff 64px,#EFEAE2 64px)}
.wp-b{position:relative;z-index:1;display:flex;justify-content:space-between;align-items:center;padding:13px 24px 3px;background:#fff;font-size:12.5px;line-height:1.3;font-weight:600}.wp-b i{width:84px;height:23px;border-radius:12px;background:var(--ink)}.wp-b u{width:22px;height:11px;border-radius:3px;background:var(--ink)}
.wp-h{position:relative;z-index:1;margin-top:-1px;display:flex;align-items:center;gap:11px;padding:10px 16px 12px;background:#fff;border-bottom:1px solid #e6e1d9}.wp-h>span{flex:none;display:grid;place-items:center;width:40px;height:40px;border-radius:50%;box-shadow:inset 0 0 0 1px #eadfd5}.wp-h img{width:30px;height:auto}.wp-h b{display:block;font-size:15px;line-height:1.25;font-weight:600}.wp-h small{display:grid;font-size:12px;line-height:1.35;color:#6b6b6b}.wp-h small>*{grid-area:1/1;font-style:normal}.wp-h em{color:#128C4B;opacity:0}
.wp-l{display:grid;gap:9px;padding:14px 12px}.wp-d{justify-self:center;padding:4px 11px;border-radius:8px;background:#fff;font-size:11.5px;line-height:1.4;color:#5c5c5c}
.wp-m{justify-self:start;width:min(262px,100%);padding:8px 10px 7px;border-radius:4px 14px 14px 14px;background:#fff;font-size:13.5px;line-height:1.42;box-shadow:0 1px 1px rgba(0,0,0,.08);transform-origin:0 0}.wp-m time{display:block;margin-top:2px;font-size:10.5px;line-height:1.2;text-align:right;color:#6f6f6f}
.wp-k{display:grid;grid-template-columns:62px 1fr;margin-bottom:7px;border-radius:9px;overflow:hidden;background:#F5F2EE;font-size:12px;line-height:1.35;font-weight:500}.wp-k>i{position:relative;min-height:64px;overflow:hidden;background:#FFC9CE}.wp-k>i img{position:absolute;left:50%;top:7px;width:66px;max-width:none;height:auto;transform:translateX(-50%)}.wp-k>span{padding:9px 10px}.wp-k small{display:block;margin-top:2px;font-size:11px;font-weight:400;color:#6b6b6b}
.wp-f{display:flex;align-items:center;gap:10px;margin-bottom:7px;padding:9px 11px;border-radius:9px;background:#F5F2EE;font-weight:500;font-size:13px}.wp-f svg{width:24px;height:30px}
/* the phone slides up, then the messages arrive one by one. --s2 and --s3 (set by the script) scroll the chat up where the phone is too short to show all three */
.m1{--w:.8s}.m2{--w:2.7s}.m0{--w:3.75s}.m3{--w:4.6s}.wp.wt{translate:0 90px}.wt :is(.m0,.wp-m){opacity:0}
.wp.go{--o:.55s;animation:wp-in .9s cubic-bezier(.2,.9,.3,1) both}.wp.re{--o:.45s}
.go :is(.m0,.wp-m){animation:sn-pop .42s calc(var(--o) + var(--w)) cubic-bezier(.2,.9,.3,1.12) both}.re :is(.m0,.wp-m){animation:sn-off .35s ease-in forwards,sn-pop .42s calc(var(--o) + var(--w)) cubic-bezier(.2,.9,.3,1.12) forwards}
:is(.go,.re) .wp-h em{animation:wp-ty 1.9s var(--o) linear 3}:is(.go,.re) .wp-h small>span{animation:wp-co 1.9s var(--o) linear 3}
.wp.go .wp-l{animation:wp-s2 .45s calc(var(--o) + 2.55s) ease-out forwards,wp-s3 .45s calc(var(--o) + 3.6s) ease-out forwards}.wp.re .wp-l{animation:wp-s0 .4s,wp-s2 .45s calc(var(--o) + 2.55s) ease-out forwards,wp-s3 .45s calc(var(--o) + 3.6s) ease-out forwards}
@keyframes wp-in{from{translate:0 90px}to{translate:0 0}}@keyframes wp-ty{0%,42%{opacity:1}43%,100%{opacity:0}}
@keyframes wp-co{0%,42%{opacity:0}43%,100%{opacity:1}}
@keyframes wp-s0{from,to{translate:0 calc(var(--s3,0px)*-1)}}@keyframes wp-s2{from{translate:0 0}to{translate:0 calc(var(--s2,0px)*-1)}}@keyframes wp-s3{from{translate:0 calc(var(--s2,0px)*-1)}to{translate:0 calc(var(--s3,0px)*-1)}}
/* before the session: each tip has a small picture of the thing to do. The pictures are decoration, so they are hidden from screen readers */
.pre{padding:80px 0 88px}.pre ul{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 24px;margin-top:38px}
.pre h3{font-size:21px;font-weight:600;letter-spacing:-.018em;line-height:1.3}.pre li p{margin-top:7px;max-width:35ch;font-size:15.5px;line-height:1.5;color:var(--g6);text-wrap:pretty}
.pre .btn{height:46px;margin-top:18px;padding:0 20px;background:var(--r);color:#fff;font-size:15px}.pre .btn:hover{background:#F15663}.pre .btn:active{background:#BE2330}.pre .btn svg{width:18px;height:18px}
.sn{position:relative;container-type:inline-size;height:272px;margin-bottom:24px;border-radius:22px;overflow:hidden;user-select:none;color:var(--ink)}.sn-i{background:linear-gradient(160deg,#F9F5F1,#F1E8DF)}.sn-q{background:linear-gradient(160deg,#FFEDEF,#FFD0D5)}.sn-g{background:linear-gradient(160deg,#F2404F,#D01E2E)}
.sn-r{position:absolute;left:36px;right:36px;height:78px;display:flex;align-items:center;gap:14px;padding:0 18px;border-radius:16px;background:#fff}.sn-r i{flex:none;width:42px;height:42px;border-radius:50%;background:#EFE7DF}.sn-r u{display:block;height:8px;border-radius:4px;background:#EDE6DE}.sn-r u+u{margin-top:9px;background:#F4EFE9}.sn-r>span{flex:1}
.sn-r.a{top:-22px;opacity:.55;transform:scale(.9)}.sn-r.z{top:212px;opacity:.75;transform:scale(.94)}
.sn-m{position:absolute;z-index:1;left:24px;right:24px;top:78px;height:112px;display:flex;align-items:center;gap:14px;padding:0 20px;border-radius:18px;background:#fff;box-shadow:0 14px 30px rgba(70,40,20,.13)}.sn-m .c{flex:none;display:grid;place-items:center;width:50px;height:50px;border-radius:50%;background:var(--r);color:#fff}.sn-m .c svg{width:23px;height:23px}
.sn-m div{flex:1;min-width:0}.sn-m small{display:flex;justify-content:space-between;font-size:13px;line-height:1.4;color:#6b6b6b}.sn-m small b{display:inline-flex;align-items:center;gap:6px;font-weight:400}.sn-m small b::after{content:"";width:8px;height:8px;border-radius:50%;background:var(--r)}.sn-m strong{display:block;margin-top:2px;font-size:17px;line-height:1.35;font-weight:600;letter-spacing:-.01em}.sn-m em{display:block;margin-top:2px;font-style:normal;font-size:13.5px;line-height:1.4;color:#6b6b6b;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sn-b{position:absolute;left:28px;padding:12px 18px;border-radius:20px 20px 20px 6px;background:#fff;font-size:15.5px;line-height:1.45;font-weight:500;white-space:nowrap}.sn-b.a{top:34px;color:#4a4346}.sn-b.b{top:105px;left:auto;right:28px;border-radius:20px 20px 6px 20px;color:#2c2829}.sn-b.z{top:176px;background:var(--ink);color:#fff;box-shadow:0 12px 26px rgba(120,30,40,.2)}
.sn-p{position:absolute;top:-40px;left:calc(50% - 138px);width:132px;transform:rotate(5deg);transform-origin:50% -10px}.sn-p.z{left:auto;right:calc(50% - 138px);transform:rotate(-5deg)}.sn-p s{display:block;width:16px;height:106px;margin:0 auto -9px;background:var(--ink)}.sn-p.z s{background:#fff}
.sn-p div{position:relative;height:168px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;border-radius:18px;background:#fff;box-shadow:0 14px 26px rgba(90,6,16,.25)}.sn-p.z div{background:#FFD0D5}.sn-p div::before{content:"";position:absolute;top:11px;width:32px;height:7px;border-radius:4px;background:#C71C2B}
.sn-p div svg{width:62px;height:62px;margin-top:12px}.sn-p .sl{fill:var(--r)}.sn-p .ck{fill:none;stroke:#fff;stroke-width:9.5;stroke-linecap:round;stroke-linejoin:round}.sn-p b{font-size:15px;line-height:1.3;font-weight:600}.sn-p em{margin:16px 8px 0 0;font:600 62px/1 "CircularXX TT",Figtree,"Noto Sans",sans-serif;letter-spacing:-.04em;color:#D9202E}
/* smaller pictures: smaller passes, so they keep clear of the edges */
@container (max-width:360px){.sn-p{scale:.86}.sn .sn-p s{height:142px}}@container (max-width:310px){.sn-p{scale:.76;left:calc(50% - 128px)}.sn-p.z{right:calc(50% - 128px)}.sn .sn-p s{height:158px}}
/* each picture acts out its tip: the email drops in, the questions get typed, the friend's pass joins yours.
   .wt = not seen yet, .go = first time, .re = again (clears first, so everything starts --o later). The script plays them one at a time */
.sn-t{position:absolute;left:28px;top:176px;display:flex;align-items:center;gap:6px;height:46px;padding:0 18px;border-radius:20px 20px 20px 6px;background:var(--ink);transform-origin:0 100%;opacity:0}.sn-t i{width:7px;height:7px;border-radius:50%;background:#fff}
.sn-b{transform-origin:0 100%}.sn-b.b{transform-origin:100% 100%}.sn-b.a{--w:0s}.sn-b.b{--w:.55s}.sn-b.z{--w:2.25s}
.wt :is(.sn-m,.sn-b){opacity:0}.wt .sn-p.z{translate:0 -300px}.go{--o:0s}.re{--o:.5s}
.go .sn-m{animation:sn-drop .65s cubic-bezier(.2,.9,.3,1.12) both}.re .sn-m{animation:sn-off .35s ease-in forwards,sn-drop .65s var(--o) cubic-bezier(.2,.9,.3,1.12) forwards}
:is(.go,.re) .sn-r{animation:sn-push .8s calc(var(--o) + .12s) ease-out}:is(.go,.re) .sn-m small b::after{animation:sn-ping 1.1s calc(var(--o) + .65s) ease-out 2}:is(.go,.re) .sn-m .c svg{animation:sn-ring .7s calc(var(--o) + .6s) ease-in-out}
.go .sn-b{animation:sn-pop .4s var(--w) cubic-bezier(.2,.9,.3,1.2) both}.re .sn-b{animation:sn-off .3s ease-in forwards,sn-pop .4s calc(var(--o) + var(--w)) cubic-bezier(.2,.9,.3,1.2) forwards}
:is(.go,.re) .sn-t{animation:sn-type 1.15s calc(var(--o) + 1.15s) ease-out}:is(.go,.re) .sn-t i{animation:sn-dot .36s calc(var(--o) + 1.25s) ease-in-out 3 alternate}.sn .sn-t i+i{animation-delay:calc(var(--o,0s) + 1.37s)}.sn .sn-t i+i+i{animation-delay:calc(var(--o,0s) + 1.49s)}
:is(.go,.re) .sn-p{animation:sn-nudge 2.2s calc(var(--o) + .35s) ease-in-out}.go .sn-p .ck{stroke-dasharray:1 2;animation:draw .4s .1s ease-out both}
.go .sn-p.z{animation:sn-fall .7s cubic-bezier(.3,1.2,.5,1) both,sn-swing 2.4s ease-out}.re .sn-p.z{animation:sn-lift .4s ease-in forwards,sn-fall .7s var(--o) cubic-bezier(.3,1.2,.5,1) forwards,sn-swing 2.4s var(--o) ease-out}
@keyframes sn-drop{from{opacity:0;transform:translateY(-84px) scale(.96)}to{opacity:1;transform:none}}@keyframes sn-off{to{opacity:0;transform:translateY(8px) scale(.97)}}@keyframes sn-push{35%{translate:0 9px}}
@keyframes sn-ping{from{box-shadow:0 0 0 0 rgba(238,44,60,.5)}to{box-shadow:0 0 0 9px rgba(238,44,60,0)}}@keyframes sn-ring{25%{transform:rotate(-11deg)}55%{transform:rotate(9deg)}80%{transform:rotate(-4deg)}}
@keyframes sn-pop{from{opacity:0;transform:translateY(12px) scale(.86)}to{opacity:1;transform:none}}@keyframes sn-type{0%{opacity:0;transform:scale(.6)}14%,90%{opacity:1;transform:none}100%{opacity:0;transform:none}}@keyframes sn-dot{to{transform:translateY(-5px);opacity:.55}}
@keyframes sn-lift{to{translate:0 -300px}}@keyframes sn-fall{from{translate:0 -300px}to{translate:0 0}}@keyframes sn-nudge{22%{transform:rotate(1.5deg)}48%{transform:rotate(7.5deg)}74%{transform:rotate(4deg)}}@keyframes sn-swing{0%{transform:rotate(-16deg)}32%{transform:rotate(2deg)}58%{transform:rotate(-9deg)}80%{transform:rotate(-3.5deg)}}
@media(prefers-reduced-motion:reduce){.sn *,.wp,.wp *{animation:none!important}}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
@media(prefers-reduced-motion:no-preference){.ok{animation:pop .6s cubic-bezier(.2,1.4,.4,1) both}.ok .ck{stroke-dasharray:1 2;animation:draw .4s .35s ease-out both}.tkw{animation:rise .6s .1s cubic-bezier(.2,.8,.2,1) both}@keyframes pop{from{transform:scale(.4) rotate(-45deg);opacity:0}}@keyframes draw{from{stroke-dashoffset:1;stroke-opacity:0}10%{stroke-opacity:1}to{stroke-dashoffset:0}}@keyframes rise{from{opacity:0;transform:translateY(22px)}}}
@media(max-width:1240px){.ty .wrap{padding:0 40px}}
@media(max-width:1399px){.wa .g{grid-template-columns:minmax(0,1fr) 310px 184px;gap:36px}}
@media(max-width:1099px){.wa .g{grid-template-columns:minmax(0,1fr) 310px;gap:40px;min-height:604px}.wa h2{font-size:36px}.qr{display:none}}
@media(max-width:767px){.ty .wrap{padding:0 16px}.ty h2{font-size:29px}.hd-ok{min-height:40px}
.hero h1{font-size:clamp(62px,19vw,78px)}.sub{font-size:16px}.fx dd{font-size:15.5px}
.wa .g{display:block;min-height:0}.wa .tx{padding:52px 0 40px}.wa h2{font-size:29px}.wa .lead{font-size:15px}.wa ul{margin-top:22px}.wa li{font-size:15px}.wa .btn{width:100%;margin-top:28px}.wp{width:min(310px,100%);height:408px;margin:0 auto}
.pre{padding:52px 0 56px}.pre ul{grid-template-columns:1fr;gap:34px;margin-top:24px}.pre h3{font-size:19px}.pre li p{font-size:15px}.pre .btn{width:100%;height:48px}.sn{height:252px;margin-bottom:18px;border-radius:20px}.sn-m{top:70px;left:18px;right:18px;padding:0 16px}.sn-r{left:30px;right:30px}.sn-r.z{top:202px}.sn-b{left:20px;font-size:15px}.sn-b.a{top:28px}.sn-b.b{top:97px;right:20px}.sn-b.z{top:166px}.sn-p s{height:96px}.sn-t{left:20px;top:166px}}
@media(min-width:768px) and (max-width:1099px){.pre ul{grid-template-columns:1fr;gap:24px}.pre li{display:grid;grid-template-columns:minmax(0,348px) minmax(0,1fr);gap:36px;align-items:center}.sn{margin:0}}
footer{padding-bottom:32px!important}
'''.replace('NUMS',nums)
JS=r'''(function(){var EV=Date.parse("'''+EVENT+r'''"),H=36e5,c=document.querySelector('.cd'),lab=c.querySelector('p'),sr=document.getElementById('cd-sr'),tm;
var ist=function(t){return Math.floor((t+5.5*H)/864e5)},demo=/[?&]view=countdown/.test(location.search);
/* review only: once the event has passed, ?view=countdown runs the timer to 7:30 PM IST three days from now */
function target(){var n=Date.now();return demo&&EV-n<=0?(ist(n)+3)*864e5+14*H:EV}
var F={};[].slice.call(c.querySelectorAll('.cd-u')).forEach(function(x){F[x.dataset.u]=x.querySelector('b')});
function put(u,v){var s=(v<10?'0':'')+v;if(F[u].textContent!==s)F[u].textContent=s}
function say(el,t){if(el.textContent!==t)el.textContent=t}
function tick(){var left=target()-Date.now(),l=Math.max(0,Math.floor(left/1000)),d=Math.floor(l/86400),h=Math.floor(l/3600)%24,s=left>0?'on':left>-H?'live':'over';c.dataset.s=s;
 if(s==='live'){say(lab,"We're live now. Open the Zoom link in your email to join.");say(sr,'');return}
 if(s==='over'){say(lab,'This session has ended.');say(sr,'');clearInterval(tm);return}
 put('d',d);put('h',h);put('m',Math.floor(l/60)%60);put('s',l%60);say(sr,d+' days '+h+' hours')}
tick();tm=setInterval(tick,1000);
/* the phone and the pictures under "Before the session": each plays when it is first half in view. Then they take turns, so only one moves at a time, a few more times each (M), and rest. Coming back to them starts the turns again.
   D = how long each needs; the phone's includes time to read the messages */
(function(){if(!window.IntersectionObserver||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var S=[].slice.call(document.querySelectorAll('.wp,.sn')),D=[11500,2400,3400,3000],M=[3,4,4,4],n=[0,0,0,0],on=[0,0,0,0],cur=-1,t=0,q=0,end=0;
function fit(s){var l=s.querySelector('.wp-l');if(!l)return;var R=function(e){return e.getBoundingClientRect()},v=R(s).bottom-R(s.querySelector('.wp-h')).bottom,b=function(c){return Math.max(0,Math.round(R(l.querySelector(c)).bottom-R(l).top+14-v))+'px'};s.style.setProperty('--s2',b('.m2'));s.style.setProperty('--s3',b('.m3'))}
function turn(){t=0;q=0;for(var i=1;i<=S.length;i++){var k=(cur+i)%S.length,s=S[k];if(on[k]&&n[k]&&n[k]<M[k]){cur=k;n[k]++;fit(s);s.classList.remove('go','re');void s.offsetWidth;s.classList.add('re');t=setTimeout(turn,D[k]+(on.reduce(function(a,b){return a+b})>1?1100:3000));return}}}
function first(k){var w=350*q++;n[k]=1;fit(S[k]);setTimeout(function(){S[k].classList.remove('wt');S[k].classList.add('go')},w);end=Math.max(end,Date.now()+w+D[k]+1200);clearTimeout(t);t=setTimeout(turn,end-Date.now())}
var io=new IntersectionObserver(function(l){l.forEach(function(e){var k=S.indexOf(e.target);on[k]=e.isIntersecting?1:0;if(!on[k]){if(n[k])n[k]=1}else if(!n[k])first(k);else if(!t)t=setTimeout(turn,1500)})},{threshold:.5});
S.forEach(function(x){x.classList.add('wt');io.observe(x)})})();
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
SP={};x=open('preview/speakers/build-speakers.py').read();exec(x[:x.index('# ---------- the page versions')],SP)  # FRAME (blank picture frame), FACE (one blank headshot), SPK (names)
NAME,ROLE='Dr. Meera Krishnan','Head of Scholarships &amp; Admissions, upGrad Abroad'
IMG=f'<img class="sp" src="assets/img/speaker-cutout.webp" width="640" height="897" alt="{NAME}">'
WHO=f'<div class="who"><small>Your speaker</small><b>{NAME}</b><span>{ROLE}</span></div>'
STROKE=lambda c,o:f'<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M3 14C70 5 180 3 297 10" fill="none" stroke="{c}" stroke-opacity="{o}" stroke-width="5" stroke-linecap="round"/></svg>'
TXT=lambda s:f'<div class="txt"><span class="ok">{SEAL}</span><h1><span class="k">Thanks for registering.</span> <em>You’re in!{s}</em></h1>\n<p class="sub">Your seat for <b>Exclusive Scholarship Opportunities to Study Abroad</b> is confirmed.</p>\n<p class="zl">{sv(MAIL,1.9)}<span class="zt"><span>The Zoom link is on its way</span> <span>to your registered email.</span></span></p></div>'
HEAD='<p class="eb">Free expert talk · Live on Zoom</p><h2>Exclusive Scholarship Opportunities to Study Abroad</h2>'
FX='<dl class="fx"><div><dt>Date</dt><dd>Mon, 7 Dec</dd></div><div><dt>Time</dt><dd>7:30 PM IST</dd></div><div><dt>Seat</dt><dd class="y">Confirmed</dd></div><div><dt>Ticket</dt><dd>Free pass</dd></div></dl>'
CD=f'<div class="cd" data-s="on"><p>Event starts in</p><span class="sr" id="cd-sr"></span><div class="cd-b" aria-hidden="true">{cell("d","Days")}{cell("h","Hours")}{cell("m","Mins")}{cell("s","Secs")}</div></div>'
C_CSS='''
/* version C: centred headline on a red band, one wide ticket across its edge */
.hero .g{display:flex;flex-direction:column;align-items:center;padding:clamp(22px,4.2vh,34px) 0 clamp(48px,7.5vh,68px)}
.txt{position:relative;z-index:1;text-align:center;color:#fff}.ok{margin:0 auto;--sl:#fff;--ck:#D9202E}
.hero h1{margin-top:18px;font-size:clamp(80px,10.4vh,92px)}.hero h1 em{margin:0 auto;color:#fff}.sub{max-width:640px;margin-left:auto!important;margin-right:auto!important;color:#fff}.sub b{color:#fff}.zl{justify-content:center;color:#fff}.zl svg{color:#fff}@media(min-width:768px){.zt{width:auto}}
.wide{--x:79px;--w:290px;--e:0px;--up:92px;position:relative;z-index:0;width:100%;margin-top:52px}
.band{position:absolute;z-index:-1;left:-100vw;right:-100vw;top:-640px;height:calc(640px + var(--x));background:linear-gradient(to top,#CF1D2C,#DF2433 440px)}
.hd{position:absolute;z-index:1;top:34px;width:128px;height:128px;background-image:radial-gradient(rgba(255,255,255,.5) 2px,transparent 2.5px);background-size:16px 16px}.hd.l{left:0}.hd.r{right:0}
.tk{--s:calc(100% - 330px);display:grid;grid-template-columns:var(--w) minmax(0,1fr) 330px;min-height:248px}
.ph{background:linear-gradient(#FFD6DA,#FFBCC3)}
.pop{position:absolute;left:0;bottom:var(--e);width:var(--w);height:calc(100% - var(--e) + var(--up));overflow:hidden;border-radius:0 0 0 22px}.pop .sp{top:-52px;height:500px}.pop::after{content:"";position:absolute;inset:48% 0 0;background:linear-gradient(rgba(20,20,20,0),rgba(20,20,20,.9) 60%,#141414)}
.who{position:absolute;left:24px;bottom:calc(var(--e) + 20px);width:calc(var(--w) - 40px);color:#fff}.who small,.who span{color:#dcdcdc}
.mid{display:flex;flex-direction:column;justify-content:space-between;gap:20px;padding:32px 32px 30px}.tk h2{font-size:26px}.fx{display:flex;justify-content:space-between;gap:12px;padding-top:22px!important;border-top:1px solid #ece6df}
.end{display:flex;flex-direction:column;justify-content:center;padding:24px 30px 24px 40px;border-left:2px dashed #dcd5cd;margin-left:-1px}
@media(min-width:1040px) and (max-width:1240px){.cd-u+.cd-u{margin-left:11px;padding-left:11px}}
@media(max-width:1240px){.wide{--w:262px}.tk{--s:calc(100% - 304px);grid-template-columns:var(--w) minmax(0,1fr) 304px}.end{padding:24px 26px 24px 32px}.mid{padding:30px 26px 28px}.tk h2{font-size:23px}.fx dd{font-size:15px}}
@media(max-width:1130px){.wide{--w:244px}.tk{--s:calc(100% - 290px);grid-template-columns:var(--w) minmax(0,1fr) 290px}.end{padding:24px 22px 24px 24px}.mid{padding:28px 22px 26px}.fx dd{font-size:14.5px}.tk h2{font-size:22px}}
@media(max-width:1039px){.hd{display:none}.wide{--e:120px;margin-top:88px}.tk{--s:calc(100% - 120px);grid-template-columns:var(--w) minmax(0,1fr);grid-template-rows:auto 120px;-webkit-mask-image:radial-gradient(circle 11px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 11px at 100% var(--s),#0000 97%,#000);mask-image:radial-gradient(circle 11px at 0 var(--s),#0000 97%,#000),radial-gradient(circle 11px at 100% var(--s),#0000 97%,#000)}.ph,.mid{min-height:250px}.pop{border-radius:0}
.end{grid-column:1/-1;padding:0 30px;border-left:0;border-top:2px dashed #dcd5cd;margin:-1px 0 0}.end .cd{display:flex;align-items:center;justify-content:space-between}.end .cd-b{margin:0}}
@media(max-width:767px){.hero .g{padding:24px 0 28px}.ok{width:62px;height:62px}.hero h1{font-size:clamp(62px,19vw,78px)}
.wide{--x:139px;--w:100%;--e:0px;margin-top:62px}.tk{--s:calc(100% - 136px);display:block;border-radius:20px}.ph{height:226px;min-height:0}.pop{top:-44px;bottom:auto;height:270px}.pop .sp{top:-50px;height:440px}.who{left:20px;right:20px;bottom:auto;top:146px;width:auto}.who span{font-size:clamp(11.5px,3.4vw,13px)}
.mid{display:block;min-height:0;padding:20px}.tk h2{font-size:clamp(18px,5.4vw,21px)}.fx{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px!important;padding-top:16px!important}.end{height:136px;padding:0 20px}.end .cd{display:block}.end .cd-b{margin-top:12px}}
'''
C=f'''{TXT(STROKE("#fff",".45"))}<i class="hd l"></i><i class="hd r"></i>
<div class="wide"><i class="band"></i><div class="tkw"><div class="tk nx"><div class="ph"></div><div class="mid"><div>{HEAD}</div>{FX}</div><div class="end">{CD}</div></div><div class="pop">{IMG}</div>{WHO}</div></div>'''
E_CSS='''
/* version E: the speaker as a conference badge in the middle, message and ticket either side */
.hero .g{display:grid;grid-template-columns:minmax(0,1fr) 344px minmax(0,1fr);grid-template-rows:1fr auto 1fr;grid-template-areas:". bad ." "txt bad tic" ". bad .";column-gap:40px;min-height:clamp(650px,calc(100svh - 69px),720px)}
.txt{grid-area:txt;align-self:center;position:relative;z-index:1}.hero h1{font-size:clamp(80px,6.1vw,88px)}.stage{display:contents}
.blk{position:absolute}.b1{left:calc(50% - 186px);width:372px;top:0;height:68%;background:var(--r)}.b2{left:calc(50% + 120px);width:300px;bottom:0;height:47%;background:#FFC9CE}.b3{left:calc(50% + 420px);right:-100vw;bottom:0;height:34%;background:var(--ink)}
.dots{position:absolute;right:0;top:44px;width:128px;height:112px;background-image:radial-gradient(var(--r) 2px,transparent 2.5px);background-size:16px 16px}
.lan{will-change:transform;grid-area:bad;position:relative;z-index:3;display:flow-root;align-self:start;width:344px;transform:rotate(-2deg);transform-origin:50% -60px}
/* lanyard drawing: 72 x 206, lined up so the clip meets the middle of the slot */
.hw{position:absolute;left:50%;top:-70px;z-index:2;width:72px;height:206px;margin-left:-36px;pointer-events:none;overflow:visible}
.badge{position:relative;margin-top:104px;perspective:1300px;--t:6.500px;--cr:32px;--h:0;--mx:50%;--my:30%;--fx:50%}
.flip{position:relative;transform-style:preserve-3d;will-change:transform}/* thickness: six thin steps drawn behind the visible face; the script turns the angle into how much edge you see */
.face{--kx:.26;--ky:.46;position:relative;overflow:hidden;border-radius:var(--cr);background:#fff;-webkit-backface-visibility:hidden;backface-visibility:hidden;box-shadow:calc(var(--kx)*var(--t)*0.167) calc(var(--ky)*var(--t)*0.167) 0 #F3EBE6,calc(var(--kx)*var(--t)*0.333) calc(var(--ky)*var(--t)*0.333) 0 #E0D0C9,calc(var(--kx)*var(--t)*0.500) calc(var(--ky)*var(--t)*0.500) 0 #CDB8AF,calc(var(--kx)*var(--t)*0.667) calc(var(--ky)*var(--t)*0.667) 0 #BFA79E,calc(var(--kx)*var(--t)*0.833) calc(var(--ky)*var(--t)*0.833) 0 #B99F96,calc(var(--kx)*var(--t)*1.000) calc(var(--ky)*var(--t)*1.000) 0 #C4AEA5,0 12px 14px rgba(58,20,16,.1),0 26px 46px rgba(58,20,16,.2)}
/* rounded rim: light catches the top left, falls off at the bottom right */
.face::after{content:"";position:absolute;inset:0;z-index:4;pointer-events:none;border-radius:inherit;box-shadow:inset 1.500px 1.500px 1px rgba(255,255,255,.95),inset -1.500px -2px 2px rgba(122,66,58,.2),inset 0 0 0 .5px rgba(122,66,58,.12)}
.ft{padding:44px 14px 14px}
.face::before{content:"";position:absolute;z-index:1;left:50%;top:16px;width:56px;height:12px;margin-left:-28px;border-radius:6px;background:linear-gradient(#D9C8C1 3.500px,#A51B28 4px,#CE2634);box-shadow:inset 0 0 0 .5px rgba(90,30,30,.3),0 1px 0 #fff}
/* the shine: upGrad coral, pink, cream and the soft lilac from the input focus gradient. It slides with the pointer */
/* the side facing away is switched off by the script as well: Safari on iPhones shows parts of it mirrored otherwise */
.bk,.flip.bks .ft{visibility:hidden}.flip.bks .bk{visibility:visible}
.foil,.glare{position:absolute;inset:0;pointer-events:none}.foil{background:linear-gradient(118deg,#FFA9B2 0%,#FFD3CC 14%,#FFF6EC 27%,#FFDCE1 39%,#FFB7C0 50%,#FFE3D3 62%,#FFFDFA 73%,#EFE1F6 85%,#FFA9B2 100%) var(--fx) 50%/260% 100%;opacity:var(--h)}
.glare{z-index:2;opacity:var(--h);background:linear-gradient(118deg,transparent 41%,rgba(255,236,232,.2) 47%,rgba(255,255,255,.3) 50%,rgba(255,226,212,.2) 53%,transparent 59%) var(--fx) 50%/260% 100%}
.pic::before{content:"";position:absolute;inset:0;opacity:var(--h);background:radial-gradient(circle at var(--mx) var(--my),rgba(255,255,255,.95),rgba(255,240,232,.5) 26%,transparent 56%),linear-gradient(118deg,#FFA9B2 20%,#FFD9CC 34%,#FFF3EA 43%,#FFFFFF 50%,#F3E6F8 57%,#FFC2CA 68%,#FFA9B2 82%) var(--fx) 50%/260% 100%}
.bk .glare{z-index:0;opacity:calc(var(--h)*.8);background:radial-gradient(circle at var(--mx) var(--my),rgba(255,255,255,.8),rgba(255,240,232,.4) 26%,transparent 56%)}
.ft .who{position:relative;z-index:3;margin-top:-1px;overflow:hidden}.ft .who::before{content:"";position:absolute;inset:0;opacity:var(--h);background:radial-gradient(130% 150% at var(--mx) 125%,rgba(238,44,60,.62),rgba(238,44,60,.2) 42%,transparent 72%)}.ft .who>*{position:relative}
.turn{position:absolute;inset:0;z-index:4;border:0;border-radius:var(--cr);background:none;cursor:pointer;touch-action:pan-y;-webkit-tap-highlight-color:transparent}.turn:focus-visible{outline:2px solid var(--ink);outline-offset:4px;box-shadow:0 0 0 4px #fff}
.ti{position:absolute;z-index:3;right:26px;top:56px;display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:#fff;color:var(--ink);transition:background-color .2s,color .2s}.ti svg{width:17px;height:17px}.turn:hover~.flip .ti,.turn:focus-visible~.flip .ti{background:var(--r);color:#fff}
.bk{position:absolute;inset:0;display:flex;flex-direction:column;padding:50px 26px 22px;transform:rotateY(180deg);color:var(--ink);text-align:left}.bk .foil{opacity:1}.bk>:not(i){position:relative;z-index:1}
.by{display:flex;align-items:center;gap:12px}.av{flex:none;position:relative;width:52px;height:52px;border-radius:50%;overflow:hidden;background:#FFBCC3;box-shadow:0 0 0 2px #fff}.av img{position:absolute;left:50%;top:-10px;height:138px;width:auto;max-width:none;transform:translateX(-50%)}
.by b{display:block;font:600 17px/1.25 "CircularXX TT",Figtree,"Noto Sans",sans-serif;letter-spacing:-.02em}.by span{display:block;margin-top:2px;font-size:12.5px;line-height:1.35;color:#4d4446}
.bk h3{margin-top:26px!important;font:600 18px/1.3 "CircularXX TT",Figtree,"Noto Sans",sans-serif;letter-spacing:-.02em}.bk ul{margin-top:10px!important}.bk li{padding:15px 0;font-size:15.5px;line-height:1.35;border-top:1px solid rgba(110,40,48,.16)}.bk li:first-child{border-top:0}
.bt{display:flex;align-items:center;justify-content:space-between;margin-top:auto}.bt img{height:19px;width:auto}.bt .ti{position:static;background:var(--ink);color:#fff}
.pic{position:relative;height:350px;overflow:hidden;border-radius:18px 18px 0 0;background:linear-gradient(#FFD6DA,#FFBCC3)}.pic::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 1.500px 3px rgba(110,30,34,.22);background:linear-gradient(118deg,rgba(255,255,255,.2),rgba(255,255,255,.05) 26%,transparent 26.500%)}.pic .sp{top:-50px;height:610px}
.who{padding:16px 16px 18px;border-radius:0 0 18px 18px;background:var(--ink);color:#fff;text-align:center}.who small{color:#FF8A95}.who span{color:#c4c4c4}
.tkw{grid-area:tic;z-index:2;align-self:center;justify-self:end;width:100%;max-width:372px}.tk{--s:calc(100% - 136px)}.up{padding:26px 26px 24px}.tk h2{font-size:21px}.fx{display:grid;grid-template-columns:1fr 1fr;gap:14px 20px;margin-top:18px!important}
.lo{display:flex;flex-direction:column;justify-content:center;height:136px;padding:0 26px;border-top:2px dashed #dcd5cd}.lo .cd p{font-size:13px}.lo .cd-b{margin-top:12px}
/* the ticket sits level with the message, then drops by --d so its foot meets the foot of the name panel on the badge */
@media(min-width:1050px){.tkw{align-self:stretch;top:var(--d,32px)}.tk{--s:calc(100% - 150px);display:flex;flex-direction:column;height:100%;min-height:420px}.up{flex:1;display:flex;flex-direction:column;padding-top:30px;padding-bottom:26px}.fx{margin-top:auto!important}.lo{height:150px}
.lan{align-self:center;transform-origin:50% -164px}.badge{margin-top:0}.hw{top:-174px}}
@media(min-width:1050px) and (max-height:800px){.dots{top:36px;height:96px}}
@media(min-width:1050px) and (max-height:750px){.dots{top:36px;height:80px}}
@media(min-width:1050px) and (max-width:1400px){.lan{margin-left:-18px}.tkw{--d:28px}}
@media(min-width:1050px) and (max-width:1179px){.tkw{--d:22px}}
@media(max-width:1300px){.hero .g{column-gap:28px;grid-template-columns:minmax(0,1fr) 330px minmax(0,1fr)}.lan{width:330px}.tkw{max-width:342px}.tk h2{font-size:20px}.up,.lo{padding-left:22px;padding-right:22px}.b3{left:calc(50% + 380px);height:31%}.b2{width:260px}}
@media(max-width:1179px){.hero .g{column-gap:36px;grid-template-columns:minmax(0,1fr) 296px minmax(0,1fr)}.lan{width:296px}.pic{height:320px}.pic .sp{height:560px}.bk{padding:46px 20px 18px}.bk h3{margin-top:22px!important}.bk li{padding:13px 0;font-size:14px}.hero h1{font-size:74px}.sub{font-size:16px}.tk h2{font-size:clamp(17.5px,1.72vw,20px)}.up,.lo{padding-left:20px;padding-right:20px}.fx{gap:14px}.fx dd{font-size:15px}.b1{left:calc(50% - 170px);width:340px}.b2{width:220px}.b3{left:calc(50% + 340px)}}
@media(max-width:1049px){.hero .g{display:block;min-height:0;padding:28px 0 0}.txt{max-width:560px;margin:0 auto;text-align:center}.sub{max-width:440px;margin-left:auto!important;margin-right:auto!important;text-wrap:balance}.ok,.hero h1 em{margin-left:auto;margin-right:auto}.ok{width:60px;height:60px}.hero h1{margin-top:14px;font-size:78px}.sub{font-size:17px}.tk h2{font-size:20px}
.stage{position:relative;display:flex;align-items:center;justify-content:center;gap:40px;overflow:hidden;margin:32px -40px 0;padding:0 40px 60px}.lan{flex:none;width:310px}.pic{height:300px}.pic .sp{height:530px;top:-44px}.tkw{flex:0 1 372px;max-width:372px;margin-top:104px;top:20px}.dots{right:40px;top:30px}
.b1{left:0;width:calc(50% - 8px);height:62%}.b2{left:calc(50% - 40px);width:300px;height:44%}.b3{left:calc(50% + 260px);height:28%}}
/* phones: a compact message, then the whole badge in the first screen (its picture gives way on short screens).
   Small colour blocks and the dots sit around the card, the same ones as on the webinar page */
@media(max-width:767px){.hero .g{padding:18px 0 0}
.txt{max-width:none}.ok{width:48px;height:48px;margin:0 auto 7px}.hero h1{margin:0;font-size:clamp(53px,15.4vw,64px)}.txt .sub{display:none}/* the ticket says it */
.zl{display:block;margin-top:12px!important;font-size:17px;text-align:center}.zl svg{display:inline-block;width:22px;height:22px;margin:0 7px 0 0;vertical-align:-5px}.zt{display:inline;width:auto}.zt span:last-child{display:block}
.stage{display:block;margin:14px -16px 0;padding:0 16px 40px}
.dots{left:16px;right:auto;top:16px;width:98px;height:84px;background-image:radial-gradient(var(--r) 1.7px,transparent 2.2px);background-size:14px 14px}.b1{left:auto;right:0;width:59%;top:0;height:216px}.b2{left:0;width:31%;top:206px;bottom:auto;height:226px}.b3{left:auto;right:0;width:36%;bottom:0;height:210px}
.lan{width:256px;margin:0 auto}.hw{top:-91px;width:57.600px;height:164.800px;margin-left:-28.800px}.badge{margin-top:48px;--t:5px;--cr:28px}.ft{padding:36px 12px 12px}.pic{border-radius:16px 16px 0 0;height:clamp(122px,calc(100svh - 504px),232px)}.pic .sp{top:-34px;height:390px}.who{padding:12px 14px 14px;border-radius:0 0 16px 16px}.who b{font-size:18px}
.face::before{top:13px;width:46px;height:10px;margin-left:-23px}.ti{right:20px;top:44px;width:32px;height:32px}
.bk{padding:36px 18px 14px}.av{width:42px;height:42px}.av img{height:112px;top:-8px}.by{gap:10px}.by b{font-size:15.5px}.by span{font-size:11.5px}.bk h3{margin-top:14px!important;font-size:15.5px}.bk ul{margin-top:4px!important}.bk li{padding:clamp(5px,calc(5svh - 27px),10px) 0;font-size:13.5px;line-height:1.3}.bt img{height:16px}
.tkw{max-width:none;margin-top:24px;top:0}.tk{border-radius:20px}.up{padding:22px 20px 20px}.lo{padding:0 20px}.tk h2{font-size:clamp(18px,5.4vw,21px)}.fx{grid-template-columns:repeat(3,auto);justify-content:space-between;gap:12px}.fx div:nth-child(4){display:none}.lo{height:122px}.tk{--s:calc(100% - 122px)}}
@media(max-width:767px) and (max-height:624px){.hero .g{padding-top:14px}.ok{display:none}.zl{margin-top:9px!important}.stage{margin-top:10px}.badge:not(.wd){margin-top:42px}.lan:not(:has(.wd)) .hw{top:-97px}.pic{height:clamp(122px,calc(100svh - 430px),232px)}}@media(max-width:767px) and (max-height:661px){.badge:not(.wd) .by{display:none}.badge:not(.wd) .bk h3{margin-top:4px!important}}
'''
# the wide badge, for two or three speakers. One group picture (the same file as on the webinar page), a name under each person
M_CSS=SP['FRAME_CSS']+'''.pic .pframe{background:#FFF1F2;border-color:#C98E94;border-radius:inherit}.pframe small,.pframe p>span{font-size:14px}.pframe b{font-size:28px}
/* two or three speakers: a wide badge, and the ticket as a strip under it */
.lan:has(.wd){transform:rotate(-1deg)}.whs{padding:13px 0 16px!important;text-align:center}.whs small{color:#FF8A95}.whs ul{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));margin-top:7px!important}.whs li{padding:0 14px}.whs li+li{border-left:1px solid rgba(255,255,255,.16)}
.whs b{margin-top:0;font-size:18px;overflow-wrap:anywhere}.whs li span{margin-top:3px}
.wd .pic .gp{position:absolute;left:0;top:0;display:block;width:100%;height:auto}/* top of the picture shows, the rest is cut by the name panel */
.wp-k>.nof{display:grid;place-items:center;color:#B0636B}.wp-k>.nof svg{width:26px;height:26px}
.wd .bk{padding:46px 30px 20px}.wd .two{display:grid;align-items:start;grid-template-columns:minmax(0,1fr) minmax(0,1.24fr);gap:34px}.wd .bys{display:grid;gap:14px;align-content:start}.wd .bk h3{margin-top:0!important}.wd .bk ul{margin-top:4px!important}.wd .bk li{padding:11px 0;font-size:15px}.wd .av>*{position:static;display:block;width:100%;height:100%;transform:none;object-fit:cover}.wd .av{width:46px;height:46px}
@media(min-width:768px){.tk.ny{--s:calc(100% - 254px);display:grid;grid-template-columns:minmax(0,1fr) 254px;height:auto;min-height:0;-webkit-mask:radial-gradient(circle 11px at var(--s) 0,#0000 97%,#000),radial-gradient(circle 11px at var(--s) 100%,#0000 97%,#000);mask:radial-gradient(circle 11px at var(--s) 0,#0000 97%,#000),radial-gradient(circle 11px at var(--s) 100%,#0000 97%,#000)}
.up{display:block;padding:20px 24px 20px 26px}.lo{height:auto;padding:0 22px;border-top:0;border-left:2px dashed #dcd5cd}.tk h2{margin-top:7px;font-size:18px;text-wrap:pretty}.fx{grid-template-columns:repeat(4,auto);justify-content:space-between;gap:12px;margin-top:14px!important}.fx dd{font-size:15px}.lo .cd-b{margin-top:10px}.cd-u+.cd-u{margin-left:11px;padding-left:11px}.cd-u b{font-size:25px}
.lan,.tkw{width:100%;max-width:680px}.m2 .lan{max-width:600px}}
@media(min-width:768px){.wd .bk{padding:54px 34px 22px}.wd .bys{gap:18px}.wd .bk h3{font-size:19px}.wd .bk li{padding:clamp(9px,calc(2.4svh - 7px),14px) 0;font-size:16px}}
@media(min-width:1050px) and (max-width:1239px){.tk.ny{--s:calc(100% - 204px);grid-template-columns:minmax(0,1fr) 204px}.up{padding-left:20px;padding-right:18px}.tk .eb{letter-spacing:.06em;white-space:nowrap}.tk h2{font-size:17px}.fx div:nth-child(4){display:none}.lo{padding:0 16px}.cd-u+.cd-u{margin-left:8px;padding-left:8px}.cd-u b{font-size:21px}.wd .bk{padding-left:24px;padding-right:24px}.wd .two{gap:22px}.wd .bk li{font-size:15px}}
@media(min-width:1050px){.hero .g{grid-template-columns:minmax(0,392px) minmax(0,1fr);grid-template-rows:auto;grid-template-areas:"txt stg";column-gap:clamp(34px,4.6vw,68px);min-height:clamp(650px,calc(100svh - 69px),740px)}
.stage{grid-area:stg;position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:76px 0 34px}.lan{margin:0;align-self:auto;flex:none}.tkw{align-self:auto;justify-self:auto;top:0;margin-top:24px;flex:none}
.wd .pic{height:clamp(180px,calc(100svh - 518px),244px)}.wd .pic .gp{top:clamp(-30px,calc((100svh - 762px)*.45),0px)}
.b1{left:40%;right:-100vw;width:auto;height:57%}.b2{left:9%;width:58%;height:38%}.b3{left:67%;right:-100vw;height:43%}.dots{left:-34px;right:auto;top:52px}}
@media(max-width:1049px) and (min-width:768px){.stage{flex-direction:column;gap:0;padding-top:84px}.lan{margin:0;flex:none}.badge{margin-top:0}.hw{top:-174px}.wd .pic{height:236px}.tkw{flex:none;top:0;margin-top:26px}.b1{left:38%;right:0;width:auto;height:58%}.b2{left:0;width:66%;height:38%}.b3{left:66%;right:0;height:42%}.dots{display:block;left:40px;right:auto;top:24px}}
@media(max-width:767px){.lan{width:100%;max-width:440px}.badge{margin-top:56px;--cr:24px}.hw{top:-83px}.ft{padding:32px 9px 9px}.wd .pic{height:clamp(112px,calc(100svh - 502px),152px);border-radius:15px 15px 0 0}.ti{right:16px;top:39px;width:28px;height:28px}.ti svg{width:14px;height:14px}.wd .pic .gp{top:-8px}.pic .pframe p{padding-top:2px}.pic .pframe :is(small,p>span){font-size:12px}.pic .pframe b{margin-top:0;font-size:21px}.pic .pframe p>span{margin-top:3px;line-height:1.25}
.whs{padding:10px 0 12px!important;border-radius:0 0 15px 15px}.whs small{font-size:11px}.whs ul{margin-top:5px!important}.whs li{padding:0 7px}.whs b{font-size:14px;line-height:1.25}.whs li span{font-size:11.5px;line-height:1.3}
.wd .bk{padding:34px 20px 12px}.wd .bys{display:none}.wd .two{display:block}.wd .bk li{padding:6px 0;font-size:13.5px}.b1{height:200px}.b2{top:176px;height:190px}}
'''
RING='M36 141.500a8.500 8.500 0 0 1 8.500 8.500v40.500a8.500 8.500 0 0 1-17 0V150a8.500 8.500 0 0 1 8.500-8.500Z'
HW=f'''<svg class="hw" viewBox="0 0 72 206" aria-hidden="true"><defs>
<linearGradient id="lw-r"><stop stop-color="#08080a"/><stop offset=".07" stop-color="#1d1d20"/><stop offset=".3" stop-color="#3f3f45"/><stop offset=".46" stop-color="#29292d"/><stop offset=".72" stop-color="#17171a"/><stop offset=".92" stop-color="#242428"/><stop offset="1" stop-color="#060607"/></linearGradient>
<linearGradient id="lw-s" x2="0" y2="1"><stop stop-opacity="0"/><stop offset=".62" stop-opacity=".5"/><stop offset=".8" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-opacity=".7"/></linearGradient>
<pattern id="lw-w" width="5" height="3.200" patternUnits="userSpaceOnUse" patternTransform="translate(16)"><path d="M-.500 3.600 2.500.6 5.500 3.600" fill="none" stroke="#000" stroke-opacity=".6" stroke-width="1"/><path d="M-.500 2.500 2.500-.500 5.500 2.500" fill="none" stroke="#fff" stroke-opacity=".15" stroke-width=".8"/></pattern>
<linearGradient id="lw-m" gradientUnits="userSpaceOnUse" x1="26" y1="150" x2="46" y2="200"><stop stop-color="#d4d7da"/><stop offset=".45" stop-color="#b3b8bd"/><stop offset="1" stop-color="#cdd0d4"/></linearGradient>
<filter id="lw-f" x="-60%" y="-20%" width="220%" height="150%"><feGaussianBlur stdDeviation="2.400"/></filter></defs>
<path d="M19 0h40v157H19z" fill="#5a0009" opacity=".3" filter="url(#lw-f)"/><path d="{RING}" transform="translate(1.500 2.500)" fill="none" stroke="#4a0a12" stroke-opacity=".26" stroke-width="3" filter="url(#lw-f)"/>
<path d="{RING}" fill="none" stroke="#8d939a" stroke-width="3.500"/><path d="{RING}" fill="none" stroke="url(#lw-m)" stroke-width="2.900"/><path d="{RING}" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width=".8" transform="translate(-.500 -.400)"/>
<path d="M16 0h40v154.500a2.500 2.500 0 0 1-2.500 2.500h-35a2.500 2.500 0 0 1-2.500-2.500z" fill="url(#lw-r)"/><path d="M16 0h40v154.500a2.500 2.500 0 0 1-2.500 2.500h-35a2.500 2.500 0 0 1-2.500-2.500z" fill="url(#lw-w)"/><path d="M18.700 0v156M53.300 0v156" stroke="#000" stroke-opacity=".55" stroke-width=".8"/>
<path d="M16 137h40v17.500a2.500 2.500 0 0 1-2.500 2.500h-35a2.500 2.500 0 0 1-2.500-2.500z" fill="url(#lw-s)"/><path d="M21 138h30.500" stroke="#85858c" stroke-width="1" stroke-dasharray="3.400 1.800"/>
</svg>'''
TURN='<path d="M20 11a8 8 0 0 0-14.300-4L4 9"/><path d="M4 4.500V9h4.500"/><path d="M4 13a8 8 0 0 0 14.300 4L20 15"/><path d="M20 19.500V15h-4.500"/>'
# the badge behaves like a real one on a lanyard: a small spring simulation for swing, tilt and flip. It only runs while something moves
E_JS='''
(function(){var lan=document.getElementById('lan'),bd=document.getElementById('badge'),fl=bd.querySelector('.flip'),bt=document.getElementById('turn'),ft=bd.querySelector('.ft'),bk=bd.querySelector('.bk');
var calm=matchMedia('(prefers-reduced-motion:reduce)'),wd=bd.classList.contains('wd'),K=wd?{r:-1,kick:20,max:5,push:.3,ty:8,tx:6,lean:.7}:{r:-2,kick:52,max:17,push:.95,ty:15,tx:9,lean:1.6},REST=K.r,a=REST,av=0,y=0,yv=0,p=0,pv=0,h=0,mx=.5,my=.3,on=false,back=false,tx=0,ty=0,px=null,last=0,raf=0,show=0,acc=0;
function draw(){var s=(mx-.5)+Math.sin(y*Math.PI/180)*.5;lan.style.transform='rotate('+a.toFixed(3)+'deg)';fl.style.transform='rotateX('+p.toFixed(3)+'deg) rotateY('+y.toFixed(3)+'deg)';
var c=Math.cos(y*Math.PI/180),v=c<0?bk:ft,m=c<0?1-mx:mx;fl.classList.toggle('bks',c<0);
/* only the side you can see is redrawn */
v.style.setProperty('--kx',((.26-Math.sin(y*Math.PI/180)*(c<0?-1:1))/Math.max(.2,Math.abs(c))).toFixed(3));v.style.setProperty('--ky',(.46+Math.sin(p*Math.PI/180)).toFixed(3));v.style.setProperty('--h',h.toFixed(2));v.style.setProperty('--mx',(m*100).toFixed(0)+'%');v.style.setProperty('--my',(my*100).toFixed(0)+'%');v.style.setProperty('--fx',Math.max(0,Math.min(100,50+s*78)).toFixed(1)+'%')}
function step(d){var yt=(back?180:0)+tx*K.ty,pt=-ty*K.tx,ar=REST-tx*K.lean;av+=(-(a-ar)*46-av*2.6)*d;a+=av*d;if(a>REST+K.max){a=REST+K.max;av*=-.3}if(a<REST-K.max){a=REST-K.max;av*=-.3}
yv+=(-(y-yt)*62-yv*10.5)*d;y+=yv*d;pv+=(-(p-pt)*90-pv*13)*d;p+=pv*d}
function tick(t){raf=0;var d=Math.min(.05,(t-(last||t-16))/1000);last=t;
if(show){var k=(t-show)/1300;if(k>=1){show=0;tx=0;ty=0}else{tx=Math.sin(k*Math.PI*2)*.8;mx=-.15+k*1.3;my=.35}}
for(acc+=d;acc>=1/120;acc-=1/120)step(1/120);
if(on){mx+=((tx+1)/2-mx)*Math.min(1,d*14);my+=((ty+1)/2-my)*Math.min(1,d*14)}
var ht=on||show?1:Math.min(1,Math.abs(yv)/160);h+=(ht-h)*Math.min(1,d*(ht>h?11:4.5));draw();
var yt=(back?180:0)+tx*K.ty;if(on||show||h>.004||Math.abs(av)>.05||Math.abs(a-REST+tx*K.lean)>.02||Math.abs(yv)>.05||Math.abs(y-yt)>.02||Math.abs(pv)>.05||Math.abs(p+ty*K.tx)>.02)go();else{h=0;a=REST;y=yt;p=0;last=0;draw()}}
function go(){if(!raf)raf=requestAnimationFrame(tick)}
function at(e){var b=bd.getBoundingClientRect();tx=Math.max(-1,Math.min(1,(e.clientX-b.left)/b.width*2-1));ty=Math.max(-1,Math.min(1,(e.clientY-b.top)/b.height*2-1))}
function enter(e){on=true;show=0;px=e.clientX;if(calm.matches){h=1;mx=.5;draw();return}at(e);if(h<.05){mx=(tx+1)/2;my=(ty+1)/2}go()}
function leave(){if(!on)return;on=false;px=null;tx=ty=0;if(calm.matches){h=0;draw();return}go()}
bt.addEventListener('pointerenter',function(e){if(e.pointerType!=='touch')enter(e)});bt.addEventListener('pointerdown',function(e){if(e.pointerType==='touch')enter(e)});
bt.addEventListener('pointermove',function(e){if(!on||calm.matches)return;at(e);if(px!==null)av-=Math.max(-26,Math.min(26,(e.clientX-px)*K.push));px=e.clientX;go()});
bt.addEventListener('pointerleave',leave);bt.addEventListener('pointercancel',leave);bt.addEventListener('pointerup',function(e){if(e.pointerType==='touch')leave()});
function turn(){back=!back;show=0;bt.setAttribute('aria-expanded',back);bt.setAttribute('aria-label',back?'Turn the badge back to the speaker'+(wd?'s':''):"Turn the badge over to see what you'll walk away with");ft.setAttribute('aria-hidden',back);bk.setAttribute('aria-hidden',!back);if(calm.matches){y=back?180:0;draw();return}av+=(back?-34:34)*(wd?.3:1);go()}
bt.addEventListener('click',turn);bt.addEventListener('keydown',function(e){if(e.key==='Escape'&&back)turn()});
bt.hidden=false;if(!calm.matches){av=K.kick;go();if('IntersectionObserver' in window){var io=new IntersectionObserver(function(s){if(s[0].isIntersecting){io.disconnect();setTimeout(function(){if(!on&&!back&&!calm.matches){show=performance.now();go()}},1500)}},{threshold:.5});io.observe(bd)}}
})();'''
def wide(n):
    who=SP['SPK'][n];txt=lambda a,b:f'<b>{a}</b><span>{b}</span>'
    front=f'<div class="pic">{SP["FRAME"](n,"badge")}</div><div class="who whs"><small>Your speakers</small><ul>'+''.join(f'<li>{txt(*w)}</li>' for w in who)+'</ul></div>'
    names=SP['HOWF']+'\n<div class="bys">'+''.join(f'<div class="by"><span class="av">{SP["FACE"](i)}</span><div>{txt(*w)}</div></div>' for i,w in enumerate(who))+'</div>'
    return front,names
def badge(n=1):
    front,names=wide(n) if n>1 else (f'<div class="pic">{IMG}</div>{WHO}',f'<div class="by"><span class="av"><img src="assets/img/speaker-cutout.webp" width="640" height="897" alt=""></span><div><b>{NAME}</b><span>{ROLE}</span></div></div>')
    a,z=('<div class="two">','</div>') if n>1 else ('','')
    return f'''{TXT(STROKE("#EE2C3C",".38"))}
<div class="stage"><i class="blk b1"></i><i class="blk b2"></i><i class="blk b3"></i><i class="dots"></i>
<div class="lan" id="lan">{HW}<div class="badge{" wd" if n>1 else ""}" id="badge"><button type="button" class="turn" id="turn" hidden aria-expanded="false" aria-controls="badge-back" aria-label="Turn the badge over to see what you'll walk away with"></button><div class="flip">
<div class="face ft"><i class="foil"></i>{front}<i class="glare"></i><span class="ti" aria-hidden="true">{sv(TURN,2)}</span></div>
<div class="face bk" id="badge-back" aria-hidden="true"><i class="foil"></i><i class="glare"></i>{a}{names}
{"<div>" if n>1 else ""}<h3>What you'll walk away with</h3><ul><li>Spot the scholarships you qualify for</li><li>Write an application that wins funding</li><li>Never miss a deadline</li><li>Stack your funding smartly</li></ul>{"</div>" if n>1 else ""}{z}
<div class="bt"><img src="assets/img/upgrad-logo.png" width="784" height="201" alt=""><span class="ti" aria-hidden="true">{sv(TURN,2)}</span></div></div></div></div></div>
<div class="tkw"><div class="tk ny"><div class="up">{HEAD}{FX}</div><div class="lo">{CD}</div></div></div></div>'''

IMGW='<img src="assets/img/speaker-cutout.webp" alt="">'
page=lambda hero,css,js='',n=1:f'''<!DOCTYPE html>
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
<section class="hero"><div class="wrap"><div class="g{f" m{n}" if n>1 else ""}"{f" style={chr(34)}--n:{n}{chr(34)}" if n>1 else ""}>
{hero}
</div></div></section>
<section class="wa"><div class="wrap g"><div class="tx"><p class="eb">Next step · Don't skip this</p><h2>Join our WhatsApp community</h2><p class="lead">Get session reminders, the joining link and <span style="white-space:nowrap">post-webinar</span> resources, straight on WhatsApp.</p>
<ul><li>{sv(TICK,2.2)}Reminder before the session goes live</li><li>{sv(TICK,2.2)}Session slides and resources after the talk</li><li>{sv(TICK,2.2)}First to hear about upcoming expert talks</li></ul>
<a class="btn" id="wa" href="{WA}" target="_blank" rel="noopener">{im('whatsapp',20)}Join WhatsApp community</a></div>
<div class="wp" aria-hidden="true"><div class="wp-s"><div class="wp-b">9:41<i></i><u></u></div><div class="wp-h"><span><img src="assets/img/upgrad-logo.png" width="30" height="8" alt=""></span><div><b>upGrad Study Abroad</b><small><span>Community</span><em>typing…</em></small></div></div>
<div class="wp-l"><span class="wp-d">Session day</span><div class="wp-m m1"><div class="wp-k"><i{" class=nof" if n>1 else ""}>{SP["PIC"] if n>1 else IMGW}</i><span>Exclusive Scholarship Opportunities<small>Live on Zoom</small></span></div>We go live in one hour. Here’s your joining link.<time>6:30 PM</time></div>
<div class="wp-m m2"><div class="wp-f">{DOC}Session slides</div>Thanks for joining! Slides and resources are here.<time>8:45 PM</time></div>
<span class="wp-d m0">Later that week</span><div class="wp-m m3">Our next expert talk is open. You’re the first to know.<time>9:00 AM</time></div></div></div></div>
<div class="qr"><img src="assets/img/whatsapp-qr.svg" width="228" height="228" alt="QR code to join the WhatsApp community"><span>On desktop?<br>Scan with your phone</span></div></div></section>
<section class="pre"><div class="wrap"><p class="eb">Before the session</p><h2>Make the most of your hour</h2><ul>
<li><div class="sn sn-i" aria-hidden="true"><div class="sn-r a"><i></i><span><u style="width:46%"></u><u style="width:80%"></u></span></div><div class="sn-m"><span class="c">{sv(MAIL)}</span><div><small>upGrad<b>Now</b></small><strong>Your Zoom link is here</strong><em>See you at the expert talk</em></div></div><div class="sn-r z"><i></i><span><u style="width:38%"></u><u style="width:70%"></u></span></div></div><div><h3>Check your inbox</h3><p>Look for the Zoom link from us. Not there? Check spam or promotions.</p></div></li>
<li><div class="sn sn-q" aria-hidden="true"><span class="sn-b a">Which country suits me?</span><span class="sn-b b">Is this the right course?</span><span class="sn-t"><i></i><i></i><i></i></span><span class="sn-b z">What budget should I plan?</span></div><div><h3>Bring your questions</h3><p>Note your target country, course and budget. {"The experts answer" if n>1 else "The expert answers"} live in the Q&amp;A.</p></div></li>
<li><div class="sn sn-g" aria-hidden="true"><div class="sn-p"><s></s><div>{SEAL}<b>You</b></div></div><div class="sn-p z"><s></s><div><em>+1</em><b>Your friend</b></div></div></div><div><h3>Bring your +1</h3><p>Know someone planning to study abroad? Share the webinar link and bring them along.</p><button type="button" class="btn" id="share">{sv(SHR)}<span>Share webinar link</span></button><span class="sr" id="share-s" role="status"></span></div></li>
</ul></div></section>
</main>
{foot}
<script>{JS}{js}</script>
</body>
</html>
'''
for f,hero,css,js,n in [('thank-you-c.html',C,C_CSS,'',1),('thank-you-e.html',badge(),E_CSS,E_JS,1)]+[(f'thank-you-e-{n}-speakers.html',badge(n),E_CSS+M_CSS,E_JS,n) for n in (2,3)]:
    old=''
    try: old=re.search(r'<!-- design-switcher.*?<!-- /design-switcher -->\n',open(f).read(),re.S).group(0)
    except Exception: pass
    h=page(hero,css,js,n).replace('</body>',old+'</body>'); open(f,'w').write(h); print('built',f,len(h))
