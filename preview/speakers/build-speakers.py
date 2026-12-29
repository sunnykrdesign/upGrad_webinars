"""The webinar page for one, two and three speakers, plus the picture templates for marketing.
Everything (pages, guide, templates) is drawn from the numbers in GEO, so they always agree.
Reads preview/speakers/webinar-page-base.html, the shared source of all three pages: edit the page there, then build.
Run from the repo root, after add-popup.py: python3 preview/speakers/build-speakers.py

The pages show a blank frame with the picture size in it. The size is the same for any number of speakers, up to three.
To use real speakers: put the group picture in place of FRAME() and fill in SPK."""
import re, os
SRC=open('preview/speakers/webinar-page-base.html').read()
W,H=1400,1280                      # the picture, for any number of speakers: one file for computers, phones and the thank-you badge
COVER=410                          # bottom part of the picture that the names can cover, at any screen size
SIDE=40                            # keep people this far from the left and right edges
# per person: face centre x, top of head y, head height (top of head to chin), shoulder width
GEO={1:[(700,100,340,860)],
     2:[(400,120,300,640),(1000,120,300,640)],
     3:[(265,170,260,450),(700,100,280,560),(1135,170,260,450)]}
FRONT={1:0,2:0,3:1}                # who stands in front
FILE={1:'option-1g-1-speaker.html',2:'option-1g-2-speakers.html',3:'option-1g-3-speakers.html'}
SPK={1:[('Speaker name','Role, organisation')],**{n:[(f'Speaker name {i+1}','Role, organisation') for i in range(n)] for n in (2,3)}}

# ---------- neutral figures, for the templates and the picture guide only ----------
def person(cx,top,hh,sw,front,num=None):
    rx=hh*.37; chin=top+hh; sy=chin+hh*.34; nk=hh*.17; b='#D9D2CA' if front else '#C6BDB3'; f='#F1ECE6' if front else '#E3DCD4'
    h=sw/2; hip=h*.86
    body=(f'M{cx-nk:.0f} {chin-hh*.16:.0f}V{sy-hh*.1:.0f}C{cx-nk:.0f} {sy:.0f} {cx-h*.62:.0f} {sy+hh*.06:.0f} {cx-h*.8:.0f} {sy+hh*.2:.0f}'
          f'C{cx-h*.98:.0f} {sy+hh*.36:.0f} {cx-h:.0f} {sy+hh*.8:.0f} {cx-h:.0f} {H}H{cx+h:.0f}'
          f'C{cx+h:.0f} {sy+hh*.8:.0f} {cx+h*.98:.0f} {sy+hh*.36:.0f} {cx+h*.8:.0f} {sy+hh*.2:.0f}'
          f'C{cx+h*.62:.0f} {sy+hh*.06:.0f} {cx+nk:.0f} {sy:.0f} {cx+nk:.0f} {sy-hh*.1:.0f}V{chin-hh*.16:.0f}Z')
    lap=f'M{cx-nk*1.15:.0f} {sy-hh*.02:.0f}L{cx:.0f} {sy+hh*.62:.0f}L{cx+nk*1.15:.0f} {sy-hh*.02:.0f}'
    s=(f'<path d="{body}" fill="{b}" stroke="#fff" stroke-width="7"/><path d="{lap}" fill="{f}" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
       f'<path d="M{cx-nk:.0f} {chin-hh*.2:.0f}h{nk*2:.0f}v{hh*.2:.0f}a{nk:.0f} {nk*.9:.0f} 0 0 1-{nk*2:.0f} 0Z" fill="{f}"/>'
       f'<ellipse cx="{cx}" cy="{top+hh/2:.0f}" rx="{rx:.0f}" ry="{hh/2:.0f}" fill="{f}" stroke="#fff" stroke-width="7"/>')
    if num: s+=f'<text x="{cx}" y="{top+hh/2+hh*.15:.0f}" text-anchor="middle" font-family="CircularXX TT,Figtree,Arial,sans-serif" font-size="{hh*.42:.0f}" font-weight="500" fill="#8A8178">{num}</text>'
    return s
