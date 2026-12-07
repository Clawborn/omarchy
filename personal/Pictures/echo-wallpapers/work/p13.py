import random, math
W,H=3160,1778; random.seed(5)
def stars(n,ymax): return "".join(f'<circle cx="{random.uniform(0,W):.0f}" cy="{random.uniform(0,ymax):.0f}" r="{random.choice([1.4,2,2.6])}" fill="#fff" opacity="{random.uniform(.15,.6):.2f}"/>' for _ in range(n))
def lights(n,box):
    x0,y0,x1,y1=box; cols=["#ffd7a0","#f6a38f","#bfe9e2","#fff1c9","#e6b8ff"]; o=""
    for _ in range(n):
        r=random.choice([4,6,8,12,18,26]); o+=f'<circle cx="{random.uniform(x0,x1):.0f}" cy="{random.uniform(y0,y1):.0f}" r="{r}" fill="{random.choice(cols)}" opacity="{random.uniform(.25,.8):.2f}" filter="url(#{"b2" if r>10 else "b1"})"/>'
    return o
defs='''<defs>
<filter id="b1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2"/></filter>
<filter id="b2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>
<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
<filter id="bg" ><feGaussianBlur stdDeviation="3"/></filter>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121433"/><stop offset=".45" stop-color="#3d3a6b"/><stop offset=".8" stop-color="#b86f86"/><stop offset="1" stop-color="#f08a72"/></linearGradient>
<radialGradient id="mg"><stop offset="0" stop-color="#e8f3f2" stop-opacity=".55"/><stop offset="1" stop-color="#e8f3f2" stop-opacity="0"/></radialGradient>
<radialGradient id="iris" cx=".45" cy=".4"><stop offset="0" stop-color="#bff0e6"/><stop offset=".45" stop-color="#4fb2ae"/><stop offset="1" stop-color="#1d5d66"/></radialGradient>
<linearGradient id="skin" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffd8c0"/><stop offset=".55" stop-color="#f2bea6"/><stop offset="1" stop-color="#c98f82"/></linearGradient>
<linearGradient id="neck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b07a72"/><stop offset="1" stop-color="#e3ad98"/></linearGradient>
<radialGradient id="blush"><stop offset="0" stop-color="#ff8f8a" stop-opacity=".45"/><stop offset="1" stop-color="#ff8f8a" stop-opacity="0"/></radialGradient>
<linearGradient id="hair" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2b2232"/><stop offset=".5" stop-color="#151119"/><stop offset="1" stop-color="#0b090e"/></linearGradient>
<linearGradient id="coat" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2f5a62"/><stop offset=".5" stop-color="#1d3d46"/><stop offset="1" stop-color="#11252c"/></linearGradient>
<linearGradient id="scarf" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f38b6c"/><stop offset=".5" stop-color="#d9584a"/><stop offset="1" stop-color="#b8423c"/></linearGradient>
</defs>'''
bg=f'''<rect width="{W}" height="{H}" fill="url(#sky)"/>{stars(220,900)}
<circle cx="2470" cy="470" r="560" fill="url(#mg)"/>
<circle cx="2470" cy="470" r="190" fill="#e9f3f1" opacity=".55"/>
<circle cx="2470" cy="470" r="86" fill="#7cc2bf" opacity=".35"/><circle cx="2470" cy="470" r="40" fill="#1b2d36" opacity=".45"/><circle cx="2446" cy="446" r="13" fill="#fff" opacity=".7"/>
<g filter="url(#bg)">
<path d="M0 1080 L260 900 L420 980 L700 760 L900 900 L1100 820 L1380 1000 L1700 860 L1980 980 L2260 780 L2520 930 L2800 840 L3160 980 L3160 1778 L0 1778 Z" fill="#6a5b8a"/>
<path d="M700 760 L760 850 L720 840 L680 900 L640 820 Z M2260 780 L2320 860 L2280 850 L2240 900 L2200 840 Z" fill="#c8b6d6" opacity=".6"/>
<path d="M0 1260 L320 1060 L600 1180 L940 980 L1240 1150 L1600 1040 L1980 1200 L2380 1000 L2760 1160 L3160 1060 L3160 1778 L0 1778 Z" fill="#3e3a66"/>
<path d="M0 1470 C500 1360,1000 1410,1500 1340 C2100 1260,2700 1380,3160 1320 L3160 1778 L0 1778 Z" fill="#232347"/>
</g>{lights(40,(1900,200,3100,1500))}{lights(18,(80,200,900,1400))}'''
# ---- girl, centered x~1300
cx=1300
g=f'''
<!-- back hair -->
<path d="M1010 640 C980 420,1120 270,1300 262 C1490 270,1630 400,1606 640 C1600 780,1640 900,1700 980 C1640 1010,1560 1000,1520 960 L1090 960 C1040 1000,960 1000,910 970 C980 880,1016 780,1010 640 Z" fill="url(#hair)"/>
<!-- wind strands -->
<path d="M1586 540 C1660 520,1720 548,1800 520 C1860 500,1900 470,1960 480 C1900 500,1870 540,1800 566 C1730 590,1660 586,1600 600 Z" fill="#141018"/>
<path d="M1608 690 C1700 676,1780 700,1870 668 C1930 646,1980 640,2040 660 C1970 668,1930 704,1860 724 C1770 750,1700 744,1630 760 Z" fill="#141018"/>
<path d="M1640 860 C1720 850,1790 872,1860 850 C1900 838,1940 834,1980 846 C1930 858,1890 886,1830 900 C1760 916,1710 912,1670 930 Z" fill="#141018"/>
<path d="M1600 610 C1690 620,1770 640,1850 620" stroke="#2c2434" stroke-width="5" fill="none"/>
<!-- neck -->
<path d="M1225 900 L1375 900 L1390 1120 L1210 1120 Z" fill="url(#neck)"/>
<path d="M1225 930 C1270 980,1340 980,1378 930 L1380 990 C1340 1020,1260 1020,1222 990 Z" fill="#8f5f5c" opacity=".55"/>
<!-- coat -->
<path transform="translate(0,-48)" d="M760 1830 C770 1480,850 1250,1060 1150 C1140 1112,1220 1100,1300 1100 C1380 1100,1460 1112,1540 1150 C1750 1250,1830 1480,1840 1830 Z" fill="url(#coat)"/>
<path transform="translate(0,-48)" d="M1060 1150 C1150 1240,1220 1400,1250 1778 L1180 1778 C1150 1450,1080 1300,990 1200 Z" fill="#3f7178" opacity=".55"/>
<path transform="translate(0,-48)" d="M1540 1150 C1450 1240,1380 1400,1350 1778 L1420 1778 C1450 1450,1520 1300,1610 1200 Z" fill="#0c1b21" opacity=".55"/>
<path transform="translate(0,-48)" d="M1470 1140 C1520 1300,1560 1500,1580 1778 L1640 1778 C1620 1500,1580 1300,1520 1160 Z" fill="#6b4a36"/>
<circle cx="1300" cy="1452" r="11" fill="#0d1a1f"/><circle cx="1300" cy="1592" r="11" fill="#0d1a1f"/>
<!-- face -->
<path d="M1088 600 C1088 790,1175 930,1300 952 C1425 930,1512 790,1512 600 C1512 430,1420 360,1300 360 C1180 360,1088 430,1088 600 Z" fill="url(#skin)"/>
<path d="M1430 520 C1490 640,1480 820,1380 930 C1440 905,1505 810,1512 640 C1512 580,1480 540,1430 520 Z" fill="#b87c76" opacity=".35"/>
<ellipse cx="1175" cy="790" rx="70" ry="40" fill="url(#blush)"/><ellipse cx="1425" cy="790" rx="70" ry="40" fill="url(#blush)"/>
'''
# freckles
random.seed(9)
for _ in range(34):
    side=random.choice([-1,1]); x=cx+side*random.uniform(40,150); y=random.uniform(730,820)
    g+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(2,4):.1f}" fill="#b0705e" opacity="{random.uniform(.35,.7):.2f}"/>'
