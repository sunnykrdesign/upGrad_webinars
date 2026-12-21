import re
src=open('/home/user/upGrad_webinars/option-1.html').read()
src=re.sub(r'<!-- design-switcher.*?<!-- /design-switcher -->\n?','',src,flags=re.S)
T=[("Spot the scholarships you qualify for","Merit, need-based, country and university-specific.",'<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>'),
 ("Write an application that wins funding","SOPs, essays and LORs that stand out.",'<path d="M4 20h4L19 9l-4-4L4 16v4z"/><path d="M13.5 6.5l4 4"/>'),
 ("Never miss a deadline","A clear timeline for upcoming intakes.",'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 3v4M16 3v4M4 10h16"/>'),
 ("Stack your funding smartly","Combine scholarships, assistantships and loans.",'<path d="M12 4l8 4-8 4-8-4 8-4z"/><path d="M4 12l8 4 8-4M4 16l8 4 8-4"/>')]
def ic(p,c="ic"): return f'<svg class="{c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
ARR='<svg class="ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
W='<div class="wrap">';EB='<span class="eb">Key Takeaways</span>';H2="What you'll walk away with"
CTA=f'<a href="#register" data-register class="btn">Save my seat {ARR}</a>'
V={}
# A — card overlapping the hero (Intercom / Wise feature cards)
li=''.join(f'<li><span class="it">{ic(p)}</span><h3>{t}</h3><p>{d}</p></li>' for t,d,p in T)
V['a']=('Overlapping card','''<style>
.o1 .nm{bottom:84px}.ka{background:#fff;padding:0 0 72px}.ka .card{position:relative;z-index:4;margin-top:-56px;background:#fff;border-radius:24px;box-shadow:0 30px 60px -24px rgba(20,20,20,.22),0 0 0 1px #eee;padding:40px 44px}
.ka .hd{display:flex;justify-content:space-between;align-items:end;gap:24px}.ka h2{font-size:34px;font-weight:700;letter-spacing:-.025em;margin-top:8px}
.ka ul{margin-top:32px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0}.ka li{padding:0 28px}.ka li:first-child{padding-left:0}.ka li+li{border-left:1px solid #eee}.ka li:last-child{padding-right:0}
.ka .it{width:56px;height:56px;border-radius:16px;background:var(--pk);color:var(--r);display:grid;place-items:center;transition:background .2s,color .2s}.ka .ic{width:26px;height:26px}.ka li:hover .it{background:var(--r);color:#fff}
.ka h3{margin-top:20px;font-size:18px;font-weight:600;line-height:1.3}.ka p{margin-top:6px;font-size:15px;color:var(--g6)}
@media(max-width:1023px){.ka ul{grid-template-columns:1fr 1fr;gap:28px 0}.ka li:nth-child(3){padding-left:0;border-left:0}}
@media(max-width:767px){.o1 .nm{bottom:52px}.ka .card{margin-top:-28px;padding:28px 20px;border-radius:20px}.ka .hd{display:block}.ka .hd .btn{margin-top:18px}.ka h2{font-size:28px}.ka ul{grid-template-columns:1fr;gap:0;margin-top:20px}.ka li,.ka li+li{display:grid;grid-template-columns:48px 1fr;column-gap:16px;padding:18px 0;border-left:0;border-top:1px solid #eee}.ka .it{width:48px;height:48px;grid-row:span 2}.ka h3{margin-top:0;font-size:16px}.ka p{grid-column:2;font-size:14px}}
</style>'''+f'<section id="takeaways" class="ka">{W}<div class="card"><div class="hd"><div>{EB}<h2>{H2}</h2></div>{CTA}</div><ul role="list">{li}</ul></div></div></section>')
# B — dark tile grid (Railway)
li=''.join(f'<li><span class="ck">{CK}</span><h3>{t}</h3><p>{d}</p></li>' for t,d,_ in T)
V['b']=('Dark tile grid','''<style>
.kb{background:var(--ink);color:#fff;padding:88px 0}.kb .g{display:grid;grid-template-columns:5fr 7fr;gap:64px;align-items:center}
.kb .eb{color:#FF8A95}.kb h2{font-size:44px;line-height:1.08;font-weight:700;letter-spacing:-.03em;margin-top:10px}.kb .lead{margin-top:16px;color:#a9a9a9;font-size:17px;max-width:32ch}
.kb .btn{margin-top:28px}.kb ul{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:12px;border:1px solid #2c2c2c;border-radius:22px;background:#181818}
.kb li{background:#202020;border:1px solid #2e2e2e;border-radius:14px;padding:26px 24px;transition:border-color .2s,transform .2s}.kb li:hover{border-color:var(--r);transform:translateY(-2px)}
.kb .ck{width:30px;height:30px;border-radius:50%;border:1.5px solid var(--r);color:#FF8A95;display:grid;place-items:center}.kb .ck svg{width:16px;height:16px}
.kb h3{margin-top:22px;font-size:18px;font-weight:600;line-height:1.3}.kb p{margin-top:6px;font-size:15px;color:#a5a5a5}
@media(max-width:1023px){.kb .g{grid-template-columns:1fr;gap:36px}}
@media(max-width:767px){.kb{padding:52px 0}.kb h2{font-size:30px}.kb .lead{font-size:15px}.kb ul{grid-template-columns:1fr;padding:8px;gap:8px;border-radius:18px}.kb li{padding:20px}.kb h3{margin-top:14px;font-size:16px}.kb p{font-size:14px}}
</style>'''+f'<section id="takeaways" class="kb">{W}<div class="g"><div>{EB}<h2>{H2}</h2><p class="lead">One evening, one expert, and a clear plan to fund your degree abroad.</p>{CTA}</div><ul role="list">{li}</ul></div></div></section>')
# C — journey timeline
steps=['Find','Apply','Plan','Fund']
li=''.join(f'<li><span class="dot">{ic(p)}</span><span class="st">Step {i+1} · {steps[i]}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d,p) in enumerate(T))
V['c']=('Journey timeline','''<style>
.kc{padding:80px 0;background:linear-gradient(180deg,#fff,#FCF0F1)}.kc .hd{display:flex;justify-content:space-between;align-items:end;gap:24px}
.kc h2{font-size:42px;font-weight:700;letter-spacing:-.03em;margin-top:10px;line-height:1.1}.kc .hd p{color:var(--g6);max-width:34ch;font-size:16px}
.kc ul{position:relative;margin-top:52px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px}
.kc ul::before{content:"";position:absolute;left:28px;right:calc((100% - 84px)/4 - 28px);top:28px;height:2px;background:repeating-linear-gradient(90deg,var(--r) 0 10px,transparent 10px 18px)}
.kc li{position:relative}.kc .dot{position:relative;z-index:1;width:56px;height:56px;border-radius:50%;background:#fff;border:2px solid var(--r);color:var(--r);display:grid;place-items:center;box-shadow:0 0 0 8px #fff}
.kc li:last-child .dot{background:var(--r);color:#fff}.kc .ic{width:24px;height:24px}
.kc .st{display:block;margin-top:22px;font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--r)}
.kc h3{margin-top:8px;font-size:19px;font-weight:600;line-height:1.3}.kc p{margin-top:6px;color:var(--g6);font-size:15px}
.kc .foot{margin-top:44px;display:flex;align-items:center;gap:20px}.kc .foot span{color:var(--g6);font-size:14px}
@media(max-width:767px){.kc{padding:52px 0}.kc .hd{display:block}.kc .hd p{margin-top:10px}.kc h2{font-size:30px}.kc ul{grid-template-columns:1fr;gap:28px;margin-top:32px}
.kc ul::before{left:27px;right:auto;top:28px;bottom:28px;width:2px;height:auto;background:repeating-linear-gradient(180deg,var(--r) 0 10px,transparent 10px 18px)}
.kc li{padding-left:76px;min-height:56px}.kc .dot{position:absolute;left:0;top:0;box-shadow:0 0 0 6px #fff}.kc .st{margin-top:0}.kc .foot{display:block}.kc .foot span{display:block;margin-top:12px;text-align:center}}
</style>'''+f'<section id="takeaways" class="kc">{W}<div class="hd"><div>{EB}<h2>{H2}</h2></div><p>The four steps from "where do I start?" to a funded offer letter.</p></div><ul role="list">{li}</ul><div class="foot">{CTA}<span>Free · Mon, 7 Dec · 7:30 PM IST</span></div></div></section>')
# D — photo + checklist split (Wise)
li=''.join(f'<li><span class="ck">{CK}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for t,d,_ in T)
V['d']=('Photo + checklist','''<style>
.kd{padding:88px 0;background:#fff}.kd .g{display:grid;grid-template-columns:5fr 6fr;gap:72px;align-items:center}
.kd .ph{position:relative;aspect-ratio:4/5;max-height:560px}.kd .ph::before{content:"";position:absolute;inset:28px -28px -28px 28px;background:var(--r);transform:skewX(-6deg);border-radius:6px}
.kd .ph img{position:relative;width:100%;height:100%;object-fit:cover;object-position:62% 30%;border-radius:20px}
.kd .ph .chip{position:absolute;left:-18px;bottom:32px;background:#fff;border-radius:14px;padding:14px 18px;box-shadow:0 16px 40px rgba(0,0,0,.18);font-size:14px;font-weight:600;display:flex;gap:10px;align-items:center}
.kd .chip i{width:10px;height:10px;border-radius:50%;background:var(--r)}
.kd h2{font-size:42px;line-height:1.08;font-weight:700;letter-spacing:-.03em;margin-top:10px}
.kd ul{margin-top:28px;display:flex;flex-direction:column}.kd li{display:flex;gap:18px;padding:22px 0;border-top:1px solid #eee}.kd li:last-child{border-bottom:1px solid #eee}
.kd .ck{flex:none;width:34px;height:34px;border-radius:50%;border:1.5px solid var(--r);color:var(--r);display:grid;place-items:center;transition:background .2s,color .2s}.kd .ck svg{width:17px;height:17px}.kd li:hover .ck{background:var(--r);color:#fff}
.kd h3{font-size:19px;font-weight:600;line-height:1.3}.kd p{margin-top:4px;font-size:15px;color:var(--g6)}.kd .btn{margin-top:32px}
@media(max-width:1023px){.kd .g{grid-template-columns:1fr;gap:56px}.kd .ph{max-width:460px;aspect-ratio:4/3}}
@media(max-width:767px){.kd{padding:52px 0}.kd .ph{margin-right:28px}.kd .ph .chip{left:12px;bottom:16px;font-size:13px}.kd h2{font-size:30px}.kd h3{font-size:16px}.kd p{font-size:14px}}
</style>'''+f'<section id="takeaways" class="kd">{W}<div class="g"><div class="ph"><img src="assets/img/hero.jpg" alt=""><span class="chip"><i></i>Live expert talk · Mon, 7 Dec</span></div><div>{EB}<h2>{H2}</h2><ul role="list">{li}</ul>{CTA}</div></div></div></section>')
old=re.search(r'<section id="takeaways" class="tk">.*?</section>',src,re.S).group(0)
for k,(name,v) in V.items():
    h=src.replace(old,v).replace('(Option 1)</title>',f'(Option 1{k.upper()})</title>')
    open(f'/home/user/upGrad_webinars/option-1{k}.html','w').write(h)
print('ok')
