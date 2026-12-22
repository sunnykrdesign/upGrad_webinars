"""Draw assets/img/whatsapp-qr.svg. Change LINK to the real community invite, run this, and set the
same link as WA in build-thank-you.py. Needs: pip install segno"""
import segno
LINK='https://chat.whatsapp.com/YOUR-INVITE-CODE'
WA=open('assets/img/brand/whatsapp.svg').read().split(' d="')[1].split('"')[0]
m=[list(r) for r in segno.make(LINK,error='h',micro=False).matrix]; n=len(m); c=n/2; R=n*.12
eye=lambda x,y:(x<7 and y<7)or(x>=n-7 and y<7)or(x<7 and y>=n-7)
dots=''.join(f'<rect x="{x}" y="{y}" width="1.01" height="1.01" rx=".18"/>' for y in range(n) for x in range(n)
  if m[y][x] and not eye(x,y) and max(abs(x+.5-c),abs(y+.5-c))>R)
eyes=''.join(f'<path fill-rule="evenodd" d="M{x+2} {y}h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2h-3a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2zM{x+2} {y+1}a1 1 0 0 0-1 1v3a1 1 0 0 0 1 1h3a1 1 0 0 0 1-1v-3a1 1 0 0 0-1-1z"/><rect x="{x+2}" y="{y+2}" width="3" height="3" rx=".9"/>' for x,y in ((0,0),(n-7,0),(0,n-7)))
s=R*1.7/24
open('assets/img/whatsapp-qr.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" fill="#141414">{dots}{eyes}<path fill="#25D366" transform="translate({c-12*s:.3f} {c-12*s:.3f}) scale({s:.4f})" d="{WA}"/></svg>')
print('qr',n)
