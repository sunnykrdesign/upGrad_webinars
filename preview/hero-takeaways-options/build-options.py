import re
src=open('/home/user/upGrad_webinars/index.html').read()
T=[("Spot the scholarships you qualify for","Merit, need-based, country and university-specific.",'<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>'),
 ("Write an application that wins funding","SOPs, essays and LORs that stand out.",'<path d="M4 20h4L19 9l-4-4L4 16v4z"/><path d="M13.5 6.5l4 4"/>'),
 ("Never miss a deadline","A clear timeline for upcoming intakes.",'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 3v4M16 3v4M4 10h16"/>'),
 ("Stack your funding smartly","Combine scholarships, assistantships and loans.",'<path d="M12 4l8 4-8 4-8-4 8-4z"/><path d="M4 12l8 4 8-4M4 16l8 4 8-4"/>')]
def ic(p,c="ic"): return f'<svg class="{c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
CAL='<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>'
CLK='<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>'
ARR='<svg class="ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
W='<div class="wrap">'
H1='Exclusive Scholarship Opportunities to <em>Study Abroad</em>'
SUB='Find out which scholarships you qualify for and how to fund your global degree — live, from an expert.'
SPK=('Dr. Meera Krishnan','Head of Scholarships &amp; Admissions, upGrad Abroad')
IMG='assets/img/speaker-cutout.webp'
base='''<style>
.ov{--r:#EE2C3C;--ink:#141414;--g6:#5f5f5f;--pk:#FCF0F1;color:var(--ink)}
.ov .wrap{max-width:1440px;margin:0 auto;padding:0 100px}
.ov h1 em{font-style:normal;color:var(--r)}
.ov .btn{display:inline-flex;align-items:center;gap:10px;height:52px;padding:0 26px;border-radius:10px;background:var(--r);color:#fff;font-weight:600;font-size:16px;white-space:nowrap;transition:background .2s}
.ov .btn:hover{background:#c91f2e}.ov .ar{width:18px;height:18px;transition:transform .2s}.ov .btn:hover .ar{transform:translateX(3px)}
.ov .eb{font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--r)}
.ov .ic{width:22px;height:22px}
@media(max-width:1023px){.ov .wrap{padding:0 40px}}@media(max-width:767px){.ov .wrap{padding:0 16px}.ov .btn{width:100%;justify-content:center}}
</style>'''
V={}
# ---------- 1: Bold type + red block composition (Mural, Kajabi) + numbered takeaways (Uxcel)
tk=''.join(f'<li><span class="n">0{i+1}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d,_) in enumerate(T))
V['1']=('''<style>
.o1 .hero{background:#F7F3EF;overflow:hidden}.o1 .hero .g{display:grid;grid-template-columns:1.1fr .9fr;align-items:stretch;min-height:600px}
.o1 .txt{padding:72px 0 64px}.o1 .tag{display:inline-flex;gap:8px;align-items:center;font-size:13px;font-weight:600;color:var(--r);border:1.5px solid var(--r);border-radius:40px;padding:6px 14px}
.o1 .tag i{width:7px;height:7px;border-radius:50%;background:var(--r);animation:p 1.6s infinite}@keyframes p{50%{opacity:.25}}
.o1 h1{margin-top:26px;font-size:68px;line-height:1.02;font-weight:700;letter-spacing:-.035em;max-width:11.5ch}
.o1 .sub{margin-top:22px;font-size:18px;color:var(--g6);max-width:34ch;line-height:1.5}
.o1 .when{margin-top:36px;display:flex;align-items:center;gap:28px}.o1 .when b{display:block;font-size:22px;font-weight:700;letter-spacing:-.01em}.o1 .when span{font-size:13px;color:var(--g6)}
.o1 .when .sep{width:1px;height:40px;background:#d8d0c8}
.o1 .art{position:relative}
.o1 .blk{position:absolute;border-radius:0}.o1 .b1{right:-100px;top:0;width:78%;height:62%;background:var(--r)}
.o1 .b2{left:6%;bottom:0;width:58%;height:46%;background:#FFC9CE}.o1 .b3{right:-100px;bottom:0;width:40%;height:38%;background:var(--ink)}
.o1 .dots{position:absolute;left:14%;top:18%;width:120px;height:120px;background-image:radial-gradient(var(--r) 2px,transparent 2.5px);background-size:16px 16px}
.o1 .art img{position:absolute;bottom:0;left:50%;transform:translateX(-48%);height:96%;width:auto;z-index:2}
.o1 .nm{position:absolute;z-index:3;right:0;bottom:36px;background:#fff;padding:14px 18px;border-left:4px solid var(--r);box-shadow:0 10px 30px rgba(0,0,0,.12)}
.o1 .nm b{display:block;font-size:17px}.o1 .nm span{font-size:13px;color:var(--g6)}.o1 .nm small{display:block;font-size:11px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--r);margin-bottom:4px}
.o1 .cta{margin-top:36px}
.o1 .spm{display:none}
@media(max-width:767px){.o1 .hero .g{min-height:0}.o1 .art{display:none}.o1 .txt{padding:28px 0 32px}.o1 .tag{font-size:12px;padding:5px 12px}.o1 h1{margin-top:16px;font-size:clamp(32px,9.4vw,38px)}.o1 .sub{margin-top:12px;font-size:15px}
.o1 .spm{display:flex;align-items:center;gap:12px;margin-top:18px;padding:10px 14px 10px 10px;background:#fff;border-left:3px solid var(--r);box-shadow:0 6px 20px rgba(0,0,0,.08)}
.o1 .spm .av{flex:none;width:52px;height:52px;border-radius:50%;overflow:hidden;background:linear-gradient(160deg,var(--r),#FFC9CE)}.o1 .spm img{width:100%;height:122%;object-fit:cover;object-position:top}
.o1 .spm small{display:block;font-size:10px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--r)}.o1 .spm b{display:block;font-size:15px}.o1 .spm span{display:block;font-size:12px;color:var(--g6);line-height:1.35}
.o1 .when{margin-top:clamp(12px,2.2vh,18px)}.o1 .cta{margin-top:clamp(12px,2.4vh,20px)}
.o1 .txt{padding:clamp(14px,3vh,28px) 0 clamp(16px,3.2vh,32px)}.o1 h1{margin-top:clamp(10px,2vh,16px);line-height:1;font-size:clamp(30px,min(9.4vw,5.6vh),38px)}.o1 .sub{margin-top:clamp(8px,1.6vh,12px)}
.o1 .spm{margin-top:clamp(12px,2.2vh,18px);padding:8px 12px 8px 8px}.o1 .spm .av{width:46px;height:46px}
.o1 .when b{font-size:16px}.o1 .when .sep{height:32px}}
/* first fold: on desktop the whole hero fits the screen below the header */
@media(min-width:1024px){.o1 .hero .g{min-height:clamp(460px,calc(100svh - 69px),720px)}
.o1 .txt{padding:clamp(24px,5vh,60px) 0;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
.o1 h1{margin-top:clamp(12px,2.2vh,22px);font-size:clamp(40px,min(6.4vh,4.5vw),64px);max-width:14ch}
.o1 .sub{margin-top:clamp(10px,1.8vh,18px);font-size:clamp(15px,2vh,18px)}
.o1 .when{margin-top:clamp(14px,3vh,30px)}.o1 .when b{font-size:clamp(18px,2.6vh,22px)}.o1 .when .sep{height:clamp(30px,4.6vh,40px)}
.o1 .cta{margin-top:clamp(14px,3vh,30px)}.o1 .art img{height:94%}}
.o1 .tk{padding:80px 0;background:#fff}.o1 .tk .top{display:flex;justify-content:space-between;align-items:end;border-bottom:2px solid var(--ink);padding-bottom:22px}
.o1 .tk h2{font-size:40px;font-weight:700;letter-spacing:-.025em;margin-top:8px}
.o1 .tk ul{display:grid;grid-template-columns:repeat(4,1fr)}.o1 .tk li{padding:30px 28px 0 0}.o1 .tk li+li{padding-left:28px;border-left:1px solid #e6e6e6}
.o1 .n{font-size:52px;font-weight:700;color:var(--r);letter-spacing:-.04em;line-height:1}.o1 .tk h3{margin-top:24px;font-size:19px;font-weight:600;line-height:1.3}.o1 .tk p{margin-top:8px;font-size:15px;color:var(--g6)}
@media(max-width:1023px){.o1 .hero .g{grid-template-columns:1fr}.o1 .art{height:420px}.o1 .b1,.o1 .b3{right:-40px}}
@media(max-width:767px){.o1 .txt{padding:40px 0 32px}.o1 h1{font-size:40px}.o1 .sub{font-size:16px}.o1 .when{gap:18px}.o1 .when b{font-size:18px}.o1 .art{height:380px;margin:0 -16px}.o1 .b1,.o1 .b3{right:0}.o1 .nm{right:16px;bottom:20px}
.o1 .tk{padding:48px 0}.o1 .tk .top{display:flex;flex-direction:column;align-items:stretch;gap:20px}.o1 .tk h2{font-size:30px}.o1 .tk ul{grid-template-columns:1fr 1fr;gap:0}.o1 .tk li,.o1 .tk li+li{padding:24px 12px 0 0;border:0}.o1 .tk li:nth-child(even){padding-left:12px;border-left:1px solid #e6e6e6}.o1 .n{font-size:36px}.o1 .tk h3{margin-top:12px;font-size:16px}.o1 .tk p{font-size:13px}}
</style>
<div class="ov o1"><section id="about" class="hero">'''+W+f'''<div class="g"><div class="txt"><span class="tag"><i></i>Free Expert Talk · Live</span><h1>{H1}</h1><p class="sub">{SUB}</p>
<div class="spm" aria-hidden="true"><span class="av"><img src="{IMG}" alt=""></span><div><small>Know your speaker</small><b>{SPK[0]}</b><span>{SPK[1]}</span></div></div>
<div id="hero-facts" class="when"><div><b>Mon, 7 Dec</b><span>Date</span></div><i class="sep"></i><div><b>7:30 PM IST</b><span>Time</span></div><i class="sep"></i><div><b>Free</b><span>Live Q&amp;A</span></div></div>
<div class="cta"><a href="#register" data-register class="btn">Register Now {ARR}</a></div></div>
<aside id="speaker" class="art" aria-label="Know your speaker"><i class="blk b1"></i><i class="blk b2"></i><i class="blk b3"></i><i class="dots"></i><img src="{IMG}" alt="Portrait of the speaker"><div class="nm"><small>Know your speaker</small><b>{SPK[0]}</b><span>{SPK[1]}</span></div></aside></div></div></section>
<section id="takeaways" class="tk">{W}<div class="top"><div><span class="eb">Key Takeaways</span><h2>What you'll walk away with</h2></div><a href="#register" data-register class="btn" style="background:var(--ink)">Save my seat {ARR}</a></div><ul role="list">{tk}</ul></div></section></div>''')
# ---------- 2: Framed event card (Miro webinars) + checklist inside (Circle)
tk=''.join(f'<li><span class="ck"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span><div><h3>{t}</h3><p>{d}</p></div></li>' for t,d,_ in T)
V['2']=('''<style>
.o2{background:#fff;padding:28px 0 72px}.o2 .card{border-radius:28px;background:var(--pk);overflow:hidden;position:relative}
.o2 .card::before{content:"";position:absolute;right:-120px;top:-120px;width:520px;height:520px;border-radius:50%;border:70px solid rgba(238,44,60,.08)}
.o2 .g{position:relative;display:grid;grid-template-columns:1.15fr .85fr;gap:40px;padding:56px 64px 0}
.o2 .pills{display:flex;gap:8px}.o2 .pill{font-size:13px;font-weight:600;padding:7px 14px;border-radius:40px;background:#fff;color:var(--ink)}.o2 .pill.r{background:var(--r);color:#fff}
.o2 h1{margin-top:22px;font-size:58px;line-height:1.05;font-weight:700;letter-spacing:-.03em}
.o2 .sub{margin-top:18px;font-size:18px;color:var(--g6);max-width:36ch;line-height:1.5}
.o2 .row{margin-top:32px;display:flex;align-items:center;gap:20px;flex-wrap:wrap}
.o2 .chip{display:flex;align-items:center;gap:10px;background:#fff;border-radius:12px;padding:12px 16px;font-weight:600;font-size:15px}.o2 .chip .ic{width:20px;height:20px;color:var(--r)}
.o2 .ph{position:relative;align-self:end;height:470px}
.o2 .fr{position:absolute;inset:40px 30px 0 50px;border-radius:24px 24px 0 0}
.o2 .f1{background:#FFC9CE;transform:translate(-22px,-14px)}.o2 .f2{background:var(--r);transform:translate(-11px,-7px)}.o2 .f3{background:#fff}
.o2 .ph img{position:absolute;bottom:0;left:50%;transform:translateX(-46%);height:100%;z-index:2}
.o2 .who{position:absolute;z-index:3;left:0;bottom:28px;background:var(--ink);color:#fff;border-radius:14px;padding:14px 18px;max-width:260px}
.o2 .who b{display:block;font-size:16px}.o2 .who span{font-size:13px;color:#bbb}
.o2 .tk{position:relative;background:#fff;margin:0 16px 16px;border-radius:20px;padding:36px 48px;display:grid;grid-template-columns:260px 1fr;gap:40px;align-items:start}
.o2 .tk h2{font-size:28px;font-weight:700;letter-spacing:-.02em;line-height:1.15;margin-top:8px}
.o2 .tk ul{display:grid;grid-template-columns:1fr 1fr;gap:26px 40px}.o2 .tk li{display:flex;gap:14px}
.o2 .ck{flex:none;width:26px;height:26px;border-radius:50%;background:var(--r);color:#fff;display:grid;place-items:center}.o2 .ck svg{width:15px;height:15px}
.o2 .tk h3{font-size:17px;font-weight:600;line-height:1.3}.o2 .tk p{margin-top:4px;font-size:14px;color:var(--g6)}
@media(max-width:1023px){.o2 .g{grid-template-columns:1fr}.o2 .tk{grid-template-columns:1fr}}
@media(max-width:767px){.o2{padding:12px 0 40px}.o2 .card{border-radius:20px}.o2 .g{padding:28px 20px 0;gap:8px}.o2 h1{font-size:38px}.o2 .sub{font-size:16px}.o2 .row{gap:10px}.o2 .chip{padding:10px 12px;font-size:14px}.o2 .ph{height:360px}.o2 .fr{inset:30px 10px 0 30px}
.o2 .tk{margin:0 8px 8px;padding:24px 20px;gap:18px}.o2 .tk h2{font-size:24px}.o2 .tk ul{grid-template-columns:1fr;gap:18px}}
</style>
<div class="ov o2"><section id="about">'''+W+f'''<div class="card"><div class="g"><div style="padding-bottom:48px"><div class="pills"><span class="pill r">Free Expert Talk</span><span class="pill">Live online</span></div><h1>{H1}</h1><p class="sub">{SUB}</p>
<div id="hero-facts" class="row"><span class="chip">{ic(CAL)}Mon, 7 Dec</span><span class="chip">{ic(CLK)}7:30 PM IST</span></div><div style="margin-top:28px"><a href="#register" data-register class="btn">Register Now {ARR}</a></div></div>
<aside id="speaker" class="ph" aria-label="Know your speaker"><i class="fr f1"></i><i class="fr f2"></i><i class="fr f3"></i><img src="{IMG}" alt="Portrait of the speaker"><div class="who"><b>{SPK[0]}</b><span>{SPK[1]}</span></div></aside></div>
<div id="takeaways" class="tk"><div><span class="eb">Key Takeaways</span><h2>What you'll walk away with</h2></div><ul role="list">{tk}</ul></div></div></div></section></div>''')
# ---------- 3: Full-bleed photo banner (Stripe Sessions, PayPal, Wix) + attached dark takeaway strip
tk=''.join(f'<li><span class="ib">{ic(p)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for t,d,p in T)
V['3']=('''<style>
.o3{background:#fff;padding:20px 0 72px}.o3 .ban{position:relative;border-radius:28px 28px 0 0;overflow:hidden;min-height:600px;color:#fff;display:flex;flex-direction:column}
.o3 .ban>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 40%}
.o3 .ban::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,10,12,.88) 0%,rgba(10,10,12,.6) 45%,rgba(10,10,12,.05) 80%),linear-gradient(0deg,rgba(10,10,12,.7),transparent 40%)}
.o3 .in{position:relative;z-index:1;padding:64px 64px 0;flex:1}
.o3 .tag{display:inline-flex;gap:8px;align-items:center;font-size:13px;font-weight:600;background:var(--r);border-radius:6px;padding:6px 12px}
.o3 h1{margin-top:24px;font-size:64px;line-height:1.03;font-weight:700;letter-spacing:-.035em;max-width:13ch}.o3 h1 em{color:#FF8A95}
.o3 .sub{margin-top:18px;font-size:18px;color:rgba(255,255,255,.78);max-width:38ch;line-height:1.5}
.o3 .bar{position:relative;z-index:1;display:grid;grid-template-columns:1fr 1fr 1.6fr auto;align-items:center;gap:0;border-top:1px solid rgba(255,255,255,.18);margin-top:48px}
.o3 .bar>div{padding:22px 32px;border-right:1px solid rgba(255,255,255,.18)}.o3 .bar>div:first-child{padding-left:64px}
.o3 .bar small{display:block;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,.6);font-weight:600}.o3 .bar b{display:block;margin-top:4px;font-size:18px;font-weight:600}
.o3 .sp{display:flex;align-items:center;gap:14px}.o3 .av{width:48px;height:48px;border-radius:50%;overflow:hidden;background:#FFC9CE;flex:none}.o3 .av img{width:100%;height:118%;object-fit:cover;object-position:top}
.o3 .sp span{font-size:13px;color:rgba(255,255,255,.7)}
.o3 .bar .btn{height:100%;min-height:90px;border-radius:0;padding:0 40px;font-size:17px}
.o3 .tk{background:var(--ink);color:#fff;border-radius:0 0 28px 28px;padding:48px 64px 52px}
.o3 .tk .hd{display:flex;align-items:baseline;gap:20px}.o3 .tk h2{font-size:30px;font-weight:700;letter-spacing:-.02em}.o3 .tk .eb{color:#FF8A95}
.o3 .tk ul{margin-top:32px;display:grid;grid-template-columns:repeat(4,1fr);gap:28px}.o3 .tk li{display:flex;flex-direction:column;gap:18px;padding-top:20px;border-top:1px solid #333}
.o3 .ib{width:44px;height:44px;border-radius:12px;background:rgba(238,44,60,.15);color:#FF8A95;display:grid;place-items:center}
.o3 .tk h3{font-size:18px;font-weight:600;line-height:1.3}.o3 .tk p{margin-top:6px;font-size:14px;color:#a5a5a5}
@media(max-width:1023px){.o3 .bar{grid-template-columns:1fr 1fr}.o3 .bar .btn{grid-column:1/-1;min-height:64px;justify-content:center}.o3 .tk ul{grid-template-columns:1fr 1fr}}
@media(max-width:767px){.o3{padding:8px 0 40px}.o3 .ban{border-radius:20px 20px 0 0;min-height:0}.o3 .ban>img{object-position:72% 30%}.o3 .ban::after{background:linear-gradient(0deg,rgba(10,10,12,.95) 35%,rgba(10,10,12,.35) 75%,rgba(10,10,12,.1))}
.o3 .in{padding:200px 20px 0}.o3 h1{font-size:38px}.o3 .sub{font-size:15px}.o3 .bar{margin-top:28px}.o3 .bar>div,.o3 .bar>div:first-child{padding:16px 20px}.o3 .bar .sp{grid-column:1/-1;border-top:1px solid rgba(255,255,255,.18);border-right:0}.o3 .bar b{font-size:16px}
.o3 .tk{border-radius:0 0 20px 20px;padding:32px 20px}.o3 .tk .hd{display:block}.o3 .tk h2{font-size:26px;margin-top:6px}.o3 .tk ul{grid-template-columns:1fr;gap:0;margin-top:20px}.o3 .tk li{flex-direction:row;gap:14px;padding:16px 0}.o3 .ib{flex:none;width:40px;height:40px}}
</style>
<div class="ov o3"><section id="about">'''+W+f'''<div class="ban"><img src="assets/img/campus.jpg" alt=""><div class="in"><span class="tag">Free Expert Talk · Live</span><h1>{H1}</h1><p class="sub">{SUB}</p></div>
<div id="hero-facts" class="bar"><div><small>Date</small><b>Mon, 7 Dec</b></div><div><small>Time</small><b>7:30 PM IST</b></div><div id="speaker" class="sp"><span class="av"><img src="{IMG}" alt=""></span><div><b style="margin:0">{SPK[0]}</b><span>{SPK[1]}</span></div></div><a href="#register" data-register class="btn">Register Now {ARR}</a></div></div>
<div id="takeaways" class="tk"><div class="hd"><span class="eb">Key Takeaways</span><h2>What you'll walk away with</h2></div><ul role="list">{tk}</ul></div></div></section></div>''')
# ---------- 4: Conversion layout — inline form (User Interviews) + takeaways as "you'll learn" list in hero
tk=''.join(f'<li><span class="n">{i+1}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,(t,d,_) in enumerate(T))
V['4']=('''<style>
.o4{background:linear-gradient(180deg,#FCF0F1 0,#fff 78%);padding:56px 0 72px}.o4 .g{display:grid;grid-template-columns:1fr 440px;gap:72px;align-items:start}
.o4 .crumb{display:flex;gap:10px;align-items:center;font-size:13px;font-weight:600}.o4 .crumb .r{background:var(--r);color:#fff;padding:5px 10px;border-radius:6px}.o4 .crumb span:last-child{color:var(--g6)}
.o4 h1{margin-top:22px;font-size:60px;line-height:1.04;font-weight:700;letter-spacing:-.035em}
.o4 .sub{margin-top:18px;font-size:18px;color:var(--g6);max-width:40ch;line-height:1.5}
.o4 .sp{margin-top:28px;display:flex;align-items:center;gap:14px;padding:12px 18px 12px 12px;border-radius:60px;background:#fff;width:max-content;box-shadow:0 1px 0 rgba(0,0,0,.05),0 8px 24px rgba(238,44,60,.08)}
.o4 .av{width:52px;height:52px;border-radius:50%;overflow:hidden;background:#FFC9CE}.o4 .av img{width:100%;height:118%;object-fit:cover;object-position:top}
.o4 .sp small{display:block;font-size:11px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--r)}.o4 .sp b{font-size:16px}.o4 .sp span{font-size:13px;color:var(--g6);margin-left:6px}
.o4 .tk{margin-top:44px}.o4 .tk h2{font-size:22px;font-weight:700;letter-spacing:-.01em;margin-top:6px}
.o4 .tk ul{margin-top:18px;display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:1px solid #f0d6d9}
.o4 .tk li{display:flex;gap:14px;padding:20px 20px 20px 0;border-bottom:1px solid #f0d6d9}.o4 .tk li:nth-child(even){padding-left:20px;border-left:1px solid #f0d6d9}
.o4 .n{flex:none;width:30px;height:30px;border-radius:8px;border:1.5px solid var(--r);color:var(--r);font-weight:700;font-size:14px;display:grid;place-items:center}
.o4 .tk h3{font-size:16px;font-weight:600;line-height:1.3}.o4 .tk p{margin-top:4px;font-size:14px;color:var(--g6)}
.o4 form{position:sticky;top:20px;background:#fff;border-radius:22px;box-shadow:0 30px 60px -20px rgba(20,20,20,.18),0 0 0 1px #f1e3e4;overflow:hidden}
.o4 .fh{background:var(--ink);color:#fff;padding:22px 26px;display:flex;justify-content:space-between;align-items:center}.o4 .fh b{font-size:19px}.o4 .fh .when{text-align:right;font-size:13px;line-height:1.4;color:#ccc}.o4 .fh .when strong{color:#fff;display:block;font-size:15px}
.o4 .fb{padding:24px 26px 26px;display:flex;flex-direction:column;gap:14px}
.o4 label{font-size:13px;font-weight:600}.o4 .in{margin-top:6px;height:46px;border:1px solid #ddd;border-radius:10px;padding:0 14px;display:flex;align-items:center;font-size:15px;color:#999}
.o4 .two{display:grid;grid-template-columns:90px 1fr;gap:10px}.o4 .fb .btn{width:100%;justify-content:center;margin-top:6px}
.o4 .seat{font-size:12px;color:var(--g6);text-align:center}.o4 .seat b{color:var(--r)}
@media(max-width:1023px){.o4 .g{grid-template-columns:1fr;gap:40px}.o4 form{position:static}}
@media(max-width:767px){.o4{padding:32px 0 40px}.o4 h1{font-size:38px}.o4 .sub{font-size:16px}.o4 .sp{width:auto;border-radius:16px}.o4 .sp span{display:block;margin:0}.o4 .tk ul{grid-template-columns:1fr}.o4 .tk li:nth-child(even){padding-left:0;border-left:0}}
</style>
<div class="ov o4"><section id="about">'''+W+f'''<div class="g"><div><div class="crumb"><span class="r">Free Expert Talk</span><span>Live online · Q&amp;A with the expert</span></div><h1>{H1}</h1><p class="sub">{SUB}</p>
<div id="speaker" class="sp"><span class="av"><img src="{IMG}" alt=""></span><div><small>Your speaker</small><b>{SPK[0]}</b><span>{SPK[1]}</span></div></div>
<div id="takeaways" class="tk"><span class="eb">Key Takeaways</span><h2>What you'll walk away with</h2><ul role="list">{tk}</ul></div></div>
<form onsubmit="return false" aria-label="Register"><div id="hero-facts" class="fh"><b>Save your free seat</b><div class="when"><strong>Mon, 7 Dec</strong>7:30 PM IST</div></div><div class="fb">
<div><label>Full name</label><div class="in">e.g. Priya Sharma</div></div><div><label>Email</label><div class="in">you@example.com</div></div>
<div><label>Mobile number</label><div class="two"><div class="in">+91</div><div class="in">98765 43210</div></div></div><div><label>I am a…</label><div class="in">Select one</div></div>
<a href="#register" data-register class="btn">Register Now {ARR}</a><p class="seat">Free · <b>Live Q&amp;A</b> · Takes 30 seconds</p></div></form></div></div></section></div>''')
hero=re.search(r'<!-- FIRST FOLD.*?<section id="takeaways".*?</section>',src,re.S).group(0)
for k,v in V.items():
    open(f'/home/user/upGrad_webinars/_h{k}.html','w').write(src.replace(hero,base+v))
print('ok')
