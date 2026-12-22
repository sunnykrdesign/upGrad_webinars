"""Key Takeaways as four picture cards, written into option-1g.html in place.
Run from the repo root: python3 preview/takeaways-cards/build-takeaways-cards.py"""
PAGE='option-1g.html'
F='"Plus Jakarta Sans",Figtree,sans-serif'
SH='filter="url(#tkSh)"'

def t(x,y,s,size,fill='#17181C',a='start'): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{a}">{s}</text>'
def bar(x,y,w,f='#EAE4DD',h=6,c=''): return f'<rect{c and f" class={chr(34)}{c}{chr(34)}"} x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2:g}" fill="{f}"/>'
def tick(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EE2C3C"/><path d="M{x-r*.4:g} {y+r*.03:g}l{r*.28:g} {r*.3:g} {r*.55:g}-{r*.6:g}" fill="none" stroke="#fff" stroke-width="{r*.18:g}" stroke-linecap="round" stroke-linejoin="round"/>'

def scholarships():
    def row(c,y,l): return f'<g class="{c}"><g opacity=".72"><rect x="-116" y="{y}" width="232" height="50" rx="14" fill="#fff"/><circle cx="-88" cy="{y+25}" r="13" fill="#F6EEE6"/>{t(-66,y+22,l,12.5,"#605C58")}{bar(-66,y+30,74)}</g></g>'
    return row('up',-97,'Need-based')+row('dn',47,'Country-specific')+f'<g class="mn"><rect x="-138" y="-37" width="276" height="74" rx="18" fill="#fff" {SH}/><circle cx="-101" cy="0" r="21" fill="url(#tkRd)"/><g transform="translate(-101 -1) scale(1.12)" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cy="-3" r="6"/><path d="M-3.6 2.2-5 10 0 7l5 3-1.4-7.8"/></g>{t(-69,-4,"Merit scholarship",15.5)}<text class="s" x="-69" y="15" font-size="13" fill="#605C58">You qualify</text><g class="tk">{tick(110,0,12)}</g></g>'

def application():
    def sheet(c,r,x,l,a): return f'<g class="{c}"><g transform="translate({x} 8) rotate({r})"><rect x="-66" y="-84" width="132" height="172" rx="12" fill="#fff" {SH}/>{t(-52 if a=="start" else 52,-60,l,12.5,"#605C58",a)}'+''.join(bar(-52,-44+i*15,104) for i in range(8))+'</g></g>'
    lines=''.join(bar(-60,y,w) for y,w in ((-42,120),(-28,104),(30,120),(44,96),(58,112)))
    return sheet('fl',-11,-74,'Essay','start')+sheet('fr',11,74,'LOR','end')+f'<rect x="-78" y="-94" width="156" height="190" rx="14" fill="#fff" {SH}/>{t(-60,-62,"SOP",17)}{lines}<rect x="-66" y="-15" width="132" height="34" rx="8" fill="#FFE1E4"/>{bar(-58,-7,112,"#EE2C3C",6,"l1")}{bar(-58,6,66,"#EE2C3C",6,"l2")}<g class="pc"><g transform="translate(14 9) rotate(38)"><path d="M0 0-7.5-15h15z" fill="#F6D9B8"/><path d="M0 0-2.6-5.2h5.2z" fill="#17181C"/><path d="M-7.5-77h15v62h-15z" fill="#17181C"/><path d="M-7.5-77h5v62h-5z" fill="#33353B"/><path d="M-7.5-84h15v8h-15z" fill="#D9D3CC"/><path d="M-7.5-84v-5a5 5 0 0 1 5-5h5a5 5 0 0 1 5 5v5z" fill="#EE2C3C"/></g></g>'

def deadlines():
    pink={(2,2):'d1',(1,1):'d2',(0,5):'d3'};g=''
    for r in range(4):
        for c in range(7):
            x=-93+c*31;y=-28+r*31
            if (r,c)==(2,4): day=f'<g class="rd"><rect x="{x-14}" y="{y-14}" width="28" height="28" rx="9" fill="url(#tkRd)"/><path d="M{x-4.6:g} {y+.3:g}l3.2 3.4 6.2-6.8" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/></g>'
            else: day=f'<rect x="{x-10}" y="{y-10}" width="20" height="20" rx="7" fill="#F4EEE7"/>'+(f'<rect class="{pink[(r,c)]}" x="{x-10}" y="{y-10}" width="20" height="20" rx="7" fill="#FFC9CE"/>' if (r,c) in pink else '')
            g+=day
    rings=''.join(f'<rect x="{x-4}" y="-101" width="8" height="24" rx="4" fill="#17181C" stroke="#fff" stroke-width="2"/>' for x in (-60,60))
    return f'<rect x="-120" y="-88" width="240" height="184" rx="18" fill="#fff" {SH}/>{bar(-102,-66,64,"#17181C",8)}{bar(66,-66,14,"#E3DCD4",8)}{bar(86,-66,14,"#E3DCD4",8)}{rings}{g}<g class="bb"><path d="M-14-23h90a14 14 0 0 1 14 14 14 14 0 0 1-14 14H37l-6 7-6-7h-39a14 14 0 0 1-14-14 14 14 0 0 1 14-14z" fill="#17181C" {SH}/><g transform="translate(-9 -8.500) scale(.74)" fill="none" stroke="#FF8A95" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M-7 5c2-2 2-4 2-7a5 5 0 0 1 10 0c0 3 0 5 2 7zM-2 9h4"/></g>{t(4,-4.3,"Deadline",14,"#fff")}</g>'

def funding():
    o=''
    for c,l,x,y,f,e,k in (('s1','Loan',-112,52,'#17181C','#000','#fff'),('s2','Assistantship',-106,-6,'#FFC4CA','#F09AA3','#7A1019'),('s3','Scholarship',-109,-76,'#fff','#EBD3D5','#D3202E')):
        o+=f'<g class="{c}"><rect x="{x}" y="{y}" width="216" height="52" rx="15" fill="{e}"/><rect x="{x}" y="{y-7}" width="216" height="49" rx="15" fill="{f}"/>{t(x+108,y+23,l,16.5,k,"middle")}</g>'
    return o+'<g class="mv"><path d="M-40-93v-11M0-95v-14M40-93v-11" stroke="#fff" stroke-width="2.2" stroke-linecap="round" opacity=".75"/></g>'

CARDS=[('c1',scholarships,'Spot the scholarships you qualify for','Merit, <span>need-based,</span> country and <span>university-specific.</span>'),
('c2',application,'Write an application that wins funding','SOPs, essays and LORs that stand out.'),
('c3',deadlines,'Never miss a deadline','A clear timeline for upcoming intakes.'),
('c4',funding,'Stack your funding smartly','Combine scholarships, assistantships and loans.')]

CSS='''
/* Key Takeaways: four picture cards, title first and picture below */
.tkc{position:relative;background:#fff;color:#17181C;padding:72px 0}
.tkc .hd{display:flex;align-items:flex-end;justify-content:space-between;gap:40px}
.tkc .lb{display:block;font:600 16px/1.3 @F@;letter-spacing:.09em;text-transform:uppercase;color:#D3202E}
.tkc h2{margin:12px 0 0;font:500 42px/1.12 @F@!important;letter-spacing:-.03em;color:#17181C;text-wrap:balance}
.tkc .lead{margin:14px 0 0;font-size:18px;line-height:1.5;color:#605C58;text-wrap:balance}.tkc .btn{flex:none}
.tkc ul{list-style:none;margin:40px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.tkc li{container-type:inline-size;position:relative;overflow:hidden;height:408px;border-radius:24px}
.tkc .tx{padding:28px 22px 0}
.tkc h3{margin:0;font:600 22px/1.2 @F@;font-size:clamp(19px,8.5cqw,25px);letter-spacing:-.026em;text-wrap:balance}
.tkc li p{margin:10px 0 0;font-size:17px;line-height:1.5;text-wrap:balance}.tkc li p span{white-space:nowrap}
.tkc .pic{position:absolute;left:50%;bottom:-22px;width:310px;transform:translateX(-50%);display:block}
.tkc text{font-family:@F@;font-weight:600;letter-spacing:-.01em}.tkc text.s{font-family:Figtree,sans-serif;font-weight:400;letter-spacing:0}
.tkc .c1{background:linear-gradient(160deg,#FBF6F0,#F1E7DC)}.tkc .c1 p{color:#605C58}
.tkc .c2{background:linear-gradient(160deg,#FFEDEE,#FFCDD2)}.tkc .c2 p{color:#6B3A40}
.tkc .c3{background:linear-gradient(160deg,#2B2B2E,#17181C);color:#fff}.tkc .c3 p{color:#C9C9CC}
.tkc .c4{background:linear-gradient(150deg,#F2404F,#C91A2A);color:#fff}.tkc .c4 p{color:#fff}
@media(max-width:1439px){.tkc .tx{padding:28px 19px 0}}
@media(max-width:1279px){.tkc ul{gap:14px}.tkc li{height:372px}.tkc .tx{padding:24px 18px 0}.tkc li p{font-size:16px;margin-top:8px}.tkc .pic{width:260px;width:max(106cqw,236px);bottom:-16px}}
@media(max-width:1139px){.tkc ul{grid-template-columns:1fr 1fr;gap:16px}.tkc li{height:384px}.tkc .tx{padding:28px 26px 0}.tkc h3{font-size:25px}.tkc li p{font-size:17px}.tkc .pic{width:320px;bottom:-22px}}
@media(max-width:767px){.tkc{padding:44px 0}.tkc .hd{display:block}.tkc .lb{font-size:14.5px}.tkc h2{font-size:29px!important;margin-top:8px}.tkc .lead{font-size:16px;margin-top:9px}.tkc .btn{margin-top:20px}
.tkc ul{grid-template-columns:repeat(4,min(284px,78vw));gap:14px;margin:26px -16px 0;padding:0 16px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 16px;scrollbar-width:none}.tkc ul::-webkit-scrollbar{display:none}.tkc ul:focus-visible{outline:2px solid #EE2C3C;outline-offset:4px}
.tkc li{scroll-snap-align:start;height:372px}.tkc .tx{padding:24px 22px 0}.tkc h3{font-size:20px;font-size:clamp(18px,8cqw,22px)}.tkc li p{font-size:16px;margin-top:8px}.tkc .pic{width:296px;bottom:-18px}}
/* each picture plays once when its card scrolls into view, then stays still; pointing at a card replays only its main detail */
@media(prefers-reduced-motion:no-preference){
.tkc .pic [class]{transform-box:fill-box;transform-origin:center}.tkc .l1,.tkc .l2{transform-origin:0 50%!important}
.tkc.arm li:not(.seen) :is(.up,.dn,.mn,.tk,.fl,.fr,.l1,.l2,.pc,.d1,.d2,.d3,.rd,.bb,.s1,.s2,.s3,.mv){opacity:0}
.tkc .go{--e:cubic-bezier(.2,.8,.2,1);--p:cubic-bezier(.3,1.5,.5,1)}
.tkc .go .mn{animation:tkUp .6s var(--e) var(--d) both}.tkc .go .up{animation:tkDn .55s var(--e) calc(var(--d) + .25s) both}.tkc .go .dn{animation:tkUp .55s var(--e) calc(var(--d) + .25s) both}.tkc .go .tk{animation:tkPop .45s var(--p) calc(var(--d) + .7s) both}
.tkc .go .fl{animation:tkFl .7s var(--e) var(--d) both}.tkc .go .fr{animation:tkFr .7s var(--e) var(--d) both}.tkc .go .l1{animation:tkLn .45s linear calc(var(--d) + .7s) both}.tkc .go .l2{animation:tkLn .3s linear calc(var(--d) + 1.27s) both}.tkc .go .pc{animation:tkPc .87s linear calc(var(--d) + .7s) both}
.tkc .go .d1{animation:tkPop .4s var(--p) calc(var(--d) + .2s) both}.tkc .go .d2{animation:tkPop .4s var(--p) calc(var(--d) + .34s) both}.tkc .go .d3{animation:tkPop .4s var(--p) calc(var(--d) + .48s) both}.tkc .go .rd{animation:tkPop .5s var(--p) calc(var(--d) + .7s) both}.tkc .go .bb{animation:tkDn .5s var(--e) calc(var(--d) + .95s) both}
.tkc .go .s1{animation:tkDrop .5s var(--e) var(--d) both}.tkc .go .s2{animation:tkDrop .5s var(--e) calc(var(--d) + .22s) both}.tkc .go .s3{animation:tkDrop .6s var(--e) calc(var(--d) + .44s) both}.tkc .go .mv{animation:tkIn .4s ease calc(var(--d) + .75s) both}
.tkc .re .tk,.tkc .re .rd{animation:tkHit .5s var(--e)}.tkc .re .l1{animation:tkLn .45s linear both}.tkc .re .l2{animation:tkLn .3s linear .57s both}.tkc .re .pc{animation:tkPc .87s linear both}.tkc .re .bb{animation:tkHop .5s var(--e)}.tkc .re .s3{animation:tkHop .55s var(--e)}
@keyframes tkUp{from{opacity:0;transform:translateY(22px)}}@keyframes tkDn{from{opacity:0;transform:translateY(-16px)}}@keyframes tkDrop{from{opacity:0;transform:translateY(-46px)}}@keyframes tkIn{from{opacity:0}}
@keyframes tkPop{from{opacity:0;transform:scale(.4)}}@keyframes tkHit{40%{transform:scale(1.22)}}@keyframes tkHop{40%{transform:translateY(-9px)}}@keyframes tkLn{from{transform:scaleX(0)}}
@keyframes tkFl{from{opacity:0;transform:translateX(56px) rotate(11deg)}}@keyframes tkFr{from{opacity:0;transform:translateX(-56px) rotate(-11deg)}}
@keyframes tkPc{0%{transform:translate(-72px,-13px)}52%{transform:translate(40px,-13px)}66%{transform:translate(-72px,0)}100%{transform:none}}}
'''.replace('@F@',F)

JS='''<script>(function(){var s=document.querySelector('.tkc');if(!s||!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var c=[].slice.call(s.querySelectorAll('li'));s.classList.add('arm');
var o=new IntersectionObserver(function(es){var n=0;es.forEach(function(e){if(!e.isIntersecting)return;o.unobserve(e.target);e.target.style.setProperty('--d',(n++*.14)+'s');e.target.classList.add('seen','go');setTimeout(function(){e.target.classList.remove('go')},2600)})},{threshold:.45});
c.forEach(function(x){o.observe(x);x.addEventListener('pointerenter',function(e){if(e.pointerType!=='mouse'||!x.classList.contains('seen')||x.classList.contains('go')||x.classList.contains('re'))return;x.classList.add('re');setTimeout(function(){x.classList.remove('re')},950)})});})();</script>'''

AR='<svg class="ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
DEFS='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><filter id="tkSh" x="-30%" y="-30%" width="160%" height="180%"><feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#4A1A1E" flood-opacity=".14"/></filter><linearGradient id="tkRd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F2404F"/><stop offset="1" stop-color="#D3202E"/></linearGradient></defs></svg>'
LIST=''.join(f'<li class="{c}"><div class="tx"><h3>{a}</h3><p>{b}</p></div><svg class="pic" viewBox="-160 -115 320 230" aria-hidden="true">{p()}</svg></li>' for c,p,a,b in CARDS)
BLOCK=f'<style id="takeaways-cards">{CSS}</style><section id="takeaways" class="tkn tkc">{DEFS}<div class="wrap"><div class="hd"><div><span class="lb">Key Takeaways</span><h2>What you\'ll walk away with</h2><p class="lead">One evening, one expert, and a clear plan to fund your degree abroad.</p></div><a href="#register" data-register class="btn">Save my seat {AR}</a></div><ul role="list" aria-label="Key takeaways">{LIST}</ul></div></section>{JS}'

if __name__=='__main__':
    h=open(PAGE).read()
    i=next(h.index(f'<style id="{k}">') for k in ('takeaways-cards','takeaways-bento') if f'<style id="{k}">' in h)
    e=h.index('</script>',h.index('</section>',h.index('<section id="takeaways"',i)))+9
    open(PAGE,'w').write(h[:i]+BLOCK+h[e:]);print(PAGE,'takeaways cards',len(BLOCK))
