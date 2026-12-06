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
# --- 1 加油站（真實加油站配色） ---
def hazard(x,y,w,h):
    out=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#F6C343"/>'
    out+=f'<clipPath id="hz"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#hz)">'
    for i in range(-2,int(w/60)+3):
        out+=f'<path d="M{x+i*60} {y+h} L{x+i*60+30} {y+h} L{x+i*60+30+h} {y} L{x+i*60+h} {y}Z" fill="#3B2F2A"/>'
    return out+'</g>'
def pumpbox(x,y):
    return f"""<g>
<rect x="{x}" y="{y}" width="300" height="560" rx="36" fill="#E2483C"/>
<rect x="{x}" y="{y}" width="300" height="120" rx="36" fill="#C9372D"/>
<rect x="{x+40}" y="{y+150}" width="220" height="130" rx="18" fill="#2E3440"/>
<rect x="{x+65}" y="{y+180}" width="120" height="24" rx="8" fill="#F6C343"/>
<rect x="{x+65}" y="{y+225}" width="80" height="24" rx="8" fill="#8CCB9F"/>
<rect x="{x+40}" y="{y+310}" width="220" height="180" rx="18" fill="#FFFFFF"/>
<path d="M{x+150} {y+335} C{x+120} {y+375} {x+105} {y+400} {x+105} {y+420} A45 45 0 0 0 {x+195} {y+420} C{x+195} {y+400} {x+180} {y+375} {x+150} {y+335}Z" fill="#E2483C"/>
</g>"""
station=f"""
<rect x="0" y="1560" width="3000" height="440" fill="#D8D2C7"/>
<rect x="0" y="1560" width="3000" height="26" fill="#C4BDB1"/>
<g fill="#FFFFFF">{''.join(f'<rect x="{x}" y="1880" width="160" height="26" rx="13"/>' for x in range(80,3000,300))}</g>
<!-- 價格看板 -->
<rect x="2560" y="400" width="60" height="1200" fill="#9A938A"/>
<rect x="2390" y="220" width="400" height="520" rx="40" fill="#E2483C"/>
<rect x="2420" y="250" width="340" height="120" rx="24" fill="#FFFFFF"/>
<path d="M2590 270 C2565 300 2552 320 2552 336 A38 38 0 0 0 2628 336 C2628 320 2615 300 2590 270Z" fill="#E2483C"/>
<rect x="2420" y="400" width="340" height="90" rx="18" fill="#2E3440"/><rect x="2450" y="425" width="170" height="40" rx="10" fill="#F6C343"/>
<rect x="2420" y="510" width="340" height="90" rx="18" fill="#2E3440"/><rect x="2450" y="535" width="130" height="40" rx="10" fill="#8CCB9F"/>
<rect x="2420" y="620" width="340" height="90" rx="18" fill="#2E3440"/><rect x="2450" y="645" width="200" height="40" rx="10" fill="#8EC9E8"/>
<!-- 柱子 -->
<rect x="300" y="640" width="90" height="960" fill="#EDE8E0"/><rect x="300" y="1180" width="90" height="60" fill="#E2483C"/>
<rect x="1990" y="640" width="90" height="960" fill="#EDE8E0"/><rect x="1990" y="1180" width="90" height="60" fill="#E2483C"/>
<!-- 雨棚 -->
<rect x="150" y="380" width="2080" height="80" rx="20" fill="#FFFFFF"/>
<rect x="150" y="440" width="2080" height="150" fill="#E2483C"/>
<rect x="150" y="590" width="2080" height="36" fill="#F6C343"/>
<rect x="190" y="626" width="2000" height="40" fill="#8A847B"/>
<g fill="#FFFBE8">{''.join(f'<ellipse cx="{x}" cy="668" rx="70" ry="16"/>' for x in range(420,2000,380))}</g>
<g fill="#FFF6C9" opacity="0.35">{''.join(f'<path d="M{x-70} 675 L{x+70} 675 L{x+170} 1100 L{x-170} 1100Z"/>' for x in range(420,2000,380))}</g>
<!-- 加油島 -->
{hazard(440,1600,560,60)}
<rect x="420" y="1560" width="600" height="50" rx="14" fill="#BDB6AA"/>
{pumpbox(520,1010)}
<rect x="820" y="1170" width="60" height="140" rx="22" fill="#3B2F2A"/>
<path d="M850 1300 C880 1600 990 1620 1070 1470" stroke="#3B2F2A" stroke-width="34" fill="none" stroke-linecap="round"/>
<rect x="1040" y="1420" width="90" height="55" rx="20" fill="#3B2F2A" transform="rotate(-20 1085 1447)"/>
"""
s1=BASE.replace('fill="#FFFFFF"/>','fill="#FFFFFF" opacity="0.7"/>',1)+station+CAR(1080,GY-625*0.9,lines=False)+TRACTOR(2120,GY-870*0.8,0.8)+heart(1430,900,1.4)+heart(1620,800,1.0,"#F2654B")+heart(1290,780,0.8,"#F6B93B")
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
