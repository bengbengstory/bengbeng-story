import re,subprocess,sys
base=sys.argv[1]
s=open(base+'/cover.svg',encoding='utf-8').read()
car=s[s.index('  <!-- 蹦蹦'):s.index('  <!-- 慢慢')]
car_in=car[car.index('>',car.index('<g transform'))+1:car.rindex('</g>')]
tr=s[s.index('  <!-- 慢慢'):s.index('</svg>')]
tr_in=tr[tr.index('>',tr.index('<g transform'))+1:tr.rindex('</g>')]
car_still=car_in[:car_in.index('    <!-- 速度線 -->')]+car_in[car_in.index('    <!-- 車身 -->'):]
def CAR(x,y,sc=0.9,rot=-4,lines=True): return f'<g transform="translate({x} {y}) scale({sc}) rotate({rot} 520 260)">{car_in if lines else car_still}</g>'
def TRACTOR(x,y,sc=0.85,flip=True):
    f=f'translate({x+(960*sc if flip else 0)} {y}) scale({-sc if flip else sc} {sc})'
    return f'<g transform="{f}">{tr_in}</g>'
def heart(x,y,s,c="#F28B8B"): return f'<path transform="translate({x} {y}) scale({s})" d="M0 30 C0 -10 50 -10 50 25 C50 -10 100 -10 100 30 C100 65 50 85 50 100 C50 85 0 65 0 30Z" fill="{c}"/>'
BASE='''<rect width="3000" height="2000" fill="#F9EED9"/>
<circle cx="1500" cy="1250" r="1050" fill="#FFFFFF"/>
<circle cx="1720" cy="1420" r="930" fill="#F9EED9"/>
'''
GROUND='''<path d="M0 1700 Q1500 1480 3000 1700 L3000 2000 L0 2000Z" fill="#8CCB9F"/>
<path d="M0 1820 Q1500 1640 3000 1820 L3000 2000 L0 2000Z" fill="#6BB38A"/>
'''
GY=1690  # wheels baseline
# --- 1 加油站 ---
pump='''<g>
<rect x="420" y="980" width="400" height="720" rx="60" fill="#6BB38A"/>
<rect x="400" y="930" width="440" height="110" rx="45" fill="#4E9A70"/>
<rect x="490" y="1080" width="260" height="170" rx="28" fill="#FFFFFF"/>
<path d="M620 1120 C590 1160 575 1185 575 1205 A45 45 0 0 0 665 1205 C665 1185 650 1160 620 1120Z" fill="#F6B93B"/>
<rect x="470" y="1330" width="300" height="60" rx="30" fill="#4E9A70"/>
<rect x="380" y="1660" width="480" height="70" rx="30" fill="#3B2F2A"/>
<rect x="820" y="1180" width="70" height="150" rx="25" fill="#3B2F2A"/>
<path d="M870 1320 C900 1600 1000 1620 1060 1470" stroke="#3B2F2A" stroke-width="34" fill="none" stroke-linecap="round"/>
<rect x="1035" y="1420" width="90" height="55" rx="20" fill="#3B2F2A" transform="rotate(-20 1080 1447)"/>
</g>'''
s1=BASE+pump+GROUND+CAR(1080,GY-625*0.9,lines=False)+TRACTOR(2030,GY-870*0.85)+heart(1500,760,1.6)+heart(1700,640,1.1,"#F2654B")+heart(1340,600,0.9,"#F6B93B")
# --- 2 信箱 ---
mail='''<g>
<rect x="1450" y="1180" width="100" height="540" fill="#8A6A55"/>
<path d="M1260 1000 Q1260 840 1420 840 L1580 840 Q1740 840 1740 1000 L1740 1200 L1260 1200Z" fill="#F2654B"/>
<path d="M1300 1200 L1300 1010 Q1300 900 1420 900 L1440 900" stroke="#E04E36" stroke-width="20" fill="none"/>
<rect x="1745" y="880" width="30" height="300" rx="12" fill="#3B2F2A"/>
<path d="M1775 880 L1930 920 L1775 980Z" fill="#F6B93B"/>
</g>'''
def env(x,y,r,sc=1):
    return f'''<g transform="translate({x} {y}) rotate({r}) scale({sc})"><rect x="-130" y="-85" width="260" height="170" rx="18" fill="#FFFFFF" stroke="#3B2F2A" stroke-width="14"/><path d="M-122 -76 L0 20 L122 -76" stroke="#3B2F2A" stroke-width="14" fill="none" stroke-linejoin="round"/>{heart(-28,-10,0.55)}</g>'''
