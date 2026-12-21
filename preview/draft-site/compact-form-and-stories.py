import re,sys
PAGES=['index.html']+['option-1%s.html'%k for k in ['','a','b','c','d']]
NEW=[
 ("PS","Priya Shah","TU Munich","€0","tuition, public uni","I didn't know public universities in Germany charge almost nothing. The session changed my whole shortlist."),
 ("KN","Karan Nair","University of Melbourne","A$15,000","scholarship","My work experience counted for more than I thought. I learned how to frame it in my scholarship essay."),
 ("AD","Ananya Das","Trinity College Dublin","€5,000","Global Excellence","I applied in the first intake round, which is when most of the scholarship money is still available."),
 ("VR","Vikram Rao","University of Toronto","C$12,000","entrance award","My parents joined the Q&A. Hearing the real numbers made the decision easy for all of us."),
 ("MJ","Meher Jain","Erasmus University","€10,000","Holland Scholarship","I used to think I needed a GMAT score for every route. It turned out mine didn't need one at all."),
]
CSS='''<style id="compact-stories">
/* compact sign-up form */
#register>div{max-width:26.5rem;border-radius:14px}
#register>div>div:first-child{padding:16px 52px 14px 20px}
#register #reg-title{font-size:18px;line-height:1.3;margin-top:2px;max-width:none}
#register>div>div:first-child p{margin-top:4px}
#reg-form{gap:10px;padding:16px 20px 18px}
#reg-form label{gap:4px}
#reg-form input,#reg-form select,#reg-form label>span>span:first-child{height:2.625rem}
#reg-form .reg-row{display:grid;grid-template-columns:1fr;gap:10px}
@media(min-width:480px){#reg-form .reg-row{grid-template-columns:1.15fr 1fr}}
#reg-form button[type=submit]{margin-top:4px}
#reg-form>p{margin-top:-2px;font-size:12px}
/* scrollable student stories */
.st-head{display:flex;align-items:flex-end;justify-content:space-between;gap:16px}
.st-nav{display:flex;gap:8px;flex-shrink:0}
.st-nav button{width:44px;height:44px;border-radius:999px;border:1px solid rgba(0,0,0,.15);background:#fff;display:flex;align-items:center;justify-content:center;color:#111;transition:background .15s,color .15s,opacity .15s}
.st-nav button:hover:not(:disabled){background:#111;color:#fff}
.st-nav button:disabled{opacity:.35;cursor:default}
.st-nav button:focus-visible{outline:2px solid #c41e3a;outline-offset:2px}
.st-track{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-left:0;padding:6px 2px 14px;margin:0 -2px;scrollbar-width:none;overscroll-behavior-x:contain}
.st-track::-webkit-scrollbar{display:none}
.st-track>.story{flex:0 0 min(84%,22rem);scroll-snap-align:start}
@media(min-width:768px){.st-track{gap:20px}.st-track>.story{flex-basis:calc((100% - 40px)/2.4)}}
@media(min-width:1200px){.st-track{gap:24px}.st-track>.story{flex-basis:calc((100% - 48px)/3.25)}}
.st-foot{display:flex;align-items:center;gap:16px;margin-top:8px}
.st-bar{flex:1;height:3px;background:rgba(0,0,0,.08);border-radius:3px;overflow:hidden}
.st-bar i{display:block;height:100%;background:#c41e3a;border-radius:3px;width:30%;transform-origin:left;transition:margin-left .2s}
.st-count{font-size:13px;color:#555;font-variant-numeric:tabular-nums;min-width:3.5em;text-align:right}
@media(max-width:767px){.st-nav{display:none}}
@media(prefers-reduced-motion:reduce){.st-track{scroll-behavior:auto}}
</style>'''
JS='''<script id="stories-js">
(function(){var t=document.querySelector('.st-track');if(!t)return;var cards=t.children,p=document.querySelector('.st-prev'),n=document.querySelector('.st-next'),bar=document.querySelector('.st-bar i'),c=document.querySelector('.st-count');
function step(){var a=cards[0],b=cards[1];return b?b.offsetLeft-a.offsetLeft:t.clientWidth;}
function sync(){var max=t.scrollWidth-t.clientWidth,f=max>0?t.scrollLeft/max:0,vis=t.clientWidth/t.scrollWidth;
 if(p)p.disabled=t.scrollLeft<4;if(n)n.disabled=t.scrollLeft>max-4;
 if(bar){bar.style.width=(vis*100)+'%';bar.style.marginLeft=(f*(100-vis*100))+'%';}
 if(c){var i=Math.min(cards.length,Math.round(t.scrollLeft/step())+1);c.textContent=String(i).padStart(2,'0')+' / '+String(cards.length).padStart(2,'0');}}
var smooth=matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth';
if(p)p.addEventListener('click',function(){t.scrollBy({left:-step(),behavior:smooth});});
if(n)n.addEventListener('click',function(){t.scrollBy({left:step(),behavior:smooth});});
t.addEventListener('scroll',sync,{passive:true});addEventListener('resize',sync);sync();})();
</script>'''
def card(tpl,ini,name,uni,amt,what,quote):
    h=re.sub(r'(<blockquote[^>]*>)[^<]*(</blockquote>)',lambda m:m.group(1)+quote+m.group(2),tpl)
    h=re.sub(r'(story-av[^>]*>)[A-Z]{2}(<)',lambda m:m.group(1)+ini+m.group(2),h)
    h=re.sub(r'(<b class="block text-bodySmall font-medium text-black">)[^<]*(</b><span class="block text-captionSmall text-grey-333">)[^<]*(</span>)',lambda m:m.group(1)+name+m.group(2)+uni+m.group(3),h)
    h=re.sub(r'(<b class="block text-title2 font-medium text-dark-red">)[^<]*(</b><span class="block text-captionSmall text-grey-333">)[^<]*(</span>)',lambda m:m.group(1)+amt+m.group(2)+what+m.group(3),h)
    return h
