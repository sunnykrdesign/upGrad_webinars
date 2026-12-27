"""Two- and three-speaker versions of the webinar page, plus the picture guide and templates for marketing.
Everything (page, guide, templates) is drawn from the numbers in GEO, so they always agree.
Reads option-1g.html. Run from the repo root, after add-popup.py: python3 preview/speakers/build-speakers.py

To use real speakers: put the group picture in place of FIG(n) and fill in SPK."""
import re, os
SRC=open('option-1g.html').read()
SRC=re.sub(r'<!-- design-switcher.*?<!-- /design-switcher -->\n?','',SRC,flags=re.S)
W,H=1400,1280                      # the picture slot for two or three speakers
SIZE={1:(1280,1794),2:(W,H),3:(W,H)}  # one speaker keeps the tall shape option-1g.html already uses
COVER={1:734,2:410,3:410}          # bottom part of the picture that the names can cover, at any screen size
SIDE=40                            # keep people this far from the left and right edges
# per person: face centre x, top of head y, head height (top of head to chin), shoulder width
GEO={1:[(640,250,500,1100)],
     2:[(400,120,300,640),(1000,120,300,640)],
     3:[(265,170,260,450),(700,100,280,560),(1135,170,260,450)]}
FRONT={1:0,2:0,3:1}                # who stands in front
ORD={1:'One speaker',2:'Two speakers',3:'Three speakers'}
SPK={n:[(f'Speaker name {i+1}','Role, organisation') for i in range(n)] for n in (2,3)}

# ---------- neutral placeholder figures ----------
def person(cx,top,hh,sw,front,num=None,H=H):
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
    return ''.join(person(*g[i],i==FRONT[n],i+1 if nums and n>1 else None,SIZE[n][1]) for i in o)
FIG=lambda n:f'<svg class="gp" viewBox="0 0 {W} {H}" role="img" aria-label="Placeholder for a picture of {ORD[n].lower()}">{people(n)}</svg>'
FACE=lambda i:f'<svg viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" fill="#FFD9DD"/><path d="M14 100c0-24 14-33 36-33s36 9 36 33Z" fill="#C6BDB3"/><path d="M41 56h18v12a9 8 0 0 1-18 0Z" fill="#E3DCD4"/><ellipse cx="50" cy="42" rx="17.500" ry="23" fill="#F1ECE6"/><text x="50" y="49" text-anchor="middle" font-family="CircularXX TT,Figtree,Arial,sans-serif" font-size="19" font-weight="500" fill="#8A8178">{i+1}</text></svg>'

