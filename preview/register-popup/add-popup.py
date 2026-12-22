"""Registration popup, built from the Figma file "Sign up / Login pop-up · Redesign":
the look comes from that file; the campus photo, text and fields come from "option D".
Safe to run again. Run from the repo root: python3 preview/register-popup/add-popup.py"""
import re
PAGES=['index.html','option-1b.html','option-1d.html','option-1e.html','option-1f.html','option-1g.html']
A='assets/img/popup/'
im=lambda n,s,c='':f'<img src="{A}{n}.svg" width="{s}" height="{s}" alt=""{" class="+chr(34)+c+chr(34) if c else ""}>'
err=lambda n,t:f'<span class="rp-err" id="rp-{n}-err" hidden>{im("error",14)}<span>{t}</span></span>'
def field(n,label,inp,msg,cls='',pre=''):
    return f'<div class="rp-f {cls}" data-f="{n}"><label for="rp-{n}">{label}</label><div class="rp-box">{pre}{inp}</div>{err(n,msg)}</div>'
IN=lambda n,ty,ac,ph,x='':f'<input id="rp-{n}" name="{n}" type="{ty}" autocomplete="{ac}" placeholder="{ph}" aria-describedby="rp-{n}-err" {x}>'
FLAG=f'<span class="rp-cc"><img src="{A}flag-in.svg" width="23" height="16" alt="India"><b>+91</b></span>'
def select(n,label,ph,opts,msg,up=''):
    li=''.join(f'<li role="option" id="rp-{n}-{i}" aria-selected="false" data-v="{o}">{o}{im("tick",16)}</li>' for i,o in enumerate(opts))
    return (f'<div class="rp-f rp-sel {up}" data-f="{n}"><label id="rp-{n}-l" for="rp-{n}">{label}</label><input type="hidden" name="{n}">'
     f'<button type="button" class="rp-box" id="rp-{n}" role="combobox" aria-haspopup="listbox" aria-expanded="false" aria-controls="rp-{n}-list" aria-labelledby="rp-{n}-l rp-{n}-v" aria-describedby="rp-{n}-err"><span class="rp-v" id="rp-{n}-v" data-ph="{ph}">{ph}</span>{im("chevron",18,"dn")}{im("chevron-up",18,"up")}</button>'
     f'<div class="rp-dim" hidden></div><div class="rp-menu" hidden><p>{label}</p><ul role="listbox" id="rp-{n}-list" aria-labelledby="rp-{n}-l">{li}</ul></div>{err(n,msg)}</div>')
