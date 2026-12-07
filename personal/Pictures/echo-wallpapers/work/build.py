import sys, random; sys.path.insert(0,'.')
from girl import *
W,H=3160,1778
random.seed(7)
def stars(n, ymax, op=0.8):
    return "".join(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,ymax):.0f}" r="{random.choice([1.2,1.6,2.2,3])}" fill="#fff" opacity="{random.uniform(.2,op):.2f}"/>' for _ in range(n))
def birds(cx,cy,n):
    out=""
    for i in range(n):
        x=cx+random.uniform(-380,380); y=cy+random.uniform(-70,70)+ (x-cx)*0.08; s=random.uniform(7,12)
        out+=f'<path d="M{x-s:.0f} {y:.0f} Q{x-s/2:.0f} {y-s*.6:.0f} {x:.0f} {y:.0f} Q{x+s/2:.0f} {y-s*.6:.0f} {x+s:.0f} {y:.0f}" stroke="#2a1a24" stroke-width="2.4" fill="none" opacity=".8"/>'
    return out
# ---- 8: setting out
defs='''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17142a"/><stop offset=".55" stop-color="#4a3f66"/><stop offset="1" stop-color="#9a6f86"/></linearGradient>
<radialGradient id="sun"><stop offset="0" stop-color="#f47a62"/><stop offset=".85" stop-color="#ec6458"/><stop offset="1" stop-color="#e0606a"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#ff6f62" stop-opacity=".35"/><stop offset="1" stop-color="#ff8a70" stop-opacity="0"/></radialGradient>
<linearGradient id="d1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f5866"/><stop offset="1" stop-color="#1b3a46"/></linearGradient>
<linearGradient id="d2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e4250"/><stop offset="1" stop-color="#0f2731"/></linearGradient>
<linearGradient id="d3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#11303b"/><stop offset="1" stop-color="#07161d"/></linearGradient>
</defs>'''
b=defs+f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'+stars(260,900)
b+='<circle cx="2560" cy="560" r="330" fill="#e88c86" opacity=".55"/>'
b+='<circle cx="2050" cy="900" r="1100" fill="url(#glow)"/><circle cx="2050" cy="900" r="600" fill="url(#sun)"/>'
b+=birds(2150,620,16)
b+='<path d="M0 1180 C500 1080,900 1150,1300 1110 C1800 1060,2300 1150,3160 1060 L3160 1778 L0 1778 Z" fill="url(#d1)"/>'
b+='<path d="M0 1330 C400 1250,900 1290,1350 1236 C1500 1220,1600 1226,1700 1250 C2100 1330,2600 1300,3160 1380 L3160 1778 L0 1778 Z" fill="url(#d2)"/>'
# footprints trailing from her to bottom-left
fp=""
pts=[(1530,1262),(1470,1290),(1395,1330),(1300,1380),(1180,1440),(1030,1510),(850,1590),(640,1680),(420,1778)]
for i,(x,y) in enumerate(pts):
    s=0.6+i*0.25; off=(-1)**i*10*s
    fp+=f'<ellipse cx="{x+off:.0f}" cy="{y:.0f}" rx="{9*s:.0f}" ry="{4*s:.0f}" fill="#06141a" opacity=".55"/>'
b+=fp
b+=fig(STAND,1520,1000,0.26,"#0a1218")
b+='<path d="M0 1610 C700 1540,1400 1600,2000 1570 C2500 1550,2900 1600,3160 1580 L3160 1778 L0 1778 Z" fill="url(#d3)" opacity=".9"/>'
open('s8.svg','w').write(svg(W,H,b))
# ---- 9: profile mask (white on black)
open('m9.svg','w').write(svg(W,H,f'<rect width="{W}" height="{H}" fill="#000"/><g transform="translate(560,180) scale(1.6)"><path d="{PROFILE}" fill="#fff"/></g>'))
# ---- 10: her before the eye (transparent layer)
open('l10.svg','w').write(svg(W,H, fig(STAND,1200,1176,0.41,"#0e0f12")))
# ---- 11: her climbing toward him
open('l11.svg','w').write(svg(W,H, f'<g transform="rotate(-6 1240 1016)">'+fig(STAND,1212,877,0.14,"#13222f",flip=True)+'</g>'))
# ---- 12: night, side by side
MAN_HEAD="M140 40 C140 -5,260 -5,260 40 C266 80,262 140,246 160 L154 160 C138 140,134 80,140 40 Z"
MAN_BODY="M100 200 C140 184,260 184,300 200 C342 262,370 380,386 470 C396 520,390 552,358 560 L42 560 C10 552,4 520,14 470 C30 380,58 262,100 200 Z"
MAN=[MAN_HEAD,"M182 150 L218 150 L222 210 L178 210 Z",MAN_BODY]
defs12='''<defs>
<linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060d"/><stop offset=".6" stop-color="#151a32"/><stop offset="1" stop-color="#3a3354"/></linearGradient>
<radialGradient id="mg"><stop offset="0" stop-color="#cfe6ea" stop-opacity=".35"/><stop offset="1" stop-color="#cfe6ea" stop-opacity="0"/></radialGradient>
<linearGradient id="dn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1c26"/><stop offset="1" stop-color="#03080c"/></linearGradient>
<linearGradient id="dn2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#18303c"/><stop offset="1" stop-color="#0a161d"/></linearGradient>
</defs>'''
random.seed(11)
b=defs12+f'<rect width="{W}" height="{H}" fill="url(#n)"/>'+stars(700,1200,1)
b+='<circle cx="2420" cy="430" r="420" fill="url(#mg)"/><circle cx="2420" cy="430" r="120" fill="#d9ecee" opacity=".55"/><circle cx="2420" cy="430" r="52" fill="#5fa3a8" opacity=".4"/><circle cx="2420" cy="430" r="24" fill="#0c1a22" opacity=".7"/><circle cx="2402" cy="414" r="9" fill="#fff" opacity=".9"/>'
b+='<path d="M0 1300 C600 1220,1100 1280,1700 1230 C2300 1180,2800 1260,3160 1220 L3160 1778 L0 1778 Z" fill="url(#dn2)"/>'
b+='<path d="M0 1560 C500 1500,1000 1470,1450 1400 C1600 1380,1720 1382,1850 1410 C2300 1500,2800 1520,3160 1560 L3160 1778 L0 1778 Z" fill="url(#dn)"/>'
b+=fig(SIT,1470,1222,0.31,"#03070a")+fig(MAN,1610,1196,0.37,"#03070a")
open('s12.svg','w').write(svg(W,H,b))