def eye(ex,ey,flip,k=0.8):
    s=-1 if flip else 1
    p=lambda dx,dy:f"{ex+s*dx*k:.0f} {ey+dy*k:.0f}"
    gx=ex+10; gy=ey-10*k
    shape=f"M{p(-70,6)} C{p(-46,-50)} {p(44,-56)} {p(80,-12)} C{p(52,30)} {p(-30,38)} {p(-70,6)} Z"
    return f'''
<path d="{shape}" fill="#fbf7f4"/>
<clipPath id="ec{ex}"><path d="{shape}"/></clipPath>
<g clip-path="url(#ec{ex})"><circle cx="{gx}" cy="{gy:.0f}" r="{36*k:.0f}" fill="url(#iris)"/><circle cx="{gx}" cy="{gy:.0f}" r="{36*k:.0f}" fill="none" stroke="#123c44" stroke-width="4"/>
<circle cx="{gx+1}" cy="{gy:.0f}" r="{14*k:.0f}" fill="#08151a"/><path d="M{p(-90,-70)} L{p(90,-70)} L{p(90,-26)} C{p(44,-48)} {p(-44,-44)} {p(-90,-6)} Z" fill="#b8948c" opacity=".3"/></g>
<circle cx="{gx-9}" cy="{gy-11:.0f}" r="7" fill="#fff"/><circle cx="{gx+11}" cy="{gy+8:.0f}" r="3" fill="#fff" opacity=".8"/>
<path d="M{p(-74,8)} C{p(-50,-58)} {p(46,-64)} {p(86,-12)} C{p(56,-48)} {p(-42,-52)} {p(-74,8)} Z" fill="#1a1216"/>
<path d="M{p(84,-12)} L{p(104,-30)} M{p(76,-26)} L{p(94,-48)} M{p(62,-38)} L{p(76,-62)}" stroke="#1a1216" stroke-width="4" stroke-linecap="round"/>
<path d="M{p(-54,22)} C{p(-16,38)} {p(40,32)} {p(72,8)}" stroke="#a06a64" stroke-width="2.5" fill="none" opacity=".6"/>
<path d="M{p(-60,-86)} C{p(-20,-108)} {p(50,-110)} {p(100,-80)}" stroke="#3a2620" stroke-width="13" fill="none" stroke-linecap="round"/>'''
g+=eye(1192,690,True)+eye(1408,690,False)
g+='''
<path d="M1306 740 C1312 770,1322 790,1328 806 C1318 818,1302 820,1290 814" stroke="#a5665e" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>
<circle cx="1314" cy="800" r="6" fill="#fff" opacity=".5"/>
<path d="M1268 868 C1288 858,1322 858,1338 868 C1330 892,1278 894,1268 868 Z" fill="#8a3e44"/>
<path d="M1278 872 C1294 877,1318 877,1330 872 C1322 886,1286 888,1278 872 Z" fill="#d97a78"/>
<!-- bangs -->
<path d="M1050 600 C1040 400,1150 300,1300 298 C1460 300,1570 400,1556 600 C1546 570,1534 545,1522 536 Q1508 560,1496 580 Q1484 540,1458 520 Q1446 548,1432 566 Q1416 528,1392 512 Q1378 540,1362 556 Q1344 520,1318 508 Q1302 536,1288 552 Q1270 518,1244 510 Q1230 540,1214 556 Q1196 524,1170 520 Q1156 548,1142 570 Q1124 540,1104 540 Q1088 570,1074 610 Z" fill="url(#hair)"/>
<path d="M1100 420 C1160 340,1250 318,1330 320" stroke="#5c4a6a" stroke-width="14" fill="none" stroke-linecap="round" opacity=".55"/>
<!-- side locks over cheeks -->
<path d="M1050 600 C1060 760,1090 880,1120 960 C1080 960,1040 920,1020 880 C1010 780,1020 680,1050 600 Z" fill="#120e15"/>
<path d="M1556 600 C1560 760,1560 860,1600 950 C1560 950,1520 900,1505 850 C1500 760,1520 680,1556 600 Z" fill="#120e15"/>
<!-- rim light from sunset (left/back) -->
<path d="M1014 700 C990 460,1100 290,1260 266" stroke="#ffb59a" stroke-width="5" fill="none" opacity=".4" filter="url(#b1)"/>
<path transform="translate(0,-48)" d="M770 1760 C780 1480,860 1255,1062 1152" stroke="#ff9f86" stroke-width="7" fill="none" opacity=".5" filter="url(#b1)"/>
<!-- scarf -->
<path transform="translate(0,-48)" d="M1150 1080 C1220 1150,1390 1150,1460 1080 C1500 1110,1510 1170,1480 1210 C1380 1270,1220 1270,1120 1210 C1092 1170,1110 1110,1150 1080 Z" fill="url(#scarf)"/>
<path transform="translate(0,-48)" d="M1180 1130 C1260 1170,1360 1170,1440 1130" stroke="#9e3532" stroke-width="8" fill="none" opacity=".5"/>
<path transform="translate(0,-48)" d="M1440 1120 C1640 1060,1820 1150,2020 1060 C2220 970,2400 1050,2620 930 C2560 1030,2480 1090,2360 1140 C2160 1220,2000 1170,1800 1240 C1660 1290,1540 1260,1470 1210 Z" fill="url(#scarf)"/>
<path transform="translate(0,-48)" d="M1520 1170 C1680 1150,1840 1170,2000 1120 C2160 1070,2300 1080,2460 1030" stroke="#a53c38" stroke-width="10" fill="none" opacity=".45"/>
<path transform="translate(0,-48)" d="M2620 930 L2690 900 M2560 1030 L2640 1040 M2480 1090 L2540 1120" stroke="#d9584a" stroke-width="10" stroke-linecap="round"/>
'''
open('p13.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{defs}{bg}{g}</svg>')
