"""ساخت QR با طراحی آبی + قاب + «کافیست اسکن کنید».
اجرا:  python3 make_styled_qr.py https://آدرس-نهایی-سایت/
خروجی: qr/mozaffari-qr.svg و qr/mozaffari-qr.png
"""
import sys, base64, random, segno
URL = sys.argv[1] if len(sys.argv)>1 else "https://engmlaiprime.github.io/mozaffari-qr/"
FONT = sys.argv[2] if len(sys.argv)>2 else "/tmp/Vaz.woff2"
B1, B2, SKY, FRAME = "#1747d1", "#0a2a8a", "#2563eb", "#1f6fff"
q = segno.make(URL, error="h", boost_error=False)
M = [[bool(c) for c in r] for r in q.matrix]; n = len(M)
S = 10                      # px per module
Q = n*S
W, H = 600, 700
ox, oy = (W-Q)//2, 70       # QR origin
def in_finder(r,c): return (r<8 and c<8) or (r<8 and c>=n-8) or (r>=n-8 and c<8)
cc = n//2; half = 4         # center clear zone (9x9)
def in_center(r,c): return abs(r-cc)<=half and abs(c-cc)<=half
rnd = random.Random(7)
o=[]
for r in range(n):
  for c in range(n):
    if M[r][c] and not in_finder(r,c) and not in_center(r,c):
      col = SKY if rnd.random()<.05 else (B1 if rnd.random()<.6 else B2)
      x,y = ox+c*S, oy+r*S
      o.append(f'<rect x="{x+.2}" y="{y+.2}" width="{S-.4}" height="{S-.4}" rx="{S*.3}" fill="{col}"/>')
for (r,c) in [(0,0),(0,n-7),(n-7,0)]:
  x,y = ox+c*S, oy+r*S
  o.append(f'<rect x="{x+S/2}" y="{y+S/2}" width="{6*S}" height="{6*S}" rx="{S*0.4}" fill="none" stroke="{B2}" stroke-width="{S}"/>')
  o.append(f'<rect x="{x+2*S}" y="{y+2*S}" width="{3*S}" height="{3*S}" rx="{S*0.3}" fill="{B1}"/>')
# center badge
cx, cy = ox+(cc+.5)*S, oy+(cc+.5)*S
o.append(f'<circle cx="{cx}" cy="{cy}" r="{4.2*S}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{3.5*S}" fill="{B1}"/>')
o.append(f'<g transform="translate({cx-14},{cy-18})" fill="#fff"><rect x="3" y="0" width="22" height="36" rx="5"/><rect x="6" y="4" width="16" height="25" rx="2" fill="{B1}"/><circle cx="14" cy="32.5" r="1.8" fill="{B1}"/></g>')
# brackets + text
by0 = oy+Q+40; bh = 120; bx0, bx1 = 70, W-70; L=34; sw=9
def br(x,y,dx,dy): return f'<path d="M{x},{y+dy*L} L{x},{y} L{x+dx*L},{y}" fill="none" stroke="{B2}" stroke-width="{sw}" stroke-linecap="square"/>'
o += [br(bx0,by0,1,1), br(bx1,by0,-1,1), br(bx0,by0+bh,1,-1), br(bx1,by0+bh,-1,-1)]
o.append(f'<text x="{W/2}" y="{by0+bh/2+18}" text-anchor="middle" font-family="Vaz" font-weight="800" font-size="52" fill="{FRAME}" direction="rtl">کافیست اسکن کنید</text>')
font = base64.b64encode(open(FONT,"rb").read()).decode()
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<style>@font-face{{font-family:Vaz;font-weight:800;src:url(data:font/woff2;base64,{font}) format("woff2")}}</style>
<rect width="{W}" height="{H}" rx="26" fill="{FRAME}"/>
<rect x="30" y="30" width="{W-60}" height="{H-60}" rx="6" fill="#fff"/>
{chr(10).join(o)}
</svg>'''
open("qr/mozaffari-qr.svg","w",encoding="utf-8").write(svg)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={"width":W,"height":H},device_scale_factor=3)
  pg.set_content(f'<body style="margin:0">{svg}</body>'); pg.wait_for_timeout(400)
  pg.screenshot(path="qr/mozaffari-qr.png",omit_background=True); b.close()
print("OK",URL,"modules",n)
