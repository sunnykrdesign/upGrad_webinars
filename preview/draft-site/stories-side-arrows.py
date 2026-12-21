import re
PAGES=['index.html']+['option-1%s.html'%k for k in ['','a','b','c','d']]
CSS2='''<style id="stories-v2">
.st-head{display:block}
.st-wrap{position:relative;margin-top:28px}
@media(min-width:768px){.st-wrap{margin-top:44px}}
@media(min-width:1200px){.st-wrap{margin-top:56px}}
.st-wrap .st-track{margin:0 -2px;padding:6px 2px 10px}
.st-track.dragging{scroll-snap-type:none;cursor:grabbing;user-select:none}
@media(hover:hover) and (pointer:fine){.st-track{cursor:grab}}
.st-arrow{position:absolute;top:50%;z-index:2;width:52px;height:52px;margin-top:-28px;border-radius:999px;border:1px solid rgba(0,0,0,.08);background:#fff;color:#111;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 20px rgba(60,30,10,.14);transition:opacity .2s,transform .2s,background .15s,color .15s}
.st-arrow:hover:not(:disabled){background:#111;color:#fff}
.st-arrow:focus-visible{outline:2px solid #EE2C3C;outline-offset:3px}
.st-arrow.st-prev{left:-26px}.st-arrow.st-next{right:-26px}
.st-arrow:disabled{opacity:.45;cursor:default;background:#fff;color:#111}
@media(max-width:767px){.st-arrow{display:none}}
</style>'''
JS2='''<script id="stories-js">
(function(){var t=document.querySelector('.st-track');if(!t)return;var cards=t.children,p=document.querySelector('.st-prev'),n=document.querySelector('.st-next');
function step(){var a=cards[0],b=cards[1];return b?b.offsetLeft-a.offsetLeft:t.clientWidth;}
function sync(){var max=t.scrollWidth-t.clientWidth;if(p)p.disabled=t.scrollLeft<4;if(n)n.disabled=t.scrollLeft>max-4;}
var smooth=matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth';
if(p)p.addEventListener('click',function(){t.scrollBy({left:-step(),behavior:smooth});});
if(n)n.addEventListener('click',function(){t.scrollBy({left:step(),behavior:smooth});});
t.addEventListener('scroll',sync,{passive:true});addEventListener('resize',sync);sync();
/* drag to scroll with a mouse */
var down=false,sx=0,sl=0,moved=false;
t.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse'||e.button!==0)return;down=true;moved=false;sx=e.clientX;sl=t.scrollLeft;});
addEventListener('pointermove',function(e){if(!down)return;var dx=e.clientX-sx;if(!moved&&Math.abs(dx)>4){moved=true;t.classList.add('dragging');}if(moved){t.scrollLeft=sl-dx;e.preventDefault();}});
addEventListener('pointerup',function(){if(!down)return;down=false;if(moved){t.classList.remove('dragging');var i=Math.round(t.scrollLeft/step());t.scrollTo({left:i*step(),behavior:smooth});}});
t.addEventListener('click',function(e){if(moved){e.preventDefault();e.stopPropagation();moved=false;}},true);
t.addEventListener('dragstart',function(e){e.preventDefault();});})();
</script>'''
for p in PAGES:
    h=open(p).read()
    # pull arrows out of the heading
    nav=re.search(r'<div class="st-nav">.*?</div>',h).group(0)
    prev=re.search(r'<button type="button" class="st-prev".*?</button>',nav).group(0).replace('class="st-prev"','class="st-arrow st-prev"')
    nxt=re.search(r'<button type="button" class="st-next".*?</button>',nav).group(0).replace('class="st-next"','class="st-arrow st-next"')
    prev=prev.replace('class="size-4"','class="size-5"');nxt=nxt.replace('class="size-4"','class="size-5"')
    h=h.replace(nav,'')
    # wrap the track
    old='<div class="st-track mt-spacing24 lg:mt-spacing32"'
    assert h.count(old)==1
    h=h.replace(old,'<div class="st-wrap">'+prev+'\n    <div class="st-track"')
    # remove progress footer, close wrap
    foot=re.search(r'\n    <div class="st-foot">.*?</span></div>',h).group(0)
    h=h.replace(foot,nxt+'</div>')
    h=re.sub(r'<script id="stories-js">.*?</script>',lambda m:JS2,h,flags=re.S)
    h=h.replace('</head>',CSS2+'\n</head>',1)
    open(p,'w').write(h);print('ok',p)