def people(n,nums=True,geo=None):
    g=geo or GEO[n]; o=[i for i in range(n) if i!=FRONT[n]]+[FRONT[n]]
    return ''.join(person(*g[i],i==FRONT[n],i+1 if nums and n>1 else None) for i in o)

# ---------- blank frames: they show where a picture goes and the exact size to make it ----------
PIC='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4.500" width="18" height="15" rx="2.500"/><circle cx="8.500" cy="9.500" r="1.600"/><path d="m3.500 17 5-4.500 3.500 3 3.500-3.500 5 4.500"/></svg>'
HOW=f'<!-- SPEAKER PICTURE. Replace the whole <div class="pframe"> below with: <img class="gp" src="your-file.webp" width="{W}" height="{H}" alt="Names of the speakers"> (WebP or PNG, transparent background, under 250 KB) -->'
# where="page": the full picture. where="badge": the badge on the thank-you page, which shows the top part of the same file
def FRAME(where='page'):
    note='Same width and height for any<br>number of speakers, up to three' if where=='page' else 'Same picture as the webinar page,<br>for up to three speakers'
    return f'{HOW}\n<div class="pframe" role="img" aria-label="Blank space for the speaker picture, {W} by {H} pixels"><p>{PIC if where=="page" else ""}<small>Speaker picture</small><b>{W} × {H} px</b><span>{note}</span></p></div>'
FRAME_CSS="""
/* blank picture frame (goes away with the real picture) */
.pframe{position:absolute;inset:0;display:grid;place-items:center;background:#FDFAF7;border:2px dashed #8A7F75;color:#17181C;text-align:center;line-height:1.3}
.pframe p{margin:0}.pframe svg{display:block;width:44px;height:44px;margin:0 auto 14px;color:#9A8F84}.pframe small{display:block;font-size:15px;color:#4c4a48}.pframe b{display:block;margin-top:2px;font-size:32px;font-weight:600;letter-spacing:-.025em;white-space:nowrap}.pframe p>span{display:block;margin-top:6px;font-size:15px;color:#4c4a48}
"""