# ---------- the page versions ----------
CSS='''<style id="speakers">
/* .mz is the picture slot: one fixed shape, standing on the bottom edge of the hero */
.o1 .art .mz{position:absolute;z-index:2;bottom:0;right:-60px;width:min(700px,50vw);aspect-ratio:1400/1280}.o1 .mz .gp{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:contain;transform:none}
.o1.n3 .dots{left:2%;top:9%}.o1.n2 .dots{left:-10%;top:20%}
.sps{list-style:none;margin:0;display:grid;background:#fff;border-left:4px solid var(--r);line-height:1.25}
.sps small{grid-column:1/-1;font-size:11px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:#D3202E}
.sps b{display:block;font-weight:600;overflow-wrap:anywhere}.sps li>span{display:block;margin-top:3px;color:var(--g6);text-wrap:balance}
.mz .sps{position:absolute;left:4.500%;right:4.500%;bottom:28px;gap:10px 0;padding:14px 0 15px;box-shadow:0 10px 30px rgba(0,0,0,.12)}
.mz .sps small,.mz .sps li{padding:0 14px 0 18px}.mz .sps li+li{border-left:1px solid #e9e2da}.mz .sps b{font-size:16px}.mz .sps li>span{font-size:13px}
.n2 .sps{grid-template-columns:repeat(2,minmax(0,1fr))}.n3 .sps{grid-template-columns:repeat(3,minmax(0,1fr))}
.o1 .txt>.sps{display:none}
@media(min-width:1024px) and (max-width:1279px){.o1.n2 .dots{display:none}}
@media(max-width:1279px){.o1 .art .mz{right:-76px;width:49vw}.mz .sps{bottom:20px}.mz .sps small,.mz .sps li{padding:0 10px 0 14px}.mz .sps b{font-size:15px}.mz .sps li>span{font-size:12.500px}}
/* tablets: the picture sits under the text, in the middle */
@media(min-width:768px) and (max-width:1023px){.o1:is(.n2,.n3) .art{height:520px}}
@media(max-width:1023px){.o1 .art .mz{right:auto;left:50%;transform:translateX(-50%);width:548px}.mz .sps b{font-size:16px}.mz .sps li>span{font-size:13px}.o1:is(.n2,.n3) .dots{left:3%;top:12%}}
/* phones: no big picture; a row of faces with the names under them */
@media(max-width:767px){.ov.o1 .txt{padding-top:22px}.ov.o1 .txt>.sps{display:grid;margin-top:16px;gap:10px 14px;padding:12px 12px 13px 14px;border-left-width:3px;box-shadow:0 6px 20px rgba(0,0,0,.08)}
.sps small{font-size:10px}.sps .av{display:block;width:48px;height:48px;border-radius:50%;overflow:hidden;background:#FFD9DD}.sps .av>*{display:block;width:100%;height:100%;object-fit:cover}
.sps b{margin-top:8px;font-size:14px}.sps li>span:not(.av){font-size:12px;line-height:1.35}}
@media(max-width:359px){.ov.o1.n3 .txt>.sps{gap:10px}.n3 .sps b{font-size:13px}}
</style>
'''
def page(n):
    t=SRC; w={2:'two',3:'three'}[n]
    li=lambda face:''.join(f'<li>{f"<span class={chr(34)}av{chr(34)}>{FACE(i)}</span>" if face else ""}<b>{a}</b><span>{b}</span></li>' for i,(a,b) in enumerate(SPK[n]))
    lab='<small aria-hidden="true">Know your speakers</small>'
    def r(pat,new):
        nonlocal t
        t,c=re.subn(pat,lambda m:new,t,flags=re.S); assert c==1,(c,pat)
    r(r'<div class="ov o1">',f'<div class="ov o1 n{n}">')
    r(r'<div class="spm" aria-hidden="true">.*?</div></div>(?=\n)',f'<ul class="sps" aria-label="Speakers">{lab.replace("<small","<li style=&quot;display:contents&quot;><small").replace("&quot;",chr(34))}</li>{li(True)}</ul>')
    r(r'aria-label="Know your speaker"','aria-label="Know your speakers"')
    r(r'<img src="assets/img/speaker-cutout.webp" alt="Portrait of the speaker"><div class="nm">.*?</div></aside>',f'<div class="mz">{FIG(n)}<ul class="sps" aria-label="Speakers"><li style="display:contents">{lab}</li>{li(False)}</ul></div></aside>')
    # words that said "one expert"
    r(r'ask an expert your questions',f'ask our experts your questions')
    r(r'One evening, one expert,',f'One evening, {w} experts,')
    r(r'the expert will show you',f'the experts will show you'); r(r'Live Q&amp;A with an expert',f'Live Q&amp;A with {w} experts')
    t=re.sub(r'(href="#speaker"[^>]*>\s*)Speaker(\s*<)',r'\1Speakers\2',t)
    t,c=re.subn(r'\(Option 1G\)</title>',f'(Option 1G, {w} speakers)</title>',t); assert c==1
    t=t.replace('</head>',CSS+'</head>',1)
    open(f'option-1g-{n}-speakers.html','w').write(t)

# ---------- template drawings: the same figures with the guides on top ----------
def guides(n,label=True):
    W,H=SIZE[n]; k=H/1280; C=COVER[n]; q=f'font-family="CircularXX TT,Figtree,Arial,sans-serif" font-size="{40*k:.0f}" font-weight="500"'
    s=f'<rect x="3" y="3" width="{W-6}" height="{H-6}" fill="none" stroke="#EE2C3C" stroke-width="6"/>'
    s+=f'<path d="M{SIDE} 0V{H}M{W-SIDE} 0V{H}" stroke="#EE2C3C" stroke-width="3" stroke-dasharray="6 14" opacity=".7"/>'
    s+=f'<rect x="40" y="{H-C}" width="{W-80}" height="{C-8}" fill="url(#h{n})" stroke="#17181C" stroke-width="4" stroke-dasharray="18 12"/>'; tx,ty=74,H-C+C//2-10
    for cx,top,hh,sw in GEO[n]:
        s+=f'<ellipse cx="{cx}" cy="{top+hh/2:.0f}" rx="{hh*.42:.0f}" ry="{hh*.55:.0f}" fill="none" stroke="#EE2C3C" stroke-width="6" stroke-dasharray="20 13"/>'
    if label:
        t='Names go here. No faces or hands.'
        s+=f'<rect x="{tx}" y="{ty-50*k:.0f}" width="{(len(t)*19.6+44)*k:.0f}" height="{76*k:.0f}" rx="10" fill="#17181C"/><text x="{tx+22*k:.0f}" y="{ty}" {q} fill="#fff">{t}</text>'
    return f'<defs><pattern id="h{n}" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="22" height="22" fill="#fff" fill-opacity=".62"/><path d="M0 0V22" stroke="#17181C" stroke-width="3" opacity=".28"/></pattern></defs>'+s
def template(n):
    W,H=SIZE[n]
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><g id="example-people">{people(n)}</g><g id="guides-hide-before-export">{guides(n)}</g></svg>'

if __name__=='__main__':
    for n in (2,3): page(n)
    os.makedirs('assets/speaker-templates',exist_ok=True)
    for n in (1,2,3): open(f'assets/speaker-templates/speaker-template-{n}.svg','w').write(template(n))
    print('speaker pages and templates built')
