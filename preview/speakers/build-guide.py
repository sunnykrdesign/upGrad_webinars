"""Picture guide for the marketing team: speaker-image-guide.html. All sizes come from build-speakers.py.
Run from the repo root after build-speakers.py: python3 preview/speakers/build-guide.py
The pictures in assets/img/speakers/ are screenshots of the two pages with example(3) in them; retake them if a hero changes."""
import re
D={'__name__':'x'};exec(open('preview/speakers/build-speakers.py').read(),D)
W,H,GEO,NAMES,people,guides,person=(D[k] for k in ('W','H','GEO','NAMES','people','guides','person'))
fonts=re.search(r'<link rel="preconnect".*?<link href="https://fonts[^>]*>',D['SRC'],re.S).group(0); face=''.join(re.findall(r'@font-face\{[^}]*\}',D['SRC']))
PX=f'{W} × {H} px'
svg=lambda b,alt:f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">{b}</svg>'
kb=lambda *r:''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in r)
def spec(n):
    g=GEO[n]; hs=sorted({x[2] for x in g},reverse=True); tops=sorted({x[1] for x in g})
    if n==3: head=f'{hs[0]} px in the middle, {hs[1]} px at the sides'; top=f'{tops[0]} px from the top in the middle, {tops[1]} px at the sides'
    else: head=f'{hs[0]} px'; top=f'{tops[0]} px from the top'
    return kb(('Head size, top to chin',head),('Top of the head',top),('Middle of the face' if n==1 else 'Middle of each face',', '.join(str(x[0]) for x in g)+' px from the left'))
TXT={1:('One speaker','In the middle, facing the camera, with some space on both sides.'),
 2:('Two speakers','Side by side, same head size, eyes on one line. The main speaker goes on the left.'),
 3:('Three speakers','The main speaker stands in front, in the middle. The other two stand slightly behind and lower.')}
place=''.join(f'<li><div class="cv">{svg(people(n)+guides(n),f"Template for {TXT[n][0].lower()}")}</div><h3>{TXT[n][0]}</h3><p>{TXT[n][1]}</p><dl>{spec(n)}</dl><p class="dl">Template: <a href="assets/speaker-templates/speaker-template-{n}.png" download>PNG</a> <a href="assets/speaker-templates/speaker-template-{n}.svg" download>SVG</a></p></li>' for n in (1,2,3))
# what goes wrong: same figures, one mistake each
def fig(items): return ''.join(person(*i[:4],i[4]) for i in items)
bg='<rect x="430" width="970" height="670" fill="#EE2C3C"/><rect y="600" width="620" height="500" fill="#FFC9CE"/><rect x="820" y="670" width="580" height="430" fill="#141414"/>'
def strip(n=2):  # the names, as grey bars
    s=f'<rect y="{H-NAMES}" width="{W}" height="{NAMES}" fill="#fff"/><rect y="{H-NAMES}" width="{W}" height="10" fill="#EE2C3C"/>'
    for i in range(n):
        for y,w,h,c in ((H-235,380,42,'#17181C'),(H-165,300,32,'#b9b2a9'),(H-108,300,32,'#b9b2a9')): s+=f'<rect x="{W/n*(i+.5)-w/2:.0f}" y="{y}" width="{w}" height="{h}" rx="{h//2}" fill="{c}"/>'
    return s
tiny=''.join(f'<rect x="{cx-w//2}" y="{y}" width="{w}" height="14" rx="7" fill="{c}"/>' for cx in (400,1000) for y,w,c in ((H-140,190,'#17181C'),(H-106,140,'#6b6762')))
BAD=[('Different head sizes',fig([(1000,290,190,430,0),(400,40,350,760,1)])+strip()),
 ('Heads cut off at the top',fig([(1000,-95,275,630,0),(400,-95,275,630,1)])+strip()),
 ('Small names with no strip behind them',fig([(1000,90,275,630,0),(400,90,275,630,1)])+tiny),
 ('A photo background or a logo','<rect x="0" y="0" width="1400" height="1100" fill="#8FA6B5"/><rect x="60" y="60" width="330" height="80" rx="12" fill="#fff"/>'+fig([(1000,185,250,540,0),(420,185,250,540,1)])+strip())]