s2=BASE+GROUND+mail+env(1180,650,-14,0.9)+env(1620,520,10,1.1)+env(2050,700,18,0.8)+heart(950,880,0.9,"#F6B93B")+heart(2250,520,0.8,"#F2654B")+CAR(330,GY-625*0.9)+TRACTOR(2150,GY-870*0.85)
# --- 3 生日 ---
def flags():
    out='<path d="M0 260 Q1500 620 3000 260" stroke="#8A6A55" stroke-width="12" fill="none"/>'
    cols=["#F2654B","#F6B93B","#6BB38A","#8EC9E8"]
    for i in range(13):
        t=(i+0.5)/13; x=3000*t; y=(1-t)**2*260+2*(1-t)*t*620+t*t*260
        out+=f'<path d="M{x-80:.0f} {y-6:.0f} L{x+80:.0f} {y-6:.0f} L{x:.0f} {y+170:.0f}Z" fill="{cols[i%4]}"/>'
    return out
cake='''<g>
<rect x="1150" y="1380" width="700" height="330" rx="40" fill="#F2B8A2"/>
<path d="M1150 1440 Q1210 1520 1270 1440 Q1330 1520 1390 1440 Q1450 1520 1510 1440 Q1570 1520 1630 1440 Q1690 1520 1750 1440 Q1810 1520 1850 1440 L1850 1420 Q1850 1380 1810 1380 L1190 1380 Q1150 1380 1150 1420Z" fill="#FFFFFF"/>
<rect x="1270" y="1130" width="460" height="270" rx="36" fill="#F6D58A"/>
<path d="M1270 1190 Q1320 1260 1370 1190 Q1420 1260 1470 1190 Q1520 1260 1570 1190 Q1620 1260 1670 1190 Q1700 1240 1730 1190 L1730 1170 Q1730 1130 1690 1130 L1310 1130 Q1270 1130 1270 1170Z" fill="#FFFFFF"/>
<rect x="1360" y="960" width="44" height="170" rx="16" fill="#8EC9E8"/>
<rect x="1478" y="940" width="44" height="190" rx="16" fill="#F2654B"/>
<rect x="1596" y="960" width="44" height="170" rx="16" fill="#6BB38A"/>
<path d="M1382 900 C1360 930 1365 955 1382 955 C1399 955 1404 930 1382 900Z" fill="#F6B93B"/>
<path d="M1500 880 C1478 910 1483 935 1500 935 C1517 935 1522 910 1500 880Z" fill="#F6B93B"/>
<path d="M1618 900 C1596 930 1601 955 1618 955 C1635 955 1640 930 1618 900Z" fill="#F6B93B"/>
<circle cx="1260" cy="1560" r="22" fill="#F2654B"/><circle cx="1500" cy="1600" r="22" fill="#6BB38A"/><circle cx="1740" cy="1560" r="22" fill="#F6B93B"/>
</g>'''
def gift(x,y,w,c,rib):
    return f'<g><rect x="{x}" y="{y}" width="{w}" height="{w*0.85:.0f}" rx="20" fill="{c}"/><rect x="{x+w/2-22:.0f}" y="{y}" width="44" height="{w*0.85:.0f}" fill="{rib}"/><rect x="{x-15}" y="{y-40}" width="{w+30}" height="70" rx="18" fill="{c}"/><rect x="{x+w/2-22:.0f}" y="{y-40}" width="44" height="70" fill="{rib}"/><path d="M{x+w/2:.0f} {y-40} C{x+w/2-90:.0f} {y-150} {x+w/2-130:.0f} {y-40} {x+w/2:.0f} {y-40} C{x+w/2+130:.0f} {y-40} {x+w/2+90:.0f} {y-150} {x+w/2:.0f} {y-40}Z" fill="{rib}"/></g>'
s3=BASE+flags()+GROUND+cake+gift(980,1500,200,"#8EC9E8","#F2654B")+gift(1880,1530,170,"#F6B93B","#6BB38A")+CAR(70,GY-625*0.85,0.85,lines=False)+TRACTOR(2170,GY-870*0.8,0.8)
for name,body in [('plan-sponsor',s1),('plan-free',s2),('plan-custom',s3)]:
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="3000" height="2000" viewBox="0 0 3000 2000">{body}</svg>'
    open(f'{base}/plans/{name}.svg','w',encoding='utf-8').write(svg)
    subprocess.run(['/opt/homebrew/bin/rsvg-convert','-w','1200','-h','800',f'{base}/plans/{name}.svg','-o',f'{base}/plans/{name}.png'],check=True)
