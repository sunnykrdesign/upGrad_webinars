"""Build webinars.html: the 'Upcoming Study Abroad Webinars' listing page from the
Webinars_landing_page PDF, in the visual language of Option 1E (beige hero, colour
blocks, Plus Jakarta Sans with an Instrument Serif accent).
Run from the repo root: python3 preview/webinars-listing/build-webinars.py"""
import re
SRC='option-1e.html'
src=open(SRC).read()
header=src[src.index('<header'):src.index('</header>')+9]
header=re.sub(r'\s*<a href="#about"[^>]*>About the session</a>','',header)
header=re.sub(r'\s*<a href="#speaker"[^>]*>Speaker</a>','',header)
header=header.replace('>Register for Free</a>','>Register Now</a>').replace('href="#top"','href="#top"',1)
footer=src[src.index('<footer'):src.index('</footer>')+9]
footer=footer.replace('Let’s stay connected<span class="text-dark-red">.</span></p>','Let’s stay connected<span class="text-dark-red">.</span></p>\n        <p class="mt-spacing8 text-bodySmall text-grey-ccc">New webinar dates, student stories and study abroad tips, every week.</p>')
footer=footer.replace('<span>Exclusive Scholarship Opportunities to Study Abroad</span><span>Mon, 7 Dec · 7:30 PM IST · Live Q&amp;A</span>','<span>Upcoming Study Abroad Webinars</span><span>Free · Live on Zoom · Expert Q&amp;A</span>')
assert 'New webinar dates' in footer and 'Upcoming Study Abroad Webinars' in footer
fonts='<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@500;600;700&family=Instrument+Serif:ital@1&display=swap" rel="stylesheet">'

# (poster line, poster accent, card title, short date on poster, starts-on line)
W=[("Secure your seat at a","Top Public University in Europe","Exclusive Scholarships to Study Abroad: How to Save 60% Abroad?","07th Dec, Mon","Dec 7th ’26"),
   ("Study Abroad","Without Burning a Hole in Your Pocket","Exclusive Scholarships to Study Abroad: How to Save 60% Abroad?","07th Dec, Mon","Dec 7th ’26"),
   ("Secure your seat","at a Top Public University","How to Study in Europe with Zero Tuition: Public Universities in Italy","09th Dec, Wed","Dec 9th ’26"),
   ("Why wait?","2027 Intakes Open at Top 100 Universities","2027 Intakes: Apply Before It’s Too Late","12th Dec, Sat","Dec 12th ’26"),
   ("Top-paying careers","in the USA and Germany","USA vs Germany: Where Will Your Investment Get the Most Payoff?","20th Dec, Sun","Dec 20th ’26"),
   ("1-Year Master’s","Fast-Track Your Career in the UK","Master’s in the UK: Is the 1-Year Degree Worth It?","22nd Dec, Tue","Dec 22nd ’26"),
   ("Write an SOP","That Gets You In","Ace Your SOP: What Admissions Teams Really Look For","27th Dec, Sun","Dec 27th ’26"),
   ("Funding sorted?","Education Loans, Decoded","Education Loans Decoded: How to Fund Your Degree Abroad","03rd Jan, Sun","Jan 3rd ’27"),
   ("Study Abroad.","Stay, Work &amp; Grow","Post-Study Work Rights: Where Can You Stay and Work After Graduation?","10th Jan, Sun","Jan 10th ’27")]