for p in PAGES:
    h=open(p).read()
    if 'id="compact-stories"' in h: print('skip',p);continue
    # --- form
    a='<label class="group flex flex-col gap-spacing6"><span class="text-captionNormal text-grey-666">Mobile number'
    i=h.index(a); j=h.index('<button type="submit"',i)
    h=h[:i]+'<div class="reg-row">'+h[i:j].rstrip()+'</div>\n      '+h[j:]
    # --- stories
    s=h.index('>Student Stories</span>'); s=h.rindex('<span',0,s)
    e=h.index('</h2>',s)+5
    head=h[s:e]
    h=h[:s]+'<div class="st-head"><div>'+head+'</div><div class="st-nav"><button type="button" class="st-prev" aria-label="Previous stories"><svg class="size-4 rotate-180" aria-hidden="true"><use href="#arr"/></svg></button><button type="button" class="st-next" aria-label="More stories"><svg class="size-4" aria-hidden="true"><use href="#arr"/></svg></button></div></div>'+h[e:]
    old='<div class="mt-spacing24 flex flex-col gap-spacing12 md:grid md:grid-cols-3 lg:mt-spacing32 lg:gap-spacing24">'
    assert h.count(old)==1,p
    h=h.replace(old,'<div class="st-track mt-spacing24 lg:mt-spacing32" role="list" aria-label="Student stories" tabindex="0">')
    ts=h.index('st-track'); fs=h.index('<figure class="story',ts); fe=h.index('</figure>',fs)+9
    tpl=h[fs:fe]
    last=h.index('</figure>\n    </div>',ts)+9
    h=h[:last]+''.join(card(tpl,*x) for x in NEW)+h[last:]
    end=h.index('</div>',last+1)  # closes st-track
    h=h[:end+6]+'\n    <div class="st-foot"><div class="st-bar"><i></i></div><span class="st-count">01 / 08</span></div>'+h[end+6:]
    h=h.replace('</head>',CSS+'\n</head>',1)
    k=h.rindex('<!-- design-switcher') if '<!-- design-switcher' in h else h.rindex('</body>')
    h=h[:k]+JS+'\n'+h[k:]
    open(p,'w').write(h); print('ok',p, h.count('<figure class="story'))
