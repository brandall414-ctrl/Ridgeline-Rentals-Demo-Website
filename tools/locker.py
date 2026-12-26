import re
from playwright.sync_api import sync_playwright
topo=open('topo.svg').read(); topo=topo[topo.index('>')+1:topo.rindex('</svg>')]
lg=open('out/trailside-brown.svg').read(); lvb=re.search(r'viewBox="([^"]+)"',lg)[1]; lp=re.search(r'<path.*?/>',lg)[0]
T,R,K='#D0B084','#575044','#4E4232'
o=[]
def door(n,x,y,w,h,right=False):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{K}" stroke-opacity=".5"/>')
    tx=x+w-6 if right else x+6
    o.append(f'<text x="{tx}" y="{y+14}" font-family="Oswald" font-weight="500" font-size="11" fill="{K}" text-anchor="{"end" if right else "start"}">{n}</text>')
n=1
for r in range(7):
    for x in (8,198): door(n,x,round(8+r*99.57,1),158,96.6); n+=1
for r in range(10):
    for i,x in enumerate((375,491.8,586.5,703.2)):
        if r in(3,4) and i in(1,2): continue
        door(n,x,round(8+r*69.7,1),91.8,66.7,right=(r<2 and i==2)); n+=1
for r in range(7):
    for x in (814,1004): door(n,x,round(8+r*99.57,1),158,96.6); n+=1
print('doors',n-1)
# panel: screen beside keypad and scanner
px,py=491.8,217.1
keys=''.join(f'<rect x="{px+116+c*15}" y="{py+30+r*15}" width="11" height="11" fill="{K}"/>' for r in range(4) for c in range(3))
o.append(f'<rect x="{px}" y="{py}" width="186.5" height="136.4" fill="{T}" stroke="{K}" stroke-opacity=".6"/><rect x="{px+22}" y="{py+22}" width="74" height="92" fill="#23211d"/>{keys}<rect x="{px+116}" y="{py+98}" width="41" height="16" fill="#23211d"/>')
o.append(f'<svg x="505" y="16" width="160" height="{160*363/552:.0f}" viewBox="{lvb}" fill="{K}" fill-rule="evenodd">{lp}</svg>')
o.append(f'<text x="1150" y="42" font-family="Oswald" font-weight="700" font-size="14" letter-spacing="1" fill="{K}" text-anchor="end">ASHLEY GORGE, 6,190 FT</text>')
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 806" width="2000" height="1300" style="display:block">
<path d="M10 40 L34 12 H1206 L1230 40 Z" fill="{R}"/><rect x="10" y="40" width="1220" height="9" fill="#443f35"/>
<rect x="60" y="770" width="34" height="36" fill="{R}"/><rect x="603" y="770" width="34" height="36" fill="{R}"/><rect x="1146" y="770" width="34" height="36" fill="{R}"/>
<g transform="translate(33 57)"><rect width="1174" height="713" fill="{T}"/><clipPath id="c"><rect width="1174" height="713"/></clipPath><g clip-path="url(#c)">{topo}</g>{''.join(o)}
<path d="M367 0V713M806 0V713" stroke="{K}" stroke-width="3"/><rect x="0" y="0" width="1174" height="12" fill="#000" opacity=".12"/></g></svg>'''
html=f'<style>@font-face{{font-family:Oswald;src:url(/tmp/w/node_modules/@fontsource-variable/oswald/files/oswald-latin-wght-normal.woff2);font-weight:200 700}}body{{margin:0}}</style>{svg}'
open('locker.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport={'width':2000,'height':1300}); g.goto('file:///home/claude/build/locker.html'); g.wait_for_timeout(700); g.screenshot(path='out/lockers.png',omit_background=True)
from PIL import Image
Image.open('out/lockers.png').save('out/lockers.webp',quality=86)