# Banner photo and focal point for each webinar, in the same order as W.
# Banner headline split as "white lead-in|yellow highlight|white rest", in the same order as W.
HL=["|Top Public University|in Europe","|Without Burning a Hole|in Your Pocket","at a |Top Public University|","|2027 Intakes|Open at Top 100 Universities","in the |USA and Germany|","|Fast-Track Your Career|in the UK","|That Gets You In|","|Education Loans,|Decoded","|Stay, Work &amp; Grow|"]
IMG=[("town","50% 55%"),("teen","30% 40%"),("town","70% 40%"),("campus","60% 45%"),("campus","35% 50%"),("campus","80% 40%"),("teen","55% 35%"),("teen","20% 50%"),("town","40% 60%")]
SIL='<svg class="sil" viewBox="0 0 120 130" aria-hidden="true"><circle cx="60" cy="44" r="26"/><path d="M8 130c4-34 26-52 52-52s48 18 52 52z"/></svg>'
ARR='<svg class="ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
USR='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>'
CAL='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M8 3v4M16 3v4M3.5 10h17"/></svg>'
SPARK='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 0c.5 3.2 2.8 5.5 6 6-3.2.5-5.5 2.8-6 6-.5-3.2-2.8-5.5-6-6 3.2-.5 5.5-2.8 6-6z" fill="currentColor"/></svg>'
def card(i,w):
    line,acc,title,pd,starts=w
    img,pos=IMG[i]
    pre,hi,post=HL[i].split('|')
    d,t_=starts,'7:30 PM'
    return f'''<li class="wc">
  <div class="wc-ban" aria-hidden="true">
    <img class="wc-img" src="assets/img/{img}.jpg" alt="" loading="lazy" style="object-position:{pos}">
    <span class="wc-badge">{SPARK}Free Expert Talk</span>
    <p class="wc-hl"><span>{line}</span><b>{pre}<em>{hi}</em>{(" "+post) if post else ""}</b></p>
    <div class="wc-strip"><span class="wc-logo"><img src="assets/img/upgrad-logo.png" alt="" width="784" height="201"></span><span class="wc-who"><b>Live on Zoom</b><span>Expert Q&amp;A</span></span><span class="wc-day">{pd}</span></div>
  </div>
  <div class="wc-b">
    <span class="wc-count">{USR}[COUNT] registered</span>
    <h3>{title}</h3>
    <dl class="wc-meta">
      <div><dt>Starts on</dt><dd class="dt"><b>{d}</b><span>{t_} IST</span></dd></div>
      <div><dt>Speaker</dt><dd class="sp"><b>[Speaker Name]</b><span>[Designation], [Organisation]</span></dd></div>
    </dl>
    <a href="#register" class="wc-btn">Register Now {ARR}<span class="sr"> for {title}</span></a>
  </div>
</li>'''
cards='\n'.join(card(i,w) for i,w in enumerate(W))
css='''
.wl{--r:#EE2C3C;--rd:#C91F2E;--ink:#141414;--g6:#5f5f5f;--line:#e7e0d8;--paper:#F7F3EF;color:var(--ink)}
.wl *{box-sizing:border-box}
.wl .wrap{max-width:1440px;margin:0 auto;padding:0 100px}
.wl .sans{font-family:"Plus Jakarta Sans",Figtree,sans-serif}
.wl .serif{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400}
.wl .btn{display:inline-flex;align-items:center;gap:10px;height:52px;padding:0 26px;border-radius:10px;background:var(--r);color:#fff;font-weight:600;font-size:16px;white-space:nowrap;transition:background .2s}
.wl .btn:hover{background:var(--rd)}
.wl .ar{width:18px;height:18px;flex:none;transition:transform .2s}
.wl a:hover .ar{transform:translateX(3px)}
.wl .eb{display:inline-flex;align-items:center;gap:10px;font-size:12.5px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--r)}
.wl .eb::before{content:"";width:20px;height:2px;border-radius:2px;background:currentColor}
.wl :focus-visible{outline:2px solid var(--r);outline-offset:3px}
/* hero */
.wl .hero{background:var(--paper);overflow:hidden}
.wl .hero .g{display:grid;grid-template-columns:1.1fr .9fr;min-height:560px}
.wl .txt{padding:72px 0 64px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
.wl .tag{display:inline-flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 14px 6px 6px;font-size:12.5px;font-weight:600;color:#33343a;box-shadow:0 1px 2px rgba(18,19,23,.04),0 10px 30px -12px rgba(18,19,23,.12)}
.wl .tag b{display:inline-flex;align-items:center;gap:7px;background:var(--r);color:#fff;border-radius:999px;padding:4px 10px;font-size:11px;font-weight:700;letter-spacing:.1em}
.wl .tag b::before{content:"";width:6px;height:6px;border-radius:50%;background:#fff}
.wl h1{margin-top:22px;font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-weight:600;line-height:.9;font-size:96px}
.wl h1 .k{display:block;font-size:.41em;line-height:1.32;letter-spacing:-.025em;margin-bottom:.1em}.wl h1 .k span{display:block}
.wl h1 em{display:block;position:relative;width:max-content;font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;color:var(--r);letter-spacing:-.01em}
.wl h1 em svg{position:absolute;left:2%;bottom:-.04em;width:96%;height:.16em}
.wl .sub{margin-top:22px;font-size:18px;line-height:1.5;color:var(--g6);max-width:36ch}
.wl .cta{margin-top:32px;display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px}
.wl .meta{font-size:14px;color:var(--g6)}.wl .meta b{color:var(--ink);font-weight:600}
.wl .art{position:relative}
.wl .b1{position:absolute;top:0;right:-100vw;left:calc(30% + 100px);height:64%;background:var(--r)}
.wl .b2{position:absolute;left:4%;bottom:0;width:52%;height:46%;background:#FFC9CE}
.wl .b3{position:absolute;bottom:0;right:-100vw;left:calc(62% + 100px);height:36%;background:var(--ink)}
.wl .dots{position:absolute;left:12%;top:14%;width:120px;height:120px;background-image:radial-gradient(var(--r) 2px,transparent 2.5px);background-size:16px 16px}
.wl .ph{position:absolute;z-index:2;margin:0;border:6px solid #fff;background:#ddd;box-shadow:0 22px 44px -20px rgba(20,20,20,.45);overflow:hidden}
.wl .ph img{display:block;width:100%;height:100%;object-fit:cover}
.wl .ph1{width:200px;height:260px;left:12%;top:24%;transform:rotate(-5deg)}
.wl .ph2{width:220px;height:290px;left:40%;top:10%;z-index:3}
.wl .ph3{width:190px;height:250px;left:70%;top:30%;transform:rotate(5deg)}
.wl .chip{position:absolute;z-index:4;left:30%;bottom:9%;display:flex;align-items:center;gap:12px;background:#fff;border-left:4px solid var(--r);padding:12px 18px 12px 14px;box-shadow:0 10px 30px rgba(0,0,0,.12)}
.wl .chip b{display:block;font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:22px;font-weight:600;line-height:1.1}
.wl .chip span{font-size:13px;color:var(--g6)}
.wl .chip .av{display:flex}.wl .chip .av i{width:30px;height:30px;border-radius:50%;border:2px solid #fff;background-size:cover;background-position:center;margin-left:-8px}.wl .chip .av i:first-child{margin-left:0}
/* list + side panel */
.wl .main{padding:72px 0 88px;background:#fff}
.wl .cols{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:48px;align-items:start}
.wl h2{margin-top:12px;font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-weight:500;font-size:40px;line-height:1.1;letter-spacing:-.025em}
.wl h2 em{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;color:var(--r);font-size:1.18em;letter-spacing:0}
.wl .lead{margin-top:10px;font-size:16px;color:var(--g6)}
.wl .grid{list-style:none;margin:32px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
/* webinar card: built from the Figma card "2027 Intakes — Editable event card", sized with container units so it scales with the column */
.wl .wc{container-type:inline-size;display:flex;flex-direction:column;border:1px solid #e6e6e6;border-radius:28px;overflow:hidden;background:#fff;transition:transform .25s,box-shadow .25s}
.wl .wc:hover{transform:translateY(-4px);box-shadow:0 26px 48px -28px rgba(20,20,20,.35)}
.wl .wc-ban{position:relative;aspect-ratio:534/334;overflow:hidden;background:#2a2a2a;color:#fff;padding:5.6cqi 5.6cqi 4.6cqi;display:flex;flex-direction:column}
.wl .wc-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s ease}
.wl .wc:hover .wc-img{transform:scale(1.05)}
.wl .wc-ban::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(10,10,12,.78) 0%,rgba(10,10,12,.5) 52%,rgba(10,10,12,.12) 100%),linear-gradient(0deg,rgba(10,10,12,.55) 0%,rgba(10,10,12,0) 38%)}
.wl .wc-ban>*:not(.wc-img){position:relative;z-index:1}
.wl .wc-badge{align-self:flex-start;display:inline-flex;align-items:center;gap:7px;background:#fff;color:#8F1A24;border-radius:999px;padding:6px 13px 6px 11px;font-size:12px;font-weight:700;letter-spacing:-.01em}
.wl .wc-badge svg{width:10px;height:10px}
.wl .wc-hl{margin:3.4cqi 0 0;font-family:"Plus Jakarta Sans",Figtree,sans-serif;max-width:88%}
.wl .wc-hl span{display:block;font-size:max(13px,3.5cqi);font-weight:700;line-height:1.3;letter-spacing:-.01em}
.wl .wc-hl b{display:block;margin-top:1.2cqi;font-size:max(20px,6.4cqi);font-weight:700;line-height:1.18;letter-spacing:-.02em;color:#fff;text-wrap:balance}.wl .wc-hl em{font-style:normal;color:#FFD231}
.wl .wc-strip{margin-top:auto;align-self:flex-start;max-width:100%;display:flex;align-items:center;gap:10px;padding:7px 12px 7px 7px;border-radius:10px;background:rgba(18,18,20,.62);border:1px solid rgba(255,255,255,.14);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
.wl .wc-logo{flex:none;display:flex;align-items:center;height:26px;padding:0 8px;border-radius:6px;background:#fff}.wl .wc-logo img{height:13px;width:auto}
.wl .wc-who{min-width:0;font-size:11px;line-height:1.3;color:#d4d4d4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.wl .wc-who b{display:block;color:#fff;font-size:12px;font-weight:700}
.wl .wc-day{flex:none;padding-left:10px;border-left:1px solid rgba(255,255,255,.22);font-size:11px;line-height:1.3;font-weight:700;color:#fff}
.wl .wc-b{display:flex;flex-direction:column;flex:1;padding:22px 6cqi 24px}
.wl .wc-count{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;border-radius:999px;background:#F5F5F5;color:#333;padding:7px 14px;font-size:11.5px;font-weight:700;letter-spacing:.04em;text-transform:uppercase}
.wl .wc-count svg{width:12px;height:12px;color:#666}
.wl .wc h3{margin-top:14px;font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:max(17px,4.2cqi);font-weight:700;line-height:1.3;letter-spacing:-.015em;color:#333;text-wrap:balance}
.wl .wc-meta{margin:16px 0 0;display:grid;grid-template-columns:1fr 1fr;border-radius:18px;background:#F5F5F5;padding:14px 0}
.wl .wc-meta div{min-width:0;padding:0 16px}.wl .wc-meta div+div{border-left:1px solid #e3e3e3}
.wl .wc-meta dt{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#666}
.wl .wc-meta dd{margin:4px 0 0;display:flex;flex-wrap:wrap;align-items:center;gap:2px 8px;font-size:max(14px,3.3cqi);font-weight:700;color:#333;letter-spacing:-.01em}
.wl .wc-meta dd.dt{display:block;font-size:12.5px;font-weight:500;color:#666;line-height:1.35}.wl .wc-meta dd.dt b{display:block;font-size:max(14px,3.5cqi);font-weight:700;color:#333}
.wl .wc-meta dd.sp{display:block;font-size:12.5px;font-weight:500;color:#666;line-height:1.35}.wl .wc-meta dd.sp b{display:block;font-size:14px;font-weight:700;color:#333}
.wl .wc-btn{margin-top:auto;display:flex;align-items:center;justify-content:center;gap:8px;height:50px;border-radius:999px;background:#BE2330;color:#fff;font-weight:700;font-size:16px;transition:background .2s,box-shadow .2s}
.wl .wc-meta{margin-bottom:18px}
.wl .wc-btn:hover{background:#EE2C3C;box-shadow:0 10px 22px -10px rgba(190,35,48,.7)}
.wl .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media(prefers-reduced-motion:reduce){.wl .wc,.wl .wc-img{transition:none}.wl .wc:hover .wc-img{transform:none}}
.wl .side{position:sticky;top:24px;display:flex;flex-direction:column;gap:16px}
.wl .stats{border-radius:16px;overflow:hidden;background:var(--ink);color:#fff}
.wl .stats-h{display:flex;align-items:center;justify-content:space-between;padding:18px 20px;background:var(--r)}
.wl .stats-h b{font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:15px;font-weight:600}
.wl .stats-h span{font-size:12px;opacity:.9}
.wl .stats dl{display:grid;grid-template-columns:1fr 1fr;margin:0}
.wl .stats dl div{padding:16px 20px;border-top:1px solid rgba(255,255,255,.1)}
.wl .stats dl div:nth-child(odd){border-right:1px solid rgba(255,255,255,.1)}
.wl .stats dt{font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:24px;font-weight:600;letter-spacing:-.02em}
.wl .stats dd{margin:2px 0 0;font-size:12.5px;color:#bdbdbd;line-height:1.35}
.wl .vid{display:flex;align-items:center;gap:14px;padding:12px;border:1px solid var(--line);border-radius:16px;background:#fff;transition:border-color .2s}
.wl .vid:hover{border-color:var(--r)}
.wl .vid-t{position:relative;flex:none;width:112px;height:68px;border-radius:10px;overflow:hidden;background:#222}
.wl .vid-t img{width:100%;height:100%;object-fit:cover;opacity:.8}
.wl .vid-t i{position:absolute;inset:0;margin:auto;width:32px;height:22px;border-radius:6px;background:var(--r)}
.wl .vid-t i::after{content:"";position:absolute;left:12px;top:6px;border:5px solid transparent;border-left:9px solid #fff;border-right:0}
.wl .vid b{display:block;color:var(--ink);font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:15px;font-weight:600}
.wl .vid span{font-size:13.5px;font-weight:600;color:var(--r)}
.wl .reg{padding:22px 20px;border:1px solid var(--line);border-radius:16px;background:#fff;box-shadow:0 20px 40px -28px rgba(20,20,20,.25)}
.wl .reg h3{font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:20px;font-weight:600;letter-spacing:-.01em}
.wl .reg h3 em{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;color:var(--r);font-size:1.2em}
.wl .reg form{margin-top:16px;display:flex;flex-direction:column;gap:10px}
.wl .reg label span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.wl .reg input{width:100%;height:46px;border:1px solid #d9d2cb;border-radius:10px;padding:0 14px;font:inherit;font-size:15px;background:#fff;color:var(--ink)}
.wl .reg input:focus{outline:none;border-color:var(--r);box-shadow:0 0 0 3px rgba(238,44,60,.15)}
.wl .tel{display:flex;border:1px solid #d9d2cb;border-radius:10px;overflow:hidden}
.wl .tel:focus-within{border-color:var(--r);box-shadow:0 0 0 3px rgba(238,44,60,.15)}
.wl .tel b{display:flex;align-items:center;padding:0 12px;background:#F7F3EF;font-size:14px;font-weight:600;border-right:1px solid #d9d2cb}
.wl .tel input{border:0;border-radius:0}.wl .tel input:focus{box-shadow:none}
.wl .reg .btn{justify-content:center;width:100%;height:50px;margin-top:4px;border:0;cursor:pointer;font-family:inherit}
.wl .reg .note{margin-top:2px;font-size:12.5px;color:var(--g6);text-align:center}
.wl .reg .msg{font-size:13px;color:#B5202C;text-align:center}
/* responsive */
@media(max-width:1279px){.wl .wrap{padding:0 40px}.wl .cols{grid-template-columns:minmax(0,1fr) 320px;gap:32px}.wl .b1,.wl .b3{right:-40px}.wl .b1{left:calc(30% + 40px)}.wl .b3{left:calc(62% + 40px)}.wl h1{font-size:80px}}
@media(max-width:1023px){.wl .hero .g{grid-template-columns:1fr;min-height:0}.wl .art{height:380px}.wl .txt{padding:48px 0 32px}.wl .cols{grid-template-columns:1fr}.wl .side{position:static}.wl .b1{left:30%}.wl .b3{left:62%}}
@media(max-width:767px){.wl .wrap{padding:0 16px}.wl .grid{grid-template-columns:1fr}.wl h1{font-size:58px}.wl h1 .k{font-size:.4em}.wl .sub{font-size:15.5px}.wl .btn{width:100%;justify-content:center}
.wl .art{height:300px}.wl .ph1{width:120px;height:160px;left:4%;top:18%}.wl .ph2{width:140px;height:186px;left:34%;top:8%}.wl .ph3{width:118px;height:156px;left:68%;top:24%}.wl .chip{left:6%;bottom:6%}.wl .dots{display:none}
.wl .main{padding:48px 0 64px}.wl h2{font-size:30px}.wl .wc{border-radius:24px}}
'''
html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Upcoming Study Abroad Webinars | Free Expert Talks | upGrad</title>
<meta name="description" content="Free live sessions on scholarships, admissions, visas and funding to study abroad. Join the 20K+ learners who started their journey here.">
<meta name="theme-color" content="#FFFFFF">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{fonts}
<link rel="stylesheet" href="assets/css/v3.css">
<style>{css}</style>
</head>
<body class="bg-white">
{header}
<main id="top" class="wl">
<section class="hero" aria-labelledby="wl-title"><div class="wrap"><div class="g">
  <div class="txt">
    <span class="tag"><b>UPCOMING</b><span>Webinars</span></span>
    <h1 id="wl-title"><span class="k"><span>Your study abroad questions,</span> <span>answered live by</span></span> <em>experts<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M3 14C70 5 180 3 297 10" fill="none" stroke="#EE2C3C" stroke-opacity=".38" stroke-width="5" stroke-linecap="round"/></svg></em></h1>
    <p class="sub">Free sessions on scholarships, admissions, visas and funding. Join the 20K+ learners who started their journey here.</p>
    <div class="cta"><a href="#webinars" class="btn">Explore Now {ARR}</a><p class="meta"><b>Free</b> · Live on Zoom · Expert Q&amp;A</p></div>
  </div>
  <div class="art" aria-hidden="true">
    <i class="b1"></i><i class="b2"></i><i class="b3"></i><i class="dots"></i>
    <figure class="ph ph1"><img src="assets/img/teen.jpg" alt=""></figure>
    <figure class="ph ph2"><img src="assets/img/campus.jpg" alt=""></figure>
    <figure class="ph ph3"><img src="assets/img/town.jpg" alt=""></figure>
    <div class="chip"><span class="av"><i style="background-image:url(assets/img/teen.jpg)"></i><i style="background-image:url(assets/img/campus.jpg)"></i><i style="background-image:url(assets/img/town.jpg)"></i></span><span><b>20K+</b><span>learners now studying abroad</span></span></div>
  </div>
