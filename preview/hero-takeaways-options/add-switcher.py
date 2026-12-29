import re,sys
GROUPS=[('Live',[('index.html','Current design')]),
('Option 1 hero + takeaways',[('option-1d.html','Option 1D · Photo + checklist'),('option-1e.html','Option 1E · Serif headline hero'),('option-1g-1-speaker.html','Option 1G · One speaker'),('option-1g-2-speakers.html','Option 1G · Two speakers'),('option-1g-3-speakers.html','Option 1G · Three speakers')]),
('After registering',[('thank-you-c.html','Thank-you C · Red band, wide ticket'),('thank-you-e-2-speakers.html','Thank-you E · Two speakers'),('thank-you-e-3-speakers.html','Thank-you E · Three speakers')]),
('Webinars listing',[('webinars-b.html','Webinars B · Calendar'),('webinars-c.html','Webinars C · With side panel')]),
('Study Abroad page',[('study-abroad.html','Study Abroad A · Single ticket'),('study-abroad-b.html','Study Abroad B · Webinar carousel')]),
('Earlier iterations',[('iteration-1.html','Iteration 1 · First build from the PDF'),('iteration-2.html','Iteration 2 · Serif-accent redesign'),('iteration-3.html','Iteration 3 · Photo-led with glass hero'),('iteration-4.html','Iteration 4 · Editorial full-bleed hero'),('iteration-5.html','Iteration 5 · v2 on upGrad styles')])]
PAGES=[x for _,g in GROUPS for x in g]
# the event date has passed, so the review link runs the thank-you pages' timer as a demo
VAL={f:f+'?view=countdown' for f in ('thank-you-c.html','thank-you-e-2-speakers.html','thank-you-e-3-speakers.html')}
def snippet(cur):
    opts=''.join(f'<optgroup label="{gl}">'+''.join(f'<option value="{VAL.get(f,f)}"{" selected" if f==cur else ""}>{n}</option>' for f,n in g)+'</optgroup>' for gl,g in GROUPS)
    return f'''<!-- design-switcher (review only) -->
<style>
#dsw{{position:fixed;right:16px;bottom:16px;z-index:2147483000;display:flex;align-items:center;gap:8px;background:#141414;color:#fff;border-radius:12px;padding:6px 6px 6px 14px;box-shadow:0 10px 30px rgba(0,0,0,.25);font:600 13px/1 system-ui,-apple-system,'Segoe UI',sans-serif}}
#dsw label{{white-space:nowrap;opacity:.7;font-weight:500}}
#dsw select{{appearance:none;-webkit-appearance:none;background:#2a2a2a url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 6l4 4 4-4' fill='none' stroke='%23fff' stroke-width='2'/%3E%3C/svg%3E") no-repeat right 10px center/14px;color:#fff;border:0;border-radius:8px;padding:9px 32px 9px 12px;font:600 13px/1.2 system-ui,-apple-system,'Segoe UI',sans-serif;cursor:pointer;max-width:62vw}}
#dsw select:focus-visible{{outline:2px solid #EE2C3C;outline-offset:2px}}
#dsw .nav{{display:flex;gap:4px}}#dsw button{{width:32px;height:32px;border-radius:8px;border:0;background:#2a2a2a;color:#fff;cursor:pointer;font-size:15px}}#dsw button:hover{{background:#EE2C3C}}
@media(max-width:767px){{#dsw{{left:8px;right:8px;bottom:12px;transition:bottom .2s;}}#dsw.up{{bottom:84px;justify-content:space-between}}#dsw label{{display:none}}#dsw select{{flex:1;width:0;min-width:0;max-width:none;text-overflow:ellipsis}}}}
</style>
<div id="dsw" role="region" aria-label="Design version switcher"><label for="dsw-s">Design</label><select id="dsw-s">{opts}</select><span class="nav"><button type="button" data-d="-1" aria-label="Previous design">‹</button><button type="button" data-d="1" aria-label="Next design">›</button></span></div>
<script>(function(){{var s=document.getElementById('dsw-s'),d=document.getElementById('dsw'),m=document.getElementById('mbar');function sync(){{d.classList.toggle('up',!!m&&!m.hidden)}}if(m){{new MutationObserver(sync).observe(m,{{attributes:true,attributeFilter:['hidden']}});sync();}}function go(v){{location.href=v+location.hash}}
s.addEventListener('change',function(){{go(s.value)}});
document.querySelectorAll('#dsw button').forEach(function(b){{b.addEventListener('click',function(){{var i=(s.selectedIndex+ +b.dataset.d+s.options.length)%s.options.length;go(s.options[i].value)}})}});
document.addEventListener('keydown',function(e){{if(e.target.closest('input,textarea,select,[contenteditable]'))return;if(e.key==='['||e.key===']'){{var i=(s.selectedIndex+(e.key===']'?1:-1)+s.options.length)%s.options.length;go(s.options[i].value)}}}});}})();</script>
<!-- /design-switcher -->
'''
for f,_ in PAGES:
    h=open(f).read()
    h=re.sub(r'<!-- design-switcher.*?<!-- /design-switcher -->\n','',h,flags=re.S)
    h=h.replace('</body>',snippet(f)+'</body>',1)
    open(f,'w').write(h)
print('ok')
