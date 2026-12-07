import random, math, sys; sys.path.insert(0,'.')
from girl import HAIR, NECK, COAT, ARM_L, ARM_R, LEG_L, LEG_R
W,H=3160,1778
SCARF_LONG="M196 192 C260 176,320 196,400 160 C470 128,540 150,620 112 C580 160,520 190,450 206 C370 226,300 222,214 222 Z"
SCARF_L="M204 192 C140 176,80 196,0 160 C-70 128,-140 150,-220 112 C-180 160,-120 190,-50 206 C30 226,100 222,186 222 Z"
ARM_UP="M282 214 C360 190,440 150,520 112 C534 118,536 134,524 142 C452 182,372 232,296 264 Z"
def girl(x,y,s,flip=False,arm_up=False,rim="#ffb59a",scarf_left=False):
    sx=-s if flip else s; tx=x+(400*s if flip else 0)
    parts=[(LEG_L,"#141a22"),(LEG_R,"#141a22"),(ARM_L,"#1a3a43"),((ARM_UP if arm_up else ARM_R),"#1a3a43"),(COAT,"#1d3d46"),(NECK,"#c08a7e"),(HAIR,"#120e15"),((SCARF_L if scarf_left else SCARF_LONG),"#e0604e")]
    body="".join(f'<path d="{d}" fill="{c}"/>' for d,c in parts)
    if arm_up: body+='<circle cx="528" cy="124" r="15" fill="#e8b7a3"/>'
    rimg="".join(f'<path d="{d}" fill="none" stroke="{rim}" stroke-width="{6/s*0.2:.1f}" opacity=".55"/>' for d in [HAIR,COAT])
    return f'<g transform="translate({tx},{y}) scale({sx},{s})">{body}{rimg}</g>'
MAN=[("M145 78 C145 20,255 20,255 78 C258 120,240 150,200 152 C160 150,142 120,145 78 Z","#0d0d12"),
     ("M172 136 L228 136 L236 200 L164 200 Z","#0d0d12"),
     ("M92 205 C140 186,260 186,308 205 C320 300,326 420,330 560 C334 680,344 780,350 850 L50 850 C56 780,66 680,70 560 C74 420,80 300,92 205 Z","#15151c"),
     ("M88 212 C70 320,64 460,70 600 L96 604 C100 470,108 340,120 240 Z","#101016"),
     ("M312 212 C330 320,336 460,330 600 L304 604 C300 470,292 340,280 240 Z","#101016"),
     ("M150 840 L146 990 L112 994 L112 1000 L184 1000 L186 840 Z","#0b0b0f"),("M214 840 L214 1000 L288 1000 L288 994 L252 990 L250 840 Z","#0b0b0f")]
def man(x,y,s,flip=False,rim="#ffd8a8"):
    sx=-s if flip else s; tx=x+(400*s if flip else 0)
    body="".join(f'<path d="{d}" fill="{c}"/>' for d,c in MAN)
    rimg="".join(f'<path d="{d}" fill="none" stroke="{rim}" stroke-width="{6/s*0.2:.1f}" opacity=".45"/>' for d,_ in MAN[:3])
    return f'<g transform="translate({tx},{y}) scale({sx},{s})">{body}{rimg}</g>'
F='''<filter id="b1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5"/></filter>
<filter id="b2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="b4" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="45"/></filter>'''
def stars(n,ymax,seed):
    r=random.Random(seed); return "".join(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,ymax):.0f}" r="{r.choice([1.4,2,2.6])}" fill="#fff" opacity="{r.uniform(.15,.7):.2f}"/>' for _ in range(n))