bad=''.join(f'<li><div class="cv">{svg(bg+b,"Avoid: "+a.lower())}</div><p>{a}</p></li>' for a,b in BAD)
shot=lambda k,t:f'<figure><img class="d" src="assets/img/speakers/example-{k}-desktop.webp" width="1440" height="810" alt="{t} on a computer, with the example picture"><img class="m" src="assets/img/speakers/example-{k}-phone.webp" width="780" height="1688" alt="{t} on a phone, with the same picture"><figcaption>{t}, on a computer and on a phone</figcaption></figure>'
HTML=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Speaker picture guide · upGrad webinars</title>
{fonts}
<style>{face}
*{{box-sizing:border-box}}body{{margin:0;font:400 17px/1.5 "CircularXX TT",Figtree,"Noto Sans",sans-serif;letter-spacing:-.01em;color:#17181C;background:#fff;-webkit-text-size-adjust:100%}}
h1,h2,h3,p,ul,ol,dl,dd,figure{{margin:0;padding:0}}ul,ol{{list-style:none}}img,svg{{display:block;max-width:100%}}
.w{{max-width:1240px;margin:0 auto}}section,header{{padding:72px 40px}}
header{{background:#F7F3EF;padding-top:36px}}header img{{width:112px;height:auto}}h1{{margin-top:44px;font-size:clamp(34px,4.6vw,56px);line-height:1.1;font-weight:500;letter-spacing:-.025em}}h1 em{{font-style:normal;color:#EE2C3C}}
header p{{margin-top:14px;max-width:36em;font-size:19px;color:#4c4a48;text-wrap:pretty}}
h2{{font-size:clamp(26px,2.8vw,36px);line-height:1.2;font-weight:500;letter-spacing:-.025em;text-wrap:balance}}h2+p{{margin-top:8px;max-width:42em;color:#5f5c58}}
h3{{font-size:20px;line-height:1.3;font-weight:500;letter-spacing:-.015em}}
.send{{display:grid;grid-template-columns:repeat(2,1fr);gap:0;margin-top:36px;border-top:1px solid #e3dcd4}}.send li{{padding:26px 32px 0 0}}.send li+li{{padding-left:32px;border-left:1px solid #e3dcd4}}.send h3+p{{margin-top:6px;color:#5f5c58}}
dl{{margin-top:16px;font-size:15px;line-height:1.4}}dl div{{padding:10px 0;border-top:1px solid #ece6df}}dt{{color:#6b6762;font-size:14px}}dd{{font-weight:500}}
.pl{{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;margin-top:36px}}.pl h3{{margin-top:20px}}.pl h3+p{{margin-top:4px;font-size:16px;color:#5f5c58;min-height:4.5em}}
.cv{{overflow:hidden;background:#F1ECE6}}.cv svg{{width:100%;height:auto}}.pl .cv{{aspect-ratio:{W}/{H}}}.tf{{margin-top:14px;font-size:15px;color:#5f5c58}}:is(.dl,.lk){{display:flex;flex-wrap:wrap;gap:4px 16px;align-items:center;padding-top:10px;border-top:1px solid #ece6df;font-size:15px;color:#6b6762}}h2+p+.lk{{margin-top:6px;padding:0;border:0;font-size:16px;gap:0 22px}}:is(.dl,.lk) a{{padding:10px 0;color:#BE2330;font-weight:500;text-underline-offset:3px}}:is(.dl,.lk) a:focus-visible{{outline:2px solid #EE2C3C;outline-offset:2px}}
.key{{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:22px;font-size:15px;color:#4c4a48}}.key span{{display:inline-flex;align-items:center;gap:9px}}.key i{{flex:none;width:22px;height:16px}}.key .a{{border:2px dashed #EE2C3C;border-radius:50%}}.key .b{{border:2px dashed #17181C;background:repeating-linear-gradient(135deg,#fff 0 3px,#bbb 3px 4px)}}.key .c{{border:2px solid #EE2C3C}}
.alt{{background:#F7F3EF}}figure{{display:grid;grid-template-columns:minmax(0,1fr) 23.200%;gap:20px;align-items:start;margin-top:36px}}figure img{{width:100%;height:auto;border:1px solid #e3dcd4}}figcaption{{grid-column:1/-1;margin-top:-6px;font-size:15px;color:#5f5c58}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:0 56px;margin-top:28px}}.two li{{position:relative;padding:13px 0 13px 30px;border-top:1px solid #ece6df}}.two li::before{{content:"";position:absolute;left:3px;top:19px;width:14px;height:7px;border:solid #2F7A4E;border-width:0 0 2.500px 2.500px;transform:rotate(-45deg)}}
.bad{{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:28px}}.bad p{{margin-top:12px;font-size:16px;line-height:1.35}}.bad .cv{{position:relative;border-bottom:4px solid #EE2C3C}}
.nm{{margin-top:28px;border-top:1px solid #e3dcd4}}.nm div{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr);gap:4px 32px;border:0;border-bottom:1px solid #e3dcd4;padding:14px 0}}.nm dt,.nm dd{{font-size:16px}}.nm dd{{overflow-wrap:anywhere}}
.sub2{{margin-top:56px}}
@media screen and (max-width:899px){{section,header{{padding:52px 24px}}header{{padding-top:26px}}.pl{{grid-template-columns:1fr;gap:44px;max-width:520px}}.pl h3+p{{min-height:0}}.bad{{grid-template-columns:1fr 1fr}}.two{{grid-template-columns:1fr}}.send{{grid-template-columns:1fr}}.send li,.send li+li{{padding:24px 0 8px;border-left:0}}.send li+li{{border-top:1px solid #e3dcd4}}}}
@media screen and (max-width:599px){{section,header{{padding:44px 16px}}body{{font-size:16px}}header p{{font-size:17px}}.bad{{gap:22px 14px}}.bad p{{font-size:15px}}figure{{grid-template-columns:1fr}}figure .m{{width:62%;margin:0 auto}}figcaption{{order:-1;margin:0}}.nm div{{grid-template-columns:1fr}}}}
@page{{size:1360px 1010px;margin:0}}@media print{{body{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}section,header{{padding:44px 60px}}header{{padding-bottom:36px}}.pg{{break-before:page}}.alt{{min-height:1010px}}li,figure,.nm div{{break-inside:avoid}}:is(.dl,.lk){{display:none}}.figs{{display:grid;grid-template-columns:1fr 1fr;gap:48px}}figure{{margin-top:26px;grid-template-columns:1fr}}figure .m{{width:28%;margin:0 auto}}figcaption{{order:-1;margin:0}}h2{{break-after:avoid}}}}
</style></head><body>
<header><div class="w"><img src="assets/img/upgrad-logo.png" width="784" height="201" alt="upGrad"><h1>Speaker <em>picture guide</em></h1><p>For the marketing team. How to prepare the speaker picture for a webinar with one, two or three speakers.</p></div></header>
<section><div class="w"><h2>What to send for each webinar</h2><ul class="send">
<li><h3>1. One picture</h3><p>All speakers together in a single file, with their names, roles and organisations in it. The same file is used on the webinar page and on the badge people see after registering.</p><dl>{kb(('Size',f'{PX}, for any number of speakers up to three'),('Background','Transparent, with a solid strip behind the names'),('File','WebP or PNG, under 250 KB'))}</dl></li>
<li><h3>2. The same names as plain text</h3><p>Send them with the picture, from left to right. Visitors do not see this text. It tells Google, and people who use screen readers, who is speaking.</p><dl>{kb(('For each speaker','Name, role, organisation'))}</dl></li></ul></div></section>
<section class="pg alt"><div class="w"><h2>Where to place the people and the names</h2><p>Match each face to its dashed circle, and keep the names in the striped area. The look of the names is up to you.</p>
<div class="key"><span><i class="a"></i>Face goes here</span><span><i class="b"></i>Names, roles and organisations</span><span><i class="c"></i>Edge of the picture</span></div><ul class="pl">{place}</ul></div></section>
<section class="pg"><div class="w"><h2>Text in the picture</h2><p>On a phone the picture is about a quarter of its full size, so small text cannot be read there.</p><dl class="nm">{kb(('Name','At least 56 px, on one or two lines'),('Role and organisation','At least 48 px, one line each'),('Length, with three speakers','Up to 17 letters on a line. Shorten long job titles'),('Behind the text',f'A solid strip in the bottom {NAMES} px. The page has red, pink and black shapes behind the picture'),('Font','Circular, the brand font'))}</dl></div></section>
<section class="pg alt"><div class="w"><h2>How it looks on the pages</h2><p>An example with stand-in people. The page adds the red, pink and black shapes behind the picture. The size stays the same for one, two or three speakers.</p><p class="lk">See the blank space: <a href="option-1g-1-speaker.html">One speaker</a> <a href="option-1g-2-speakers.html">Two speakers</a> <a href="option-1g-3-speakers.html">Three speakers</a> <a href="thank-you-e.html">After registering</a></p><div class="figs">{shot('webinar','Webinar page')}{shot('thank-you','Page after registering')}</div></div></section>
<section class="pg"><div class="w"><h2>Make the speakers look like one team</h2><ul class="two"><li>Photograph everyone from the waist up, facing the camera</li><li>Use the same soft light, from the same side</li><li>Keep eyes on one line, except the middle person of three</li><li>Let shoulders overlap a little, but never cover a face</li><li>Cut out hair cleanly, with no white or coloured edge</li><li>Choose clothes that stand out from red, pink and black</li></ul>
<h2 class="sub2">Avoid these</h2><ul class="bad">{bad}</ul></div></section>
<section class="pg alt"><div class="w"><h2>File name</h2><p>Use the webinar name and its date. Example:</p><dl class="nm">{kb(('Speaker picture','scholarships-7-dec_speakers.webp'),)}</dl>
<h2 class="sub2">Before you send</h2><ul class="two"><li>The picture is exactly {PX}</li><li>The background is transparent, with no logo or shadow</li><li>Every name, role and organisation is spelled correctly</li><li>You can still read the names when you shrink the picture to 340 px wide</li><li>The top right corner is empty: the badge has a small button there</li><li>The template guides are hidden or deleted</li></ul>
<p style="margin-top:28px;color:#5f5c58">More than three speakers? Show the three main ones in the picture and mention the others in the page text.</p></div></section>
</body></html>'''
open('speaker-image-guide.html','w').write(HTML);print('guide built')