# ---------- the page versions ----------
CSS='''<style id="speakers">'''+FRAME_CSS+'''.o1.n3:has(.pframe) .dots{display:none}.mz .pframe p{padding-bottom:84px}
/* .mz is the picture slot: one fixed shape, standing on the bottom edge of the hero */
.o1 .art .mz{position:absolute;z-index:2;bottom:0;right:-60px;width:min(700px,50vw);aspect-ratio:1400/1280}.o1 .art .mz .gp{position:absolute;inset:0;z-index:0;display:block;width:100%;height:100%;max-width:none;object-fit:contain;transform:none;filter:none}.o1 .mz .sps{z-index:1}
.o1.n3 .dots{left:2%;top:9%}.o1:is(.n1,.n2) .dots{left:-10%;top:20%}
.sps{list-style:none;margin:0;display:grid;background:#fff;border-left:4px solid var(--r);line-height:1.25}
.sps small{grid-column:1/-1;font-size:11px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:#D3202E}
.sps b{display:block;font-weight:600;overflow-wrap:anywhere}.sps li>span{display:block;margin-top:3px;color:var(--g6);text-wrap:balance}
.mz .sps{position:absolute;left:4.500%;right:4.500%;bottom:28px;gap:10px 0;padding:14px 0 15px;box-shadow:0 10px 30px rgba(0,0,0,.12)}
.mz .sps small,.mz .sps li{padding:0 14px 0 18px}.mz .sps li+li{border-left:1px solid #e9e2da}.mz .sps b{font-size:16px}.mz .sps li>span{font-size:13px}
.n2 .sps{grid-template-columns:repeat(2,minmax(0,1fr))}.n3 .sps{grid-template-columns:repeat(3,minmax(0,1fr))}
@media(min-width:1024px) and (max-width:1279px){.o1:is(.n1,.n2) .dots{display:none}}
@media(max-width:1279px){.o1 .art .mz{right:-76px;width:49vw}.mz .sps{bottom:20px}.mz .sps small,.mz .sps li{padding:0 10px 0 14px}.mz .sps b{font-size:15px}.mz .sps li>span{font-size:12.500px}}
/* tablets: the picture sits under the text, in the middle */
@media(min-width:768px) and (max-width:1023px){.o1:is(.n1,.n2,.n3) .art{height:520px}}
@media(max-width:1023px){.o1 .art .mz{right:auto;left:50%;transform:translateX(-50%);width:548px}.mz .sps b{font-size:16px}.mz .sps li>span{font-size:13px}.o1:is(.n1,.n2,.n3) .dots{left:3%;top:12%}}
/* one speaker: a compact name tag instead of the full row (phones keep the full width) */
@media(min-width:768px){.n1 .mz .sps{right:auto;min-width:300px;max-width:91%}.n1 .mz .sps b{font-size:18px}.n1 .mz .sps li>span{font-size:14px}}
/* phones: the same picture, plain, between the text and the date. The names card hangs from its lower edge,
   so it hides only the bottom strip of the picture, as it does on computers */
@media(max-width:767px){.ov.o1 .txt{display:contents}.ov.o1 .hero .g{padding:16px 0 26px}.o1 .tag{justify-self:start}.o1 h1{margin-top:14px}.ov.o1 .sub{margin-top:10px}
.o1:is(.n1,.n2,.n3) .art{--ph:256px;--pw:calc(var(--ph)*1.09375);display:block;order:1;position:relative;height:auto;margin:16px -16px 0}.ov.o1 #hero-facts{order:2;margin-top:16px}.ov.o1 .cd{order:3;margin-top:16px}
.o1 .art .mz{position:relative;left:auto;right:auto;bottom:auto;transform:none;width:var(--pw);aspect-ratio:auto;margin:0 auto}.o1 .art .mz :is(.pframe,.gp){position:relative;inset:auto;width:100%;height:var(--ph)}
.o1 .art .b1{left:auto;right:0;top:0;bottom:auto;width:48%;height:calc(var(--ph)*.62)}.o1 .art .b2{left:0;right:auto;top:calc(var(--ph)*.54);bottom:auto;width:32%;height:calc(var(--ph)*.46)}.o1 .art .b3{left:auto;right:0;top:calc(var(--ph)*.62);bottom:auto;width:24%;height:calc(var(--ph)*.38)}
.o1:is(.n1,.n2,.n3) .art .dots{display:block;left:12px;right:auto;top:14px;width:28px;height:98px;background-size:14px 14px}
.mz .pframe{border:0;background:#F3EDE6}.mz .pframe p{padding-bottom:44px}.pframe svg{width:34px;height:34px;margin-bottom:8px}.pframe small,.pframe p>span{font-size:13.5px}.pframe b{font-size:27px}.pframe p>span{margin-top:4px}
.mz .sps{position:relative;left:auto;right:auto;bottom:auto;width:calc(100vw - 32px);margin:-46px 0 0 calc((var(--pw) - 100vw + 32px)/2);padding:10px 0 11px;gap:7px 0;border-left-width:3px}
.mz .sps small{font-size:10px}.mz .sps small,.mz .sps li{padding:0 4px 0 11px}.mz .sps b{font-size:13.5px;letter-spacing:-.02em}.mz .sps li>span{margin-top:2px;font-size:12px;letter-spacing:-.01em}}
@media(max-width:767px) and (max-height:700px){.ov.o1 .hero .g{padding-top:12px}.o1 h1{margin-top:10px;font-size:clamp(29px,8.3vw,33px)}.ov.o1 .sub{margin-top:8px}.o1:is(.n1,.n2,.n3) .art{--ph:236px;margin-top:12px}}
@media(max-width:767px){.n1 .mz .sps b{font-size:16px}.n1 .mz .sps li>span{font-size:13px}}
@media(max-width:374px){.mz .sps b{font-size:13px}.mz .sps li>span{font-size:11.5px}}
</style>
'''
def page(n):
    t=SRC; w={1:'one',2:'two',3:'three'}[n]; s='' if n==1 else 's'
    li=''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in SPK[n])
    def r(pat,new):
        nonlocal t
        t,c=re.subn(pat,lambda m:new,t,flags=re.S); assert c==1,(c,pat)
    r(r'<div class="ov o1">',f'<div class="ov o1 n{n}">')
    r(r'<div class="spm" aria-hidden="true">.*?</div></div>\n','')  # the source page's small phone card
    r(r'<img src="assets/img/speaker-cutout.webp" alt="Portrait of the speaker"><div class="nm">.*?</div></aside>',f'<div class="mz">{FRAME()}<ul class="sps" aria-label="Speaker{s}"><li style="display:contents"><small aria-hidden="true">Know your speaker{s}</small></li>{li}</ul></div></aside>')
    if n==1: r(r'Ask our experts directly','Ask our expert directly')
    else:  # words in the source page that say "one expert"
        r(r'aria-label="Know your speaker"','aria-label="Know your speakers"')
        r(r'ask an expert your questions',f'ask our experts your questions')
        r(r'One evening, one expert,',f'One evening, {w} experts,')
        r(r'the expert will show you',f'the experts will show you'); r(r'Live Q&amp;A with an expert',f'Live Q&amp;A with {w} experts')
        t=re.sub(r'(href="#speaker"[^>]*>\s*)Speaker(\s*<)',r'\1Speakers\2',t)
    t,c=re.subn(r'\(Option 1G\)</title>',f'(Option 1G, {w} speaker{s})</title>',t); assert c==1
    t=t.replace('</head>',CSS+'</head>',1)
    f=FILE[n]
    if os.path.exists(f):  # keep the review switcher that add-switcher.py put in
        old=re.search(r'<!-- design-switcher.*?<!-- /design-switcher -->\n',open(f).read(),re.S)
        if old: k=t.rindex('</body>'); t=t[:k]+old.group(0)+t[k:]
    open(f,'w').write(t)

