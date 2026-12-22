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
fonts='<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;600&display=swap" rel="stylesheet">'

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
# Sample speakers and registration counts, in the same order as W. Realistic-looking design data only:
# these are not real people or real numbers. Replace them with the confirmed speakers and live counts.
SPK=[("Ananya Rao","Senior Admissions Counsellor"),("Rohit Mehra","Study Abroad Finance Expert"),("Priya Nair","Europe Admissions Lead"),
     ("Karan Malhotra","Head of Admissions"),("Sneha Kapoor","Career Outcomes Advisor"),("Arjun Sethi","UK Admissions Specialist"),
     ("Meghna Joshi","SOP &amp; Applications Coach"),("Vikram Bhatia","Education Loan Advisor"),("Nidhi Sharma","Visa &amp; Immigration Expert")]
TOPIC=['Scholarships','Funding','Admissions','Admissions','Careers &amp; work','Admissions','Admissions','Funding','Careers &amp; work']
COUNT=["1,240","980","860","1,530","720","640","1,110","590","470"]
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
    return f'''<li class="wc{" feat" if i==0 else ""}" data-t="{TOPIC[i]}" data-i="{i+1}">
  <div class="wc-ban" aria-hidden="true">
    <img class="wc-img" src="assets/img/{img}.jpg" alt="" loading="lazy" style="object-position:{pos}">
    <span class="wc-badge">{SPARK}Free Expert Talk</span>
    <p class="wc-hl"><span>{line}</span><b>{pre}<em>{hi}</em>{(" "+post) if post else ""}</b></p>
    <div class="wc-strip"><span class="wc-logo"><img src="assets/img/upgrad-logo.png" alt="" width="784" height="201"></span><span class="wc-who"><b>Live on Zoom</b><span>Expert Q&amp;A</span></span><span class="wc-day">{pd}</span></div>
  </div>
  <div class="wc-b">
    <p class="wc-top"><span class="wc-count">{USR}{COUNT[i]} registered</span>{'<span class="wc-next">Next up</span>' if i==0 else ''}</p>
    <h3>{title}</h3>
    <dl class="wc-meta">
      <div><dt>Starts on</dt><dd class="dt"><b>{d}</b><span>{t_} IST</span></dd></div>
      <div><dt>Speaker</dt><dd class="sp"><b>{SPK[i][0]}</b><span>{SPK[i][1]}</span></dd></div>
    </dl>
    <a href="#register" class="wc-btn" data-i="{i+1}">Register Now {ARR}<span class="sr"> for {title}</span></a>
  </div>
</li>'''
FLT=''.join(f'<button type="button" aria-pressed="false" data-t="{x}">{x} <span>{TOPIC.count(x)}</span></button>' for x in ['Scholarships', 'Admissions', 'Funding', 'Careers &amp; work'])
OPTS=''.join(f'<option value="{i+1}">{w[4].replace("’","\u2019")} · {w[2]}</option>' for i,w in enumerate(W))
cards='\n'.join(card(i,w) for i,w in enumerate(W))
css='''
.wl{--cta:linear-gradient(180deg,#EE2C3C 0%,#DA202F 93.75%);--cta-hover:#F15663;--cta-shadow:0 12px 40px 0 rgba(190,35,48,.12);--r:#EE2C3C;--rd:#C91F2E;--ink:#141414;--g6:#5f5f5f;--line:#e7e0d8;--paper:#F7F3EF;color:var(--ink)}
.wl *{box-sizing:border-box}
.wl .wrap{max-width:1440px;margin:0 auto;padding:0 100px}
.wl .sans{font-family:"Plus Jakarta Sans",Figtree,sans-serif}
.wl .serif{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400}
.wl .btn{display:inline-flex;align-items:center;gap:10px;height:52px;padding:0 26px;border-radius:10px;background:#EE2C3C var(--cta);color:#fff;font-weight:600;font-size:16px;white-space:nowrap;transition:background .2s,box-shadow .2s}
.wl .btn:hover,.wl .wc-btn:hover{background:var(--cta-hover);box-shadow:var(--cta-shadow)}
.wl .ar{width:18px;height:18px;flex:none;transition:transform .2s}
.wl a:hover .ar{transform:translateX(3px)}
.wl .eb{display:inline-flex;align-items:center;gap:10px;font-size:12.5px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--r)}
.wl .eb::before{content:"";width:20px;height:2px;border-radius:2px;background:currentColor}
.wl :focus-visible{outline:2px solid var(--r);outline-offset:3px}
/* hero: the PDF banner layout, cream version (option K) */
.wl .hP .proof{position:absolute;z-index:3;left:50%;bottom:-12%;transform:translateX(-50%);margin:0;white-space:nowrap;display:flex;align-items:center;gap:12px;font-size:14px;font-weight:500;color:#333}
.wl .hP .proof b{font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:15px;font-weight:600;color:#141414}
.wl .hP .proof .av{display:flex}.wl .hP .proof .av i{width:30px;height:30px;border-radius:50%;border:2px solid #fff;background-size:cover;background-position:center;margin-left:-10px}.wl .hP .proof .av i:first-child{margin-left:0}
.wl .hP .cta{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px}.wl .hP .sub{line-height:1.5}.wl .hP h1,.wl .hP h1 .k{line-height:1.1}
.wl .hP{background:#fff;padding:24px 0 8px}
.wl .hP .card{position:relative;overflow:hidden;display:grid;grid-template-columns:1.15fr .85fr;gap:40px;align-items:center;border-radius:28px;padding:48px 56px;min-height:400px}
.wl .hP .txt{padding:0;position:relative;z-index:1}
.wl .hP .pl{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:7px 14px;font-size:12px;font-weight:600;letter-spacing:.1em;text-transform:uppercase}.wl .hP .pl i{width:7px;height:7px;border-radius:50%;background:currentColor}
.wl .hP h1{margin-top:20px;font-family:"Plus Jakarta Sans",sans-serif;font-weight:600;font-size:52px;line-height:1.06;letter-spacing:-.03em;max-width:17ch}
.wl .hP h1 .k{display:inline;font-size:1em;letter-spacing:-.03em}
.wl .hP h1 em{display:inline;font-style:normal;font-weight:inherit;letter-spacing:inherit;width:auto}
.wl .hP .sub{margin-top:16px;max-width:44ch;font-size:17px}
.wl .hP .cta{margin-top:26px}.wl .hP .btn{height:54px;border-radius:12px;padding:0 26px}
.wl .hP .meta{font-size:14px;font-weight:600}
.wl .hP .pics{position:relative;height:300px}
.wl .hP figure{position:absolute;margin:0;width:31%;border-radius:18px;overflow:hidden;border:4px solid rgba(255,255,255,.9);box-shadow:0 24px 40px -22px rgba(0,0,0,.55)}
.wl .hP figure img{display:block;width:100%;height:100%;object-fit:cover}
.wl .hP .p1{left:0;top:16%;height:68%}.wl .hP .p2{left:34%;top:0;height:76%;z-index:2}.wl .hP .p3{left:68%;top:22%;height:68%}



@media(max-width:1023px){.wl .hP .card{grid-template-columns:1fr;padding:36px 28px;gap:32px}.wl .hP .pics{height:260px}}
@media(max-width:767px){.wl .hP{padding:12px 0 0}.wl .hP .card{border-radius:22px;padding:28px 20px 32px}.wl .hP h1{font-size:34px}.wl .hP .sub{font-size:15px}.wl .hP .pics{height:210px}.wl .hP .proof{font-size:13px;gap:10px}.wl .hP .proof .av i{width:26px;height:26px}}
.wl .cK .card{background:#F7F3EF;color:#141414;border:1px solid #ece4dc}
.wl .cK .card::before{content:"";position:absolute;right:-60px;top:-60px;width:420px;height:420px;border-radius:50%;background:#FFD9DD}
.wl .cK .pics{z-index:1}.wl .cK .pl{background:#EE2C3C;color:#fff}.wl .cK h1{font-weight:600}.wl .cK h1 em{color:#EE2C3C}.wl .cK .sub{color:#5f5f5f}.wl .cK .meta{color:#5f5f5f}
.wl .cK figure{border-color:#fff}.wl .cK .p1{transform:rotate(-4deg)}.wl .cK .p3{transform:rotate(4deg)}
/* list + side panel */
.wl .main{padding:72px 0 88px;background:#fff}
.wl .lh{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:20px 32px}
.wl .flt{display:flex;flex-wrap:wrap;gap:8px}
.wl .flt button{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 14px 0 16px;border:1px solid var(--line);border-radius:999px;background:#fff;color:#333;font:inherit;font-size:14px;font-weight:600;cursor:pointer;transition:border-color .15s,background .15s,color .15s}
.wl .flt button span{min-width:22px;height:22px;padding:0 6px;border-radius:999px;background:#F5F5F5;color:#666;font-size:12px;display:inline-flex;align-items:center;justify-content:center}
.wl .flt button:hover{border-color:var(--r);color:var(--r)}
.wl .flt button[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:#fff}.wl .flt button[aria-pressed="true"] span{background:rgba(255,255,255,.18);color:#fff}
.wl .flt-n{margin:16px 0 0;font-size:14px;color:var(--g6);min-height:1px}
.wl .cols{margin-top:16px}
.wl .cols{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:48px;align-items:start}
.wl h2{margin-top:12px;font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-weight:500;font-size:40px;line-height:1.1;letter-spacing:-.025em}
.wl h2 em{font-style:normal;color:var(--r)}
.wl .lead{margin-top:10px;font-size:16px;color:var(--g6)}
.wl .grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
/* webinar card: built from the Figma card "2027 Intakes — Editable event card", sized with container units so it scales with the column */
.wl .wc{container-type:inline-size;cursor:pointer;display:flex;flex-direction:column;border:1px solid #e6e6e6;border-radius:30px;overflow:hidden;background:#fff;transition:transform .25s,box-shadow .25s}
.wl .wc:hover{transform:translateY(-4px);box-shadow:0 26px 48px -28px rgba(20,20,20,.35)}
.wl .wc-ban{position:relative;aspect-ratio:534/334;overflow:hidden;background:#2a2a2a;color:#fff;padding:5.6cqi 5.6cqi 4.6cqi;display:flex;flex-direction:column}
.wl .wc-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s ease}
.wl .wc:hover .wc-img{transform:scale(1.05)}
.wl .wc-ban::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(10,10,12,.78) 0%,rgba(10,10,12,.5) 52%,rgba(10,10,12,.12) 100%),linear-gradient(0deg,rgba(10,10,12,.55) 0%,rgba(10,10,12,0) 38%)}
.wl .wc-ban>*:not(.wc-img){position:relative;z-index:1}
.wl .wc-badge{align-self:flex-start;display:inline-flex;align-items:center;gap:7px;background:#fff;color:#8F1A24;border-radius:999px;padding:6px 13px 6px 11px;font-size:12px;font-weight:600;letter-spacing:-.01em}
.wl .wc-badge svg{width:10px;height:10px}
.wl .wc-hl{margin:2.6cqi 0 0;font-family:"Plus Jakarta Sans",Figtree,sans-serif;max-width:88%}
.wl .wc-hl span{display:block;font-size:max(13px,3.5cqi);font-weight:600;line-height:1.3;letter-spacing:-.01em}
.wl .wc-hl b{display:block;margin-top:.4cqi;font-size:max(20px,6.7cqi);font-weight:600;line-height:1.18;letter-spacing:-.02em;color:#fff;text-wrap:balance}.wl .wc-hl em{font-style:normal;color:#FFD231}
.wl .wc-strip{margin-top:auto;align-self:flex-start;max-width:100%;display:flex;align-items:center;gap:10px;padding:7px 12px 7px 7px;border-radius:10px;background:rgba(18,18,20,.62);border:1px solid rgba(255,255,255,.14);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px)}
.wl .wc-logo{flex:none;display:flex;align-items:center;height:26px;padding:0 8px;border-radius:6px;background:#fff}.wl .wc-logo img{height:13px;width:auto}
.wl .wc-who{min-width:0;font-size:11px;line-height:1.3;color:#d4d4d4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.wl .wc-who b{display:block;color:#fff;font-size:12px;font-weight:600}
.wl .wc-day{flex:none;padding-left:10px;border-left:1px solid rgba(255,255,255,.22);font-size:11px;line-height:1.3;font-weight:600;color:#fff}
.wl .wc-b{display:flex;flex-direction:column;flex:1;padding:22px 6cqi 24px}
.wl .wc-top{margin:0;display:flex;align-items:center;justify-content:space-between;gap:8px}.wl .wc-next{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#B5202C}.wl .wc-next::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--r);box-shadow:0 0 0 3px rgba(238,44,60,.18)}
.wl .wc-count{display:inline-flex;align-items:center;gap:8px;border-radius:999px;background:#F5F5F5;color:#333;padding:7px 14px;font-size:11.5px;font-weight:600;letter-spacing:.04em;text-transform:uppercase}
.wl .wc-count svg{width:12px;height:12px;color:#666}
.wl .wc h3{margin-top:14px;font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:max(17px,4.5cqi);font-weight:600;line-height:1.3;letter-spacing:-.015em;color:#333}
.wl .wc-meta{margin:16px 0 0;display:grid;grid-template-columns:minmax(0,37fr) minmax(0,63fr);border-radius:18px;background:#F5F5F5;padding:6px 0 22px}
.wl .wc-meta div{min-width:0;padding:0 16px}.wl .wc-meta div+div{border-left:1px solid #e3e3e3}
.wl .wc-meta dt{font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#666}
.wl .wc-meta dd{margin:4px 0 0;display:flex;flex-wrap:wrap;align-items:center;gap:2px 8px;font-size:max(14px,3.3cqi);font-weight:600;color:#333;letter-spacing:-.01em}
.wl .wc-meta dd.dt{display:block;font-size:12.5px;font-weight:500;color:#666;line-height:1.35}.wl .wc-meta dd.dt b{display:block;font-size:max(14px,3.5cqi);font-weight:600;color:#333}
.wl .wc-meta dd.sp{display:block;font-size:12.5px;font-weight:500;color:#666;line-height:1.35}.wl .wc-meta dd.sp span{display:block}.wl .wc-meta dd.sp b{display:block;font-size:14px;font-weight:600;color:#333}
.wl .wc-btn{margin-top:auto;display:flex;align-items:center;justify-content:center;gap:8px;height:50px;border-radius:999px;background:#EE2C3C var(--cta);color:#fff;font-weight:600;font-size:16px;transition:background .2s,box-shadow .2s}
.wl .wc-meta{margin-bottom:18px}
/* landscape cards: banner beside the details on tablet and desktop, one card per row */
@media(min-width:768px){.wl .grid{grid-template-columns:minmax(0,1fr)}.wl .wc{flex-direction:row;min-height:0}.wl .wc .wc-ban{container-type:inline-size;flex:0 0 54%;aspect-ratio:auto;min-height:340px;padding:5.6cqi 5.6cqi 4.6cqi}
.wl .wc .wc-b{container-type:inline-size;justify-content:center;padding:28px 32px}.wl .wc h3{font-size:22px}.wl .wc .wc-meta{grid-template-columns:auto minmax(0,1fr)}.wl .wc .wc-meta dd.dt b{font-size:16px;white-space:nowrap}}
.wl .one:has(.reg.pick){animation:pick 1.2s ease}@keyframes pick{0%,100%{box-shadow:0 20px 40px -28px rgba(20,20,20,.25)}30%{box-shadow:0 0 0 4px rgba(238,44,60,.35),0 20px 40px -28px rgba(20,20,20,.25)}}
.wl .reg select{width:100%;height:46px;border:1px solid #d9d2cb;border-radius:10px;padding:0 40px 0 14px;font:inherit;font-size:15px;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 6l4 4 4-4' fill='none' stroke='%23666' stroke-width='2'/%3E%3C/svg%3E") no-repeat right 14px center/14px;color:var(--ink);appearance:none;-webkit-appearance:none;cursor:pointer}
.wl .reg select:focus{outline:none;border-color:var(--r);box-shadow:0 0 0 3px rgba(238,44,60,.15)}
.wl-bar{position:fixed;z-index:30;left:0;right:0;bottom:0;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 16px calc(10px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid #e6e6e6;box-shadow:0 -10px 30px -18px rgba(0,0,0,.35);font-size:13px;color:var(--g6)}
.wl-bar b{color:var(--ink)}.wl .wl-bar .btn{width:auto;height:44px;padding:0 18px;font-size:15px}
.wl-bar[hidden]{display:none}@media(min-width:1024px){.wl-bar{display:none!important}}
main.wl~footer ul a{min-height:44px}
@media(max-width:1023px){main.wl~footer{padding-bottom:96px}}
.wl .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media(prefers-reduced-motion:reduce){.wl .one:has(.reg.pick){animation:none}.wl .wc,.wl .wc-img{transition:none}.wl .wc:hover .wc-img{transform:none}}
.wl .side{position:sticky;top:24px;display:flex;flex-direction:column;gap:16px}
/* side panel: one card holding the numbers, the video row and the form */
.wl .one{border:1px solid #e7e0d8;border-radius:20px;overflow:hidden;background:#fff;box-shadow:0 24px 48px -32px rgba(20,20,20,.3)}
.wl .nums{background:var(--ink);color:#fff;padding:18px 20px 16px}
.wl .nums-h{margin:0;display:flex;justify-content:space-between;align-items:baseline;font-size:12.5px;color:#a9a9a9}
.wl .nums-h b{font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:15px;font-weight:600;color:#fff}
.wl .nums dl{margin:12px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:14px 16px}
.wl .nums dt{font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:22px;font-weight:600;letter-spacing:-.02em;white-space:nowrap}
.wl .nums dd{margin:2px 0 0;font-size:12.5px;line-height:1.35;color:#bdbdbd}
.wl .vid{display:flex;align-items:center;gap:14px;padding:14px 20px;border-bottom:1px solid #efe7df}
.wl .vid-t{position:relative;flex:none;width:96px;height:60px;border-radius:10px;overflow:hidden}
.wl .vid-t img{width:100%;height:100%;object-fit:cover}
.wl .vid-t i{position:absolute;inset:0;margin:auto;width:30px;height:30px;border-radius:50%;background:rgba(255,255,255,.95);color:var(--r);display:flex;align-items:center;justify-content:center}
.wl .vid-t svg{width:12px;height:12px;margin-left:2px}
.wl .vid b{display:block;font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:15px;font-weight:600;color:var(--ink)}
.wl .vid span{font-size:13.5px;font-weight:600;color:var(--r)}.wl .vid:hover span span{text-decoration:underline}
.wl .reg{padding:20px 20px 18px}
.wl .reg h3{font-family:"Plus Jakarta Sans",Figtree,sans-serif;font-size:20px;font-weight:600;letter-spacing:-.01em}
.wl .reg h3 em{font-style:normal;color:var(--r)}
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
@media(max-width:1279px){.wl .wrap{padding:0 40px}.wl .cols{grid-template-columns:minmax(0,1fr) 320px;gap:32px}}
@media(max-width:1023px){.wl .cols{grid-template-columns:1fr}.wl .side{position:static}}
@media(max-width:767px){.wl .wrap{padding:0 16px}.wl .grid{grid-template-columns:1fr}.wl .btn{width:100%;justify-content:center}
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
<style>
@font-face{{font-family:"CircularXX TT";font-weight:400 450;font-style:normal;font-display:swap;src:local("CircularXX TT Book"),local("CircularXXTT-Book"),url("assets/fonts/CircularXXTT-Book.woff2") format("woff2")}}
@font-face{{font-family:"CircularXX TT";font-weight:500;font-style:normal;font-display:swap;src:local("CircularXX TT Medium"),local("CircularXXTT-Medium"),url("assets/fonts/CircularXXTT-Medium.woff2") format("woff2")}}
@font-face{{font-family:"CircularXX TT";font-weight:600 700;font-style:normal;font-display:swap;src:local("CircularXX TT Bold"),local("CircularXXTT-Bold"),url("assets/fonts/CircularXXTT-Bold.woff2") format("woff2")}}
:root{{--font-circular:"CircularXX TT","Circular XX","Figtree","Noto Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
</style>
<style>{css}</style>
</head>
<body class="bg-white">
{header}
<main id="top" class="wl">
<section class="hero hP cK" aria-labelledby="wl-title"><div class="wrap"><div class="card">
  <div class="txt"><span class="pl"><i></i>Upcoming webinars</span>
    <h1 id="wl-title"><span class="k">Your study abroad questions, answered live by</span> <em>experts</em></h1>
    <p class="sub">Free sessions on scholarships, admissions, visas and funding. Join the 20K+ learners who started their journey here.</p>
    <div class="cta"><a href="#webinars" class="btn">Explore Now {ARR}</a><p class="meta">Free · Live on Zoom · Expert Q&amp;A</p></div></div>
  <div class="pics" aria-hidden="true"><figure class="p1"><img src="assets/img/teen.jpg" alt=""></figure><figure class="p2"><img src="assets/img/campus.jpg" alt=""></figure><figure class="p3"><img src="assets/img/town.jpg" alt=""></figure>
    <p class="proof"><span class="av"><i style="background-image:url(assets/img/teen.jpg)"></i><i style="background-image:url(assets/img/campus.jpg)"></i><i style="background-image:url(assets/img/town.jpg)"></i></span><span><b>20K+</b> learners now studying abroad</span></p></div>
</div></div></section>

<section class="main" id="webinars" aria-labelledby="wl-list"><div class="wrap">
  <div class="lh"><div><span class="eb">Free expert talks</span>
    <h2 id="wl-list">Upcoming Study Abroad <em>Webinars</em></h2>
    <p class="lead">Pick a session, save your seat, and bring your questions for the live Q&amp;A.</p></div>
    <div class="flt" role="group" aria-label="Filter sessions by topic"><button type="button" aria-pressed="true" data-t="all">All <span>{len(W)}</span></button>{FLT}</div></div>
  <p class="flt-n" role="status" aria-live="polite"></p>
  <div class="cols"><div>
    <ul class="grid" role="list">
{cards}
    </ul>
  </div>
  <aside class="side" aria-label="About upGrad Abroad and registration">
    <div class="one"><div class="nums"><p class="nums-h"><b>upGrad Abroad</b><span>in numbers</span></p>
      <dl><div><dt>20K+</dt><dd>Learners enrolled</dd></div><div><dt>12+</dt><dd>Destination options</dd></div><div><dt>300+</dt><dd>Partner universities</dd></div><div><dt>₹100 Cr+</dt><dd>Awarded in scholarships</dd></div></dl></div>
    <a class="vid" href="#" aria-label="Hear from our learners: watch now"><span class="vid-t"><img src="assets/img/campus.jpg" alt=""><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg></i></span><span><b>Hear from our learners</b><span>Watch Now ›</span></span></a>
    <div class="reg" id="register"><h3>Register for <em>free</em></h3>
      <form novalidate>
        <label class="sel"><span>Session</span><select name="session"><option value="">All upcoming webinars</option>{OPTS}</select></label>
        <label><span>Full name</span><input name="name" autocomplete="name" placeholder="Full name" required></label>
        <label><span>Email</span><input name="email" type="email" autocomplete="email" placeholder="Email" required></label>
        <label class="tel"><b>+91</b><span>Phone number</span><input name="phone" type="tel" inputmode="numeric" autocomplete="tel-national" placeholder="Phone number" required></label>
        <button class="btn" type="submit">Register Now {ARR}</button>
        <p class="note">Free · Live on Zoom · Expert Q&amp;A</p>
        <p class="msg" role="status" hidden></p>
      </form>
    </div></div>
  </aside>
</div></div></section>
<div class="wl-bar" hidden><span><b>Free</b> · Live on Zoom</span><a href="#register" class="btn">Register for free {ARR}</a></div>
</main>
{footer}
<script>(function(){{var f=document.querySelector('.wl .reg form');if(!f)return;var m=f.querySelector('.msg'),sel=f.querySelector('select'),reg=document.getElementById('register'),
rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
function choose(i){{if(sel)sel.value=String(i||'');reg.scrollIntoView({{behavior:rm?'auto':'smooth',block:'center'}});reg.classList.remove('pick');void reg.offsetWidth;reg.classList.add('pick');setTimeout(function(){{var n=f.querySelector('input');n&&n.focus({{preventScroll:true}})}},rm?0:450);}}
document.querySelectorAll('.wl .wc').forEach(function(c){{c.addEventListener('click',function(e){{if(e.target.closest('a,button')&&!e.target.closest('.wc-btn'))return;e.preventDefault();choose(c.dataset.i);}});}});
var fb=[].slice.call(document.querySelectorAll('.wl .flt button')),cards=[].slice.call(document.querySelectorAll('.wl .wc')),fn=document.querySelector('.wl .flt-n');
fb.forEach(function(b){{b.addEventListener('click',function(){{var t=b.dataset.t,n=0;fb.forEach(function(x){{x.setAttribute('aria-pressed',String(x===b))}});cards.forEach(function(c){{var on=t==='all'||c.dataset.t===t;c.hidden=!on;if(on)n++;}});fn.textContent=t==='all'?'':'Showing '+n+' of '+cards.length+' sessions';}});}});
var bar=document.querySelector('.wl-bar');if(bar&&'IntersectionObserver' in window){{var seen={{}};var io=new IntersectionObserver(function(es){{es.forEach(function(e){{seen[e.target.id||'hero']=e.isIntersecting}});bar.hidden=!!(seen.hero||seen.register);}});io.observe(document.querySelector('.wl .hero'));io.observe(reg);bar.querySelector('a').addEventListener('click',function(e){{e.preventDefault();choose('');}});}}
f.addEventListener('submit',function(e){{e.preventDefault();var bad=[].slice.call(f.querySelectorAll('input')).filter(function(i){{return !i.value.trim()||(i.type==='email'&&!/^\\S+@\\S+\\.\\S+$/.test(i.value))}});
m.hidden=false;m.textContent=bad.length?'Please fill in your name, email and phone number.':'Registration is not connected in this design yet.';if(bad.length)bad[0].focus();}});}})();</script>
</body>
</html>
'''
open('webinars.html','w').write(html)
print('webinars.html', len(html))
