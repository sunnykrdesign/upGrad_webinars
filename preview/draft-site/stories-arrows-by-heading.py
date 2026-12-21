import re
PAGES=['index.html']+['option-1%s.html'%k for k in ['','a','b','c','d']]
CSS3='''<style id="stories-v3">
.st-head{display:flex;align-items:flex-end;justify-content:space-between;gap:24px}
.st-head .st-nav{display:flex;gap:10px;flex-shrink:0;padding-bottom:4px}
.st-head .st-arrow{position:static;margin:0;width:48px;height:48px;box-shadow:none;border-color:rgba(0,0,0,.15)}
.st-wrap{margin-top:24px}
@media(min-width:768px){.st-wrap{margin-top:30px}}
@media(min-width:1200px){.st-wrap{margin-top:34px}}
@media(max-width:767px){.st-head .st-nav{display:none}}
</style>'''
for p in PAGES:
    h=open(p).read()
    if 'id="stories-v3"' in h: print('skip',p);continue
    prev=re.search(r'<button type="button" class="st-arrow st-prev".*?</button>',h).group(0)
    nxt=re.search(r'<button type="button" class="st-arrow st-next".*?</button>',h).group(0)
    h=h.replace(prev,'',1).replace(nxt,'',1)
    i=h.index('<div class="st-head"><div>'); j=h.index('</h2>',i)+5
    assert h[j:j+6]=='</div>',h[j:j+20]
    h=h[:j+6]+'<div class="st-nav">'+prev+nxt+'</div></div>'+h[j+6:]
    # the st-head's own closing div previously came right after; remove the now-extra one
    k=j+6+len('<div class="st-nav">'+prev+nxt+'</div></div>')
    assert h[k:k+6]=='</div>',h[k:k+30]
    h=h[:k]+h[k+6:]
    h=h.replace('</head>',CSS3+'\n</head>',1)
    open(p,'w').write(h);print('ok',p)