# ---------- template drawings: the same figures with the guides on top ----------
def guides(n,label=True):
    C=COVER; q=f'font-family="CircularXX TT,Figtree,Arial,sans-serif" font-size="40" font-weight="500"'
    s=f'<rect x="3" y="3" width="{W-6}" height="{H-6}" fill="none" stroke="#EE2C3C" stroke-width="6"/>'
    s+=f'<path d="M{SIDE} 0V{H}M{W-SIDE} 0V{H}" stroke="#EE2C3C" stroke-width="3" stroke-dasharray="6 14" opacity=".7"/>'
    s+=f'<rect x="40" y="{H-C}" width="{W-80}" height="{C-8}" fill="url(#h{n})" stroke="#17181C" stroke-width="4" stroke-dasharray="18 12"/>'; tx,ty=74,H-C+C//2-10
    for cx,top,hh,sw in GEO[n]:
        s+=f'<ellipse cx="{cx}" cy="{top+hh/2:.0f}" rx="{hh*.42:.0f}" ry="{hh*.55:.0f}" fill="none" stroke="#EE2C3C" stroke-width="6" stroke-dasharray="20 13"/>'
    if label:
        t='Names go here. No faces or hands.'
        s+=f'<rect x="{tx}" y="{ty-50}" width="{len(t)*19.6+44:.0f}" height="76" rx="10" fill="#17181C"/><text x="{tx+22}" y="{ty}" {q} fill="#fff">{t}</text>'
    return f'<defs><pattern id="h{n}" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="22" height="22" fill="#fff" fill-opacity=".62"/><path d="M0 0V22" stroke="#17181C" stroke-width="3" opacity=".28"/></pattern></defs>'+s
def template(n):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><g id="example-people">{people(n)}</g><g id="guides-hide-before-export">{guides(n)}</g></svg>'

if __name__=='__main__':
    for n in (1,2,3): page(n)
    os.makedirs('assets/speaker-templates',exist_ok=True)
    for n in (1,2,3): open(f'assets/speaker-templates/speaker-template-{n}.svg','w').write(template(n))
    print('speaker pages and templates built')