</div></div></section>

<section class="main" id="webinars" aria-labelledby="wl-list"><div class="wrap"><div class="cols">
  <div>
    <span class="eb">Free expert talks</span>
    <h2 id="wl-list">Upcoming Study Abroad <em>Webinars</em></h2>
    <p class="lead">Pick a session, save your seat, and bring your questions for the live Q&amp;A.</p>
    <ul class="grid" role="list">
{cards}
    </ul>
  </div>
  <aside class="side" aria-label="About upGrad Abroad and registration">
    <div class="stats"><div class="stats-h"><b>upGrad Abroad</b><span>in numbers</span></div>
      <dl><div><dt>20K+</dt><dd>Learners enrolled</dd></div><div><dt>12+</dt><dd>Destination options</dd></div><div><dt>300+</dt><dd>Partner universities</dd></div><div><dt>₹100 Cr+</dt><dd>Awarded in scholarships</dd></div></dl></div>
    <a class="vid" href="#" aria-label="Hear from our learners: watch now"><span class="vid-t"><img src="assets/img/campus.jpg" alt=""><i></i></span><span><b>Hear from our learners</b><span>Watch Now ›</span></span></a>
    <div class="reg" id="register"><h3>Register for <em>free</em></h3>
      <form novalidate>
        <label><span>Full name</span><input name="name" autocomplete="name" placeholder="Full name" required></label>
        <label><span>Email</span><input name="email" type="email" autocomplete="email" placeholder="Email" required></label>
        <label class="tel"><b>+91</b><span>Phone number</span><input name="phone" type="tel" inputmode="numeric" autocomplete="tel-national" placeholder="Phone number" required></label>
        <button class="btn" type="submit">Register Now {ARR}</button>
        <p class="note">Free · Live on Zoom · Expert Q&amp;A</p>
        <p class="msg" role="status" hidden></p>
      </form>
    </div>
  </aside>
</div></div></section>
</main>
{footer}
<script>(function(){{var f=document.querySelector('.wl .reg form');if(!f)return;var m=f.querySelector('.msg');
f.addEventListener('submit',function(e){{e.preventDefault();var bad=[].slice.call(f.querySelectorAll('input')).filter(function(i){{return !i.value.trim()||(i.type==='email'&&!/^\\S+@\\S+\\.\\S+$/.test(i.value))}});
m.hidden=false;m.textContent=bad.length?'Please fill in your name, email and phone number.':'Registration is not connected in this design yet.';if(bad.length)bad[0].focus();}});}})();</script>
</body>
</html>
'''
open('webinars.html','w').write(html)
print('webinars.html', len(html))
