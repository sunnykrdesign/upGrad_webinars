"""Scope the Option 1 hero's grid rules to the hero, and trim Key Takeaways padding (64px desktop, 40px mobile)."""
import re
for p,cls in [('option-1.html','tk'),('option-1b.html','kb'),('option-1c.html','kc'),('option-1d.html','kd')]:
    h=open(p).read().replace('.o1 .g{','.o1 .hero .g{')
    if 'id="tk-tight"' not in h:
        h=h.replace('</head>',f'<style id="tk-tight">#takeaways.{cls}{{padding:64px 0}}@media(max-width:767px){{#takeaways.{cls}{{padding:40px 0}}}}</style>\n</head>',1)
    open(p,'w').write(h)
