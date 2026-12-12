# 專屬故事的兩張方案圖：上架版（麥克風廣播）、私藏版（夜晚的寶箱）
import subprocess,sys
base=sys.argv[1]
src=open(base+'/plans/make_plans.py',encoding='utf-8').read()
exec(src[:src.index('# --- 1 加油站')])   # 共用：CAR、TRACTOR、heart、BASE、GROUND、GY
def note(x,y,s,c):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><ellipse cx="0" cy="0" rx="46" ry="34" transform="rotate(-20)"/><rect x="34" y="-230" width="18" height="230" rx="8"/><path d="M52 -230 C120 -200 140 -150 110 -100 C120 -150 90 -175 52 -170Z"/></g>'
def star(x,y,r,c="#F6C343"):
    import math
    pts=' '.join(f'{x+(r if i%2==0 else r*.45)*math.cos(math.pi/2+i*math.pi/5):.0f},{y-(r if i%2==0 else r*.45)*math.sin(math.pi/2+i*math.pi/5):.0f}' for i in range(10))
    return f'<polygon points="{pts}" fill="{c}" stroke="{c}" stroke-width="{r*.25:.0f}" stroke-linejoin="round"/>'
# --- 上架版：麥克風 + 聲波 ---
mic='''<g>
<ellipse cx="1500" cy="1700" rx="230" ry="46" fill="#3B2F2A"/>
<rect x="1478" y="1180" width="44" height="520" rx="20" fill="#5A4A42"/>
<path d="M1330 1000 Q1330 1200 1500 1200 Q1670 1200 1670 1000" stroke="#5A4A42" stroke-width="40" fill="none" stroke-linecap="round"/>
<rect x="1370" y="600" width="260" height="500" rx="130" fill="#E2483C"/>
<rect x="1370" y="600" width="260" height="290" rx="130" fill="#C9372D"/>
<g stroke="#F9EED9" stroke-width="16" stroke-linecap="round" opacity="0.55">
<line x1="1420" y1="700" x2="1580" y2="700"/><line x1="1405" y1="760" x2="1595" y2="760"/><line x1="1405" y1="820" x2="1595" y2="820"/>
</g>
<rect x="1350" y="900" width="300" height="56" rx="28" fill="#F6C343"/>
</g>'''
waves=''.join(f'<path d="M{1500-d} {640+d*0.25:.0f} Q{1500-d-90*k} 850 {1500-d} {1060-d*0.25:.0f}" stroke="{c}" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M{1500+d} {640+d*0.25:.0f} Q{1500+d+90*k} 850 {1500+d} {1060-d*0.25:.0f}" stroke="{c}" stroke-width="34" fill="none" stroke-linecap="round"/>' for d,k,c in [(230,1,"#F6B93B"),(330,1.3,"#8EC9E8"),(430,1.6,"#6BB38A")])
onair='<rect x="1310" y="250" width="380" height="150" rx="40" fill="#FFFFFF"/><circle cx="1400" cy="325" r="42" fill="#E2483C"/><rect x="1470" y="300" width="170" height="50" rx="25" fill="#F2B8A2"/>'
sA=BASE+GROUND+waves+mic+note(950,620,1.2,"#F2654B")+note(2080,560,1.0,"#6BB38A")+note(2250,880,0.8,"#F6B93B")+note(800,900,0.8,"#8EC9E8")+star(1150,330,50)+star(1880,360,40,"#F2654B")+CAR(70,GY-625*0.85,0.85,lines=False)+TRACTOR(2170,GY-870*0.8,0.8)
# --- 私藏版：夜晚、月亮、發光寶箱 ---
night='''<rect width="3000" height="2000" fill="#2C385C"/>
<circle cx="1500" cy="1250" r="1050" fill="#36446B"/>
<circle cx="2480" cy="380" r="170" fill="#FFE9A8"/><circle cx="2400" cy="320" r="150" fill="#2C385C"/>
<path d="M0 1700 Q1500 1480 3000 1700 L3000 2000 L0 2000Z" fill="#5E9C7C"/>
<path d="M0 1820 Q1500 1640 3000 1820 L3000 2000 L0 2000Z" fill="#4C8668"/>'''
glow='<defs><radialGradient id="gl" cx="50%" cy="60%" r="50%"><stop offset="0" stop-color="#FFE9A8" stop-opacity="0.95"/><stop offset="1" stop-color="#FFE9A8" stop-opacity="0"/></radialGradient></defs><ellipse cx="1500" cy="1050" rx="620" ry="560" fill="url(#gl)"/>'
chest='''<g>
<g transform="rotate(-14 1150 1230)"><rect x="1150" y="1060" width="700" height="180" rx="60" fill="#B97A4A"/><rect x="1230" y="1060" width="54" height="180" fill="#E0A93A"/><rect x="1716" y="1060" width="54" height="180" fill="#E0A93A"/></g>
<rect x="1150" y="1220" width="700" height="470" rx="40" fill="#C8874F"/>
<rect x="1150" y="1220" width="700" height="80" fill="#A86C3E"/>
<rect x="1150" y="1430" width="700" height="44" fill="#A86C3E"/>
<rect x="1230" y="1220" width="54" height="470" fill="#F6C343"/><rect x="1716" y="1220" width="54" height="470" fill="#F6C343"/>
<rect x="1430" y="1330" width="140" height="160" rx="30" fill="#F6C343"/>
</g>'''+heart(1455,1360,0.9,"#E2483C")
sB=night+''.join(star(x,y,r,"#FFE9A8") for x,y,r in [(300,300,34),(700,180,24),(1050,420,30),(1900,200,26),(2150,520,22),(600,640,20),(2700,820,26)])+glow+chest+note(1300,900,0.9,"#FFFFFF")+note(1720,820,1.1,"#F6C343")+heart(1460,560,1.0,"#F28B8B")+CAR(70,GY-625*0.85,0.85,lines=False)+TRACTOR(2170,GY-870*0.8,0.8)
for name,body in [('plan-story-public',sA),('plan-story-private',sB)]:
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="3000" height="2000" viewBox="0 0 3000 2000">{body}</svg>'
    open(f'{base}/plans/{name}.svg','w',encoding='utf-8').write(svg)
    subprocess.run(['/opt/homebrew/bin/rsvg-convert','-w','1200','-h','800',f'{base}/plans/{name}.svg','-o',f'{base}/plans/{name}.png'],check=True)