IC=lambda p:f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
CAP=IC('<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11.500V16c3 2.600 9 2.600 12 0v-4.500M22 9v6"/>'); CHAT=IC('<path d="M4 5h16v11H10l-5 4v-4H4z"/>'); CAL=IC('<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>')
HTML=f'''<!-- register-popup --><div id="register" class="rp" hidden role="dialog" aria-modal="true" aria-labelledby="rp-t1"><div class="rp-card" data-step="details">
<div class="rp-top"><button type="button" class="rp-ib rp-close" data-close aria-label="Close">{im("close",20,"dk")}{im("close-m",22,"mb")}</button><img class="rp-logo" src="assets/img/upgrad-logo.png" alt="upGrad"></div>
<div class="rp-photo"><div><h2>Find the scholarship that takes you there.</h2><ul><li>{CAP}Scholarships you qualify for</li><li>{CHAT}Live Q&amp;A with an expert</li><li>{CAL}Mon, 7 Dec, 7:30 PM IST</li></ul></div></div>
<div class="rp-panel">
<form class="rp-step" data-s="details" data-demo novalidate><div class="rp-h"><h3 id="rp-t1">Enter your details <br>to <em>get started</em></h3></div>
<div class="rp-fields"><div class="rp-two">{field('name','Full Name',IN('name','text','name','e.g. Sunny Sharma'),'Full Name is required')}{field('phone','Mobile Number',IN('phone','tel','tel-national','10 digits','inputmode="numeric"'),'Enter a valid number','',FLAG)}</div>
{field('email','Email Address',IN('email','email','email','you@example.com'),'Enter a valid email')}
{select('qualification','Highest Qualification','Select qualification',['Completed Graduation','Completed Post Graduation','12th/Below','Pursuing Graduation'],'Select your highest qualification','rp-up')}
<div class="rp-more"><button type="button" class="rp-ref" aria-expanded="false" aria-controls="rp-ref">Have a Referral Code?</button><div class="rp-f" id="rp-ref" hidden><label for="rp-referral">Referral Code</label><div class="rp-box"><input id="rp-referral" name="referral" type="text" autocomplete="off" autocapitalize="characters" placeholder="Enter code"></div></div>
<label class="rp-wa"><input type="checkbox" name="whatsapp" checked><span>{im("check",18)}</span>Send me updates on WhatsApp</label></div></div><button type="submit" class="rp-btn">Get Started</button></form>
<div class="rp-step rp-done" data-s="done" hidden><span class="rp-ok">{im("success",28)}</span><div class="rp-h"><h3 id="rp-t2" tabindex="-1">You're all set!</h3><p>Your seat is saved. We'll send the joining link to <b class="rp-to"></b> before the session.</p></div><button type="button" class="rp-btn" id="add-cal">Add to Calendar</button></div>
</div></div></div><!-- /register-popup -->'''
CSS='''<style id="register-popup">
.rp{position:fixed;inset:0;z-index:100;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(10,12,18,.58);-webkit-backdrop-filter:blur(5px);backdrop-filter:blur(5px);font-family:"CircularXX TT",Figtree,"Noto Sans",sans-serif;font-weight:400;letter-spacing:-.01em;color:#0f1720}
.rp[hidden],.rp [hidden]{display:none!important}.rp *{box-sizing:border-box}.rp img{max-width:none}
.rp-card{position:relative;display:flex;width:780px;min-height:536px;max-height:calc(100svh - 32px);padding:10px;background:#fff;border-radius:32px;overflow:hidden;box-shadow:0 40px 90px -30px rgba(5,8,25,.7)}
.rp-photo{position:relative;flex:0 0 320px;border-radius:24px;overflow:hidden;background:linear-gradient(rgba(20,8,8,0) 34%,rgba(20,8,8,.86) 80%),url(assets/img/hero.jpg) 51% 40%/auto 118%}
.rp-photo>div{position:absolute;left:24px;right:20px;bottom:26px;color:#fff}.rp-photo h2{margin:0 0 16px;font:500 24px/1.25 "CircularXX TT",Figtree,sans-serif;letter-spacing:-.01em;color:#fff}.rp-photo ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}.rp-photo li{display:flex;align-items:center;gap:10px;font-size:14px;line-height:20px;color:rgba(255,255,255,.94)}.rp-photo svg{width:19px;height:19px;flex:none}
.rp-panel{flex:1;min-width:0;padding:32px 36px 22px 40px;overflow-y:auto;scrollbar-width:none}.rp-panel::-webkit-scrollbar{display:none}
.rp-ib{position:absolute;z-index:2;top:31px;width:34px;height:34px;display:grid;place-items:center;border-radius:8px;transition:background .15s}.rp-ib::after{content:"";position:absolute;inset:-5px}.rp-ib:hover{background:#f3f3f3}.rp-close{right:28px}.rp .mb,.rp-logo{display:none}
.rp-step{display:flex;flex-direction:column;justify-content:space-between;min-height:100%;gap:18px}.rp-h{display:flex;flex-direction:column;gap:10px}.rp h3{margin:0;font:400 32px/38px "CircularXX TT",Figtree,sans-serif;letter-spacing:-.01em;color:#0a0a0a;outline:0}.rp-h p{margin:0;font-size:14px;line-height:18px;color:#3d3d3d}.rp-to{font-weight:500;color:#0a0a0a;overflow-wrap:anywhere}
.rp-f{position:relative;display:flex;flex-direction:column;gap:6px;min-width:0}.rp-f>label{align-self:flex-start;font-size:14px;line-height:18px;font-weight:500;color:#1a1a1a}
.rp-box{display:flex;align-items:center;gap:8px;width:100%;height:46px;padding:0 18px;border:1px solid #d6d6d6;border-radius:999px;background:#fff;overflow:hidden;font-size:14px;text-align:left;transition:border-color .15s}.rp-box:hover{border-color:#b5b5b5}
.rp-box:focus-within,.rp-box:focus-visible,.rp-box[aria-expanded="true"]{border-color:#0a0a0a;outline:0;box-shadow:0 0 0 3px rgba(10,10,10,.07)}
.rp-box input{flex:1;min-width:0;width:100%;height:100%;border:0;padding:0;background:none;font:inherit;letter-spacing:inherit;color:#0f1720;outline:0;text-overflow:ellipsis}.rp-box input::placeholder{color:#767e89;opacity:1}
.rp-box:has(.rp-cc){padding-left:0;gap:16px}.rp-cc{display:flex;align-items:center;gap:7px;height:100%;padding:0 12px 0 17px;border-right:1px solid #e3e3e3}.rp-cc b{font-weight:500}.rp-two .rp-box:has(.rp-cc){gap:12px;padding-right:12px}
.rp-f.bad .rp-box,.rp-f.bad .rp-box:focus-within{border-color:#e9293a}.rp-err{display:flex;align-items:center;gap:6px;font-size:12px;line-height:16px;font-weight:500;color:#dd1f2f}.rp-f .rp-err{position:absolute;left:18px;top:72px;white-space:nowrap}.rp-btn{display:flex;align-items:center;justify-content:center;gap:10px;width:100%;height:48px;flex:none;border-radius:999px;font-weight:500;transition:box-shadow .15s}
.rp-btn{background:linear-gradient(#EE2C3C,#DA202F) #EE2C3C;color:#fff;font-size:16px}.rp-btn:hover{background:linear-gradient(#F15663,#F15663);box-shadow:0 12px 40px rgba(190,35,48,.12)}.rp-btn:active{background:linear-gradient(#BE2330,#BE2330)}.rp-btn:disabled{background:#ededed;color:#767676;box-shadow:none;cursor:not-allowed}
.rp :is(.rp-btn,.rp-ib,.rp-ref):focus-visible{outline:2px solid #EE2C3C;outline-offset:2px}
.rp-fields{display:flex;flex-direction:column;gap:19px}.rp-two{display:grid;grid-template-columns:156px 1fr;gap:12px}.rp-sel .up,.rp-sel [aria-expanded="true"] .dn{display:none}.rp-sel [aria-expanded="true"] .up{display:block}.rp-v{flex:1;color:#767e89;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.rp-v.on{color:#0f1720}
.rp-menu{position:absolute;z-index:5;left:0;right:0;top:77px;padding:9px;border:1px solid #e3e3e3;border-radius:18px;background:#fff;box-shadow:0 12px 32px rgba(15,23,32,.14)}.rp-up .rp-menu{top:auto;bottom:76px}.rp-menu p{display:none}.rp-menu ul{list-style:none;margin:0;padding:0}
.rp-menu li{display:flex;align-items:center;justify-content:space-between;height:36px;padding:0 16px;border-radius:999px;font-size:14px;color:#0f1720;cursor:pointer}.rp-menu li img{visibility:hidden}.rp-menu li.cur{background:#f3f5f7}.rp-menu li[aria-selected="true"]{font-weight:500}.rp-menu li[aria-selected="true"] img{visibility:visible}
.rp h3 em{font-style:normal;color:#EE2C3C}.rp-more{display:flex;flex-direction:column;align-items:flex-start;gap:14px;margin-top:2px}.rp-more .rp-f{width:100%}.rp-ref{position:relative;font-size:14px;line-height:18px;font-weight:500;color:#0a0a0a;text-decoration:underline;text-underline-offset:3px;border-radius:4px}.rp-ref::after{content:"";position:absolute;inset:-7px -6px}.rp-wa{position:relative;align-self:flex-start;display:flex;align-items:center;gap:10px;font-size:14px;line-height:18px;font-weight:500;color:#6b6b6b;cursor:pointer}.rp-wa input{position:absolute;opacity:0;width:18px;height:18px;margin:0}.rp-wa span{width:18px;height:18px;flex:none;border-radius:6px;box-shadow:inset 0 0 0 1.5px #b5b5b5}.rp-wa span img{display:none}.rp-wa input:checked+span{background:#0a0a0a;box-shadow:none}.rp-wa input:checked+span img{display:block}.rp-wa input:focus-visible+span{outline:2px solid #EE2C3C;outline-offset:2px}
.rp-done{justify-content:center;gap:20px}.rp-ok{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:#e8f6ee}.rp-done .rp-btn{width:280px;max-width:100%}
@media(prefers-reduced-motion:no-preference){.rp:not([hidden]) .rp-card{animation:rpin .28s cubic-bezier(.2,.8,.3,1)}@keyframes rpin{from{opacity:0;transform:translateY(14px)}}}
/* phones and small tablets: full screen, as in the mobile frames; the photo becomes a strip */
@media(max-width:819px){.rp{padding:0;background:#fff;-webkit-backdrop-filter:none;backdrop-filter:none}.rp-card{flex-direction:column;width:100%;height:100svh;max-height:none;padding:0;border-radius:0;box-shadow:none;overflow-y:auto}
.rp-top{position:sticky;top:0;z-index:3;display:flex;align-items:center;gap:6px;flex:none;height:56px;padding:0 16px 0 8px;background:#fff;border-bottom:1px solid #ededed}.rp-ib{position:relative;inset:auto;width:40px;height:40px}.rp .dk{display:none}.rp .mb,.rp-logo{display:block}.rp-logo{height:22px;width:auto}
.rp-photo{flex:none;height:132px;margin:16px 16px 0;border-radius:20px;background:linear-gradient(rgba(20,8,8,0) 20%,rgba(20,8,8,.8)),url(assets/img/hero.jpg) 50% 22%/cover}.rp-photo>div{left:18px;right:18px;bottom:16px}.rp-photo h2{font-size:20px;margin:0 0 6px;max-width:250px}.rp-photo li:not(:last-child){display:none}.rp-photo li{font-size:13px;gap:8px}.rp-photo svg{width:16px;height:16px}
.rp-panel{flex:none;padding:20px 16px 32px;overflow:visible}.rp-more{gap:18px;margin-top:0}.rp-step{min-height:0;gap:24px;justify-content:flex-start}.rp-h{gap:8px}.rp h3{font-size:28px;line-height:34px}.rp-h p{line-height:20px}.rp-box{height:48px;font-size:16px}.rp-box .rp-cc{font-size:14px}.rp-f .rp-err{top:74px}
.rp-fields{gap:24px}.rp-two{grid-template-columns:1fr;gap:24px}.rp-done{padding-top:8px}.rp-done .rp-btn{width:100%}
.rp-dim{position:fixed;inset:0;z-index:9;background:rgba(10,12,18,.38)}.rp-menu,.rp-up .rp-menu{position:fixed;z-index:10;inset:auto 0 0 0;padding:18px 8px calc(16px + env(safe-area-inset-bottom));border:0;border-radius:24px 24px 0 0;box-shadow:none}.rp-menu::before{content:"";position:absolute;top:8px;left:calc(50% - 18px);width:36px;height:4px;border-radius:2px;background:#d6d6d6}.rp-menu p{display:block;margin:0;padding:10px 16px;font-size:18px;line-height:24px;font-weight:500;color:#0a0a0a}.rp-menu li{height:48px;font-size:16px}
.rp:has(.rp-menu:not([hidden])) .rp-top{z-index:1}}
@media(min-width:820px){.rp-top{display:contents}.rp-dim{display:none!important}}
</style>'''
JS=r'''<script id="register-popup-js">(function(){
var M=document.getElementById('register'),card=M.querySelector('.rp-card'),$=function(s,r){return (r||M).querySelector(s)},$$=function(s,r){return [].slice.call((r||M).querySelectorAll(s))};
var form=$('form'),done=$('.rp-done'),last=null,busy=false;
/* TODO before launch: send the registration to your CRM / webinar platform here. Until then nothing is stored or sent. */
function register(data){return Promise.resolve()}
var ok={phone:function(v){return /^[6-9]\d{9}$/.test(v)},email:function(v){return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim())},name:function(v){return v.trim().length>1},qualification:function(v){return !!v}};
var inp=function(n){return $('[name="'+n+'"]')};
function mark(n,good){var f=$('[data-f="'+n+'"]');f.classList.toggle('bad',!good);$('.rp-err',f).hidden=good;document.getElementById('rp-'+n).setAttribute('aria-invalid',String(!good))}
function open(e){if(e)e.preventDefault();last=document.activeElement;M.hidden=false;document.documentElement.style.overflow='hidden';var f=form.hidden?$('h3',done):matchMedia('(max-width:819px)').matches?$('.rp-close'):inp('name');setTimeout(function(){if(!M.hidden)f.focus({preventScroll:true})},60)}
function close(){closeMenus();M.hidden=true;document.documentElement.style.overflow='';if(last)last.focus({preventScroll:true})}
document.querySelectorAll('[data-register]').forEach(function(b){b.addEventListener('click',open)});$('[data-close]').addEventListener('click',close);
M.addEventListener('mousedown',function(e){if(e.target===M)close();else if(!e.target.closest('.rp-menu,.rp-sel>button'))closeMenus()});
document.addEventListener('keydown',function(e){if(M.hidden)return;if(e.key==='Escape'){if($('.rp-menu:not([hidden])'))closeMenus();else close()}
 if(e.key==='Tab'){var f=$$('button,input:not([type=hidden])').filter(function(x){return !x.disabled&&x.offsetParent!==null}),a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){z.focus();e.preventDefault()}else if(!e.shiftKey&&document.activeElement===z){a.focus();e.preventDefault()}}});
inp('phone').addEventListener('input',function(){var d=this.value.replace(/\D/g,'');if(d.length>10)d=d.replace(/^(91|0)/,'');this.value=d.slice(0,10)});
form.addEventListener('input',function(e){var n=e.target.name;if(ok[n]&&ok[n](e.target.value))mark(n,true)});
['name','phone','email'].forEach(function(n){inp(n).addEventListener('blur',function(){if(this.value)mark(n,ok[n](this.value))})});
$('.rp-ref').addEventListener('click',function(){this.setAttribute('aria-expanded','true');this.hidden=true;$('#rp-ref').hidden=false;inp('referral').focus()});
/* dropdown (a bottom sheet on phones) */
function closeMenus(){$$('.rp-sel').forEach(function(s){$('.rp-menu',s).hidden=true;$('.rp-dim',s).hidden=true;var b=$('button',s);b.setAttribute('aria-expanded','false');b.removeAttribute('aria-activedescendant')})}
$$('.rp-sel').forEach(function(s){var b=$('button',s),L=$$('li',s),h=$('input',s),v=$('.rp-v',s),cur=-1;
 function hi(i){cur=(i+L.length)%L.length;L.forEach(function(l,k){l.classList.toggle('cur',k===cur)});b.setAttribute('aria-activedescendant',L[cur].id)}
 function show(){closeMenus();$('.rp-menu',s).hidden=false;$('.rp-dim',s).hidden=false;b.setAttribute('aria-expanded','true');hi(Math.max(0,L.findIndex(function(l){return l.dataset.v===h.value})))}
 function pick(l){h.value=l.dataset.v;v.textContent=l.dataset.v;v.classList.add('on');L.forEach(function(x){x.setAttribute('aria-selected',String(x===l))});mark(h.name,true);closeMenus();b.focus({preventScroll:true})}
 b.addEventListener('click',function(){b.getAttribute('aria-expanded')==='true'?closeMenus():show()});$('.rp-dim',s).addEventListener('click',closeMenus);
 L.forEach(function(l,i){l.addEventListener('click',function(){pick(l)});l.addEventListener('mousemove',function(){if(cur!==i)hi(i)})});
 b.addEventListener('keydown',function(e){var o=b.getAttribute('aria-expanded')==='true';if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();o?hi(cur+(e.key==='ArrowDown'?1:-1)):show()}else if(o&&(e.key==='Enter'||e.key===' ')){e.preventDefault();pick(L[cur])}else if(o&&e.key==='Tab')closeMenus()})});
form.addEventListener('submit',function(e){e.preventDefault();if(busy)return;var first=null;Object.keys(ok).forEach(function(n){var g=ok[n](inp(n).value);mark(n,g)});['name','phone','email','qualification'].some(function(n){if($('[data-f="'+n+'"]').classList.contains('bad')){first=document.getElementById('rp-'+n);return true}});if(first){first.focus();return}
 busy=true;var d={name:inp('name').value.trim(),phone:inp('phone').value,email:inp('email').value.trim(),qualification:inp('qualification').value,referral:inp('referral').value.trim(),whatsapp:inp('whatsapp').checked};
 register(d).then(function(){busy=false;$('h3',done).textContent="You're all set, "+d.name.split(/\s+/)[0]+'!';$('.rp-to').textContent=d.email;form.hidden=true;done.hidden=false;card.dataset.step='done';card.scrollTop=0;M.setAttribute('aria-labelledby','rp-t2');$('h3',done).focus({preventScroll:true})})});
if(location.hash==='#register')open();
/*CAL*/
})();</script>'''
for p in PAGES:
    t=open(p).read()
    if '<!-- register-popup -->' in t:
        t=re.sub(r'<!-- register-popup -->.*?<!-- /register-popup -->',lambda m:HTML,t,flags=re.S)
        cal=re.search(r"/\*CAL\*/(.*?)\n\}\)\(\);</script>",t,re.S).group(1)
        t=re.sub(r'<style id="register-popup">.*?</style>\n?','',t,flags=re.S); t=re.sub(r'<script id="register-popup-js">.*?</script>\n?','',t,flags=re.S)
    else:   # first run: swap out the old popup and its script, keep the calendar file code
        i=t.index('<div id="register"'); d=0
        for m in re.finditer(r'<div\b|</div>',t[i:]):
            d+=1 if m.group(0)!='</div>' else -1
            if d==0: j=i+m.end(); break
        t=t[:i]+HTML+t[j:]
        a=t.index("var modal=document.getElementById('register')"); c=t.index("document.getElementById('add-cal')"); e=t.index('var dets=')
        cal=t[c:e].rstrip(); t=t[:a]+t[e:]
    # drop the old popup's own styles (they would squeeze the new card)
    def tidy(m):
        s=re.sub(r'\n?/\* compact sign-up form \*/','',m.group(0)); s=re.sub(r'\n?(?:#register|#reg-form)[^{}]*\{[^{}]*\}','',s)
        return re.sub(r'\n?@media[^{}]*\{\s*\}','',s)
    t=re.sub(r'<style[^>]*>.*?</style>',tidy,t,flags=re.S)
    t=t.replace('</head>',CSS+'\n</head>',1)
    k=t.rindex('</body>'); t=t[:k]+JS.replace('/*CAL*/','/*CAL*/'+cal)+'\n'+t[k:]
    open(p,'w').write(t)
print('popup added to',len(PAGES),'pages')