def eye_moon(x,y,r,op=.6):
    return f'''<circle cx="{x}" cy="{y}" r="{r*2.6:.0f}" fill="url(#mg)"/><circle cx="{x}" cy="{y}" r="{r}" fill="#eef4f1" opacity="{op}"/>
<circle cx="{x}" cy="{y}" r="{r*.45:.0f}" fill="#7cc2bf" opacity="{op*.6:.2f}"/><circle cx="{x}" cy="{y}" r="{r*.2:.0f}" fill="#1b2d36" opacity="{op*.8:.2f}"/><circle cx="{x-r*.12:.0f}" cy="{y-r*.12:.0f}" r="{r*.07:.0f}" fill="#fff" opacity=".8"/>'''
# ================= 14 above the sea of clouds =================
rnd=random.Random(21)
b=f'''<defs>{F}
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14183a"/><stop offset=".4" stop-color="#4b4a86"/><stop offset=".72" stop-color="#e0899a"/><stop offset="1" stop-color="#ffc49a"/></linearGradient>
<radialGradient id="mg"><stop offset="0" stop-color="#fff2e6" stop-opacity=".55"/><stop offset="1" stop-color="#fff2e6" stop-opacity="0"/></radialGradient>
<linearGradient id="lit" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb08e"/><stop offset="1" stop-color="#c96a76"/></linearGradient>
<linearGradient id="shd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3f78"/><stop offset="1" stop-color="#2a2550"/></linearGradient>
<linearGradient id="far" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b48fb4"/><stop offset="1" stop-color="#d9a3b0"/></linearGradient>
</defs><rect width="{W}" height="{H}" fill="url(#sky)"/>{stars(260,700,4)}
{eye_moon(2440,560,210,.7)}'''
# distant peaks through clouds
b+='<path d="M1900 1150 L2080 960 L2160 1010 L2260 900 L2420 1080 L2500 1040 L2660 1160 Z" fill="url(#far)" opacity=".9"/>'
b+='<path d="M2260 900 L2300 960 L2270 955 L2250 990 L2220 950 Z" fill="#fff3ee" opacity=".8"/>'
b+='<path d="M2700 1180 L2860 1040 L2960 1100 L3160 980 L3160 1200 Z" fill="url(#far)" opacity=".75"/>'
b+='<path d="M0 1120 L160 1000 L300 1080 L420 1020 L560 1160 Z" fill="url(#far)" opacity=".8"/>'
# back cloud layer
def clouds(y0,n,col,op,rx,ry,blur,seed,spread=W):
    r=random.Random(seed); o=""
    for i in range(n):
        x=r.uniform(-200,spread+200); y=y0+r.uniform(-40,60)
        o+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(*rx):.0f}" ry="{r.uniform(*ry):.0f}" fill="{col}" opacity="{op}" filter="url(#{blur})"/>'
    return o
b+=clouds(1170,30,"#f6c6c0",.85,(180,360),(60,110),"b3",1)
# main peak
b+='''<path d="M1150 640 L1230 760 L1300 740 L1420 900 L1520 880 L1700 1100 L1850 1240 L380 1300 L560 1080 L700 1000 L820 860 L930 820 L1040 700 Z" fill="url(#shd)"/>
<path d="M1150 640 L1230 760 L1300 740 L1420 900 L1520 880 L1700 1100 L1850 1240 L1400 1260 L1330 1060 L1250 980 L1200 820 Z" fill="url(#lit)"/>
<path d="M1150 640 L1230 760 L1300 740 L1360 820 L1300 830 L1250 800 L1215 860 L1190 790 Z" fill="#fff1ea"/>
<path d="M1150 640 L1190 790 L1160 760 L1120 820 L1100 760 L1060 790 L1040 700 Z" fill="#a69ad0"/>
<path d="M1420 900 L1460 960 L1430 950 L1400 990 L1380 940 Z" fill="#ffe2d6" opacity=".9"/>
<path d="M1200 820 L1250 980 L1330 1060 L1400 1260" stroke="#b35d6c" stroke-width="6" fill="none" opacity=".5"/>
<path d="M1150 640 L1040 700 L930 820" stroke="#ffd2c2" stroke-width="3" fill="none" opacity=".4"/>'''
# her on summit
b+=girl(1131,516,0.125,flip=True,rim="#ffd0b8")
# birds
for i in range(9):
    x=1500+rnd.uniform(0,600); y=560+rnd.uniform(-80,80); s=rnd.uniform(8,13)
    b+=f'<path d="M{x-s:.0f} {y:.0f} Q{x-s/2:.0f} {y-s*.6:.0f} {x:.0f} {y:.0f} Q{x+s/2:.0f} {y-s*.6:.0f} {x+s:.0f} {y:.0f}" stroke="#3a2a40" stroke-width="2.6" fill="none" opacity=".75"/>'
# front cloud sea
b+=clouds(1300,40,"#fbd6cf",.95,(220,420),(70,130),"b3",2)
for i in range(55):
    x=rnd.uniform(-100,3260); y=rnd.uniform(1260,1330); r=rnd.uniform(50,130)
    b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#ffe4dc" opacity=".9" filter="url(#b2)"/>'
for i in range(40):
    x=rnd.uniform(-100,3260); y=rnd.uniform(1440,1520); r=rnd.uniform(70,160)
    b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#f0bfca" opacity=".85" filter="url(#b2)"/>'
b+=clouds(1430,40,"#e7b3c0",.95,(260,480),(80,150),"b3",3)
b+=clouds(1600,40,"#b993b8",.95,(300,520),(90,160),"b3",4)
b+=f'<rect y="1650" width="{W}" height="128" fill="#9d7fa8" filter="url(#b3)"/>'
# rising lights
for _ in range(70):
    r=rnd.choice([3,4,6,9,14]); x=rnd.uniform(300,2900); y=rnd.uniform(600,1500)
    b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{rnd.choice(["#fff1c9","#ffd7a0","#bfe9e2","#ffc0b0"])}" opacity="{rnd.uniform(.3,.85):.2f}" filter="url(#{"b2" if r>8 else "b1"})"/>'
open('s14.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{b}</svg>')

# ================= 15 the light bridge =================
rnd=random.Random(33)
b=f'''<defs>{F}
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070a1c"/><stop offset=".5" stop-color="#1d2350"/><stop offset=".85" stop-color="#5a3f6e"/><stop offset="1" stop-color="#8a5070"/></linearGradient>
<radialGradient id="mg"><stop offset="0" stop-color="#d8eef0" stop-opacity=".35"/><stop offset="1" stop-color="#d8eef0" stop-opacity="0"/></radialGradient>
<linearGradient id="cl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0b0f1c"/><stop offset=".85" stop-color="#1a2034"/><stop offset="1" stop-color="#2c2a44"/></linearGradient>
<linearGradient id="cr" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#0b0f1c"/><stop offset=".85" stop-color="#1a2034"/><stop offset="1" stop-color="#2c2a44"/></linearGradient>
<linearGradient id="abyss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3360" stop-opacity="0"/><stop offset="1" stop-color="#05060c"/></linearGradient>
<radialGradient id="warm"><stop offset="0" stop-color="#ffcf8a" stop-opacity=".55"/><stop offset="1" stop-color="#ffcf8a" stop-opacity="0"/></radialGradient>
</defs><rect width="{W}" height="{H}" fill="url(#sky)"/>{stars(650,1100,8)}
{eye_moon(1600,360,150,.45)}
<path d="M900 1150 L1150 980 L1300 1060 L1480 930 L1660 1050 L1860 960 L2100 1120 L2300 1200 L800 1250 Z" fill="#2c2748" opacity=".9"/>
<path d="M1000 1250 L1250 1120 L1500 1190 L1750 1090 L2050 1210 L2200 1300 L1000 1320 Z" fill="#1c1a33"/>
<rect x="900" y="1150" width="1400" height="628" fill="url(#abyss)"/>'''
b+="".join(f'<ellipse cx="{rnd.uniform(1000,2200):.0f}" cy="{rnd.uniform(1300,1560):.0f}" rx="{rnd.uniform(200,380):.0f}" ry="{rnd.uniform(30,60):.0f}" fill="#8f86b8" opacity=".22" filter="url(#b3)"/>' for _ in range(14))
# cliffs
b+='<path d="M0 1080 L700 1060 L900 1072 L1080 1090 L1110 1130 L1080 1220 L1120 1330 L1060 1460 L1100 1600 L1040 1778 L0 1778 Z" fill="url(#cl)"/>'
b+='<path d="M1080 1090 L1110 1130 L1080 1220 L1120 1330 L1060 1460" stroke="#6a5a8a" stroke-width="5" fill="none" opacity=".6"/>'
b+='<path d="M3160 980 L2500 970 L2280 985 L2120 1000 L2096 1040 L2130 1150 L2080 1280 L2120 1420 L2070 1600 L2110 1778 L3160 1778 Z" fill="url(#cr)"/>'
b+='<path d="M2120 1000 L2096 1040 L2130 1150 L2080 1280" stroke="#6a5a8a" stroke-width="5" fill="none" opacity=".6"/>'
b+='<path d="M0 1080 L700 1060 L900 1072 L1080 1090" stroke="#ffcf8a" stroke-width="4" fill="none" opacity=".35"/><path d="M3160 980 L2500 970 L2280 985 L2120 1000" stroke="#ffcf8a" stroke-width="4" fill="none" opacity=".25"/>'
# glow around her hand & bridge
b+='<circle cx="1110" cy="800" r="420" fill="url(#warm)"/><circle cx="1600" cy="640" r="520" fill="url(#warm)" opacity=".5"/>'
# bridge particles along quadratic bezier from hand to right edge, last 12% still forming
P0=(1085,812); P1=(1600,380); P2=(2150,985)
def qb(t): return ((1-t)**2*P0[0]+2*(1-t)*t*P1[0]+t*t*P2[0], (1-t)**2*P0[1]+2*(1-t)*t*P1[1]+t*t*P2[1])
cols=["#fff3d0","#ffd38a","#ffb88f","#bff0e6","#f7c6ff"]
# soft core band
pts=" ".join(f"{qb(i/60)[0]:.0f},{qb(i/60)[1]:.0f}" for i in range(0,53))
b+=f'<polyline points="{pts}" fill="none" stroke="#ffd9a0" stroke-width="40" opacity=".25" filter="url(#b3)"/>'
b+=f'<polyline points="{pts}" fill="none" stroke="#fff1d0" stroke-width="8" opacity=".45" filter="url(#b1)"/>'
for i in range(900):
    t=rnd.random()**1.15
    if t>0.88 and rnd.random()<0.7: continue
    x,y=qb(t); spread=14+40*t
    x+=rnd.gauss(0,spread); y+=rnd.gauss(0,spread*0.7)
    r=rnd.choice([2,3,3,4,5,7,10,16])
    b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{rnd.choice(cols)}" opacity="{rnd.uniform(.35,.95):.2f}" filter="url(#{"b2" if r>6 else "b1"})"/>'
# drifting stray lights towards him
for i in range(40):
    x=rnd.uniform(1950,2250); y=rnd.uniform(760,1000); r=rnd.choice([2,3,5])
    b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff1c9" opacity="{rnd.uniform(.2,.7):.2f}" filter="url(#b1)"/>'
# characters
b+=girl(890,762,0.33,arm_up=True,rim="#ffcf8a",scarf_left=True)
b+=man(2160,598,0.39,flip=True,rim="#ffcf8a")
open('s15.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{b}</svg>')
