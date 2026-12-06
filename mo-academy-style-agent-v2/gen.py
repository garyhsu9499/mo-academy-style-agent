import math, random
# ===== 風格常數（與專案指示一致）=====
CREAM="#F4EBDD"; INK="#1F3A5F"; CORAL="#E8684A"; MUSTARD="#E9B949"; MINT="#7FB7A4"
SW=4  # 統一描邊粗細
FONT="Noto Sans CJK TC"

def star(cx,cy,r,fill=MUSTARD,stroke=INK,sw=SW):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*0.45
        pts.append(f"{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'

def wave(x,y,w,color=INK,amp=8,n=4,sw=SW):
    seg=w/n; d=f"M{x},{y}"
    for i in range(n):
        d+=f" q{seg/4},{-amp*2} {seg/2},0 t{seg/2},0"
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'

def defs():
    return f'''<defs>
<pattern id="paper" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="4" cy="6" r="1.4" fill="{INK}" fill-opacity="0.07"/><circle cx="15" cy="17" r="1.1" fill="{INK}" fill-opacity="0.05"/></pattern>
<pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r="3" fill="{INK}" fill-opacity="0.18"/></pattern>
</defs>'''

def bg(w,h):
    return f'<rect width="{w}" height="{h}" fill="{CREAM}"/><rect width="{w}" height="{h}" fill="url(#paper)"/>'

def text(x,y,s,size,fill=INK,weight=400,anchor="start",ls=0):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}">{s}</text>'

def tag(x,y,s,size=30,fill=CORAL,color=CREAM):
    w=len(s)*size*0.74+size*1.4 if s.isascii() else len(s)*size+size*1.4
    h=size*1.7
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="{fill}" stroke="{INK}" stroke-width="{SW}"/>'
            + text(x+w/2, y+h/2+size*0.36, s, size, color, 700, "middle", 2))

def footer(w,h,m):
    y=h-m*0.9
    return (f'<line x1="{m}" y1="{y}" x2="{w-m}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
            + star(m+14,y+34,12,sw=3)
            + text(m+38,y+44,"小墨學院 Mo Academy",26,INK,700)
            + text(w-m,y+44,"生成式 AI 系列",26,INK,400,"end"))

def mo(cx,cy,s=1.0,pose="wave"):
    """角色「小墨」：cx,cy=身體中心；固定比例，頭寬=身體寬。"""
    g=[f'<g transform="translate({cx},{cy}) scale({s})" stroke="{INK}" stroke-width="{SW/s:.2f}" stroke-linejoin="round" stroke-linecap="round">']
    # legs
    g.append(f'<rect x="-48" y="88" width="30" height="44" rx="12" fill="{INK}"/><rect x="18" y="88" width="30" height="44" rx="12" fill="{INK}"/>')
    # arms by pose
    if pose=="wave":
        g.append(f'<rect x="-128" y="-10" width="70" height="34" rx="17" fill="{MUSTARD}" transform="rotate(20 -60 8)"/>')
        g.append(f'<rect x="58" y="-60" width="34" height="80" rx="17" fill="{MUSTARD}" transform="rotate(25 75 10)"/>')
    elif pose=="point":
        g.append(f'<rect x="-128" y="-10" width="70" height="34" rx="17" fill="{MUSTARD}" transform="rotate(20 -60 8)"/>')
        g.append(f'<rect x="-150" y="-40" width="90" height="34" rx="17" fill="{MUSTARD}" transform="rotate(-20 -60 -23)"/>')
    else: # hold (書)
        g.append(f'<rect x="-128" y="-10" width="70" height="34" rx="17" fill="{MUSTARD}" transform="rotate(20 -60 8)"/>')
        g.append(f'<rect x="58" y="-10" width="70" height="34" rx="17" fill="{MUSTARD}" transform="rotate(-20 60 8)"/>')
    # body egg
    g.append(f'<ellipse cx="0" cy="20" rx="92" ry="86" fill="{MUSTARD}"/>')
    g.append(f'<ellipse cx="-30" cy="40" rx="34" ry="30" fill="url(#dots)" stroke="none"/>')
    # scarf
    g.append(f'<path d="M-78,-34 Q0,-6 78,-34 L82,-8 Q0,22 -82,-8 Z" fill="{CORAL}"/>')
    g.append(f'<path d="M40,-14 L64,52 L36,48 L26,-6 Z" fill="{CORAL}"/>')
    # antenna
    g.append(f'<line x1="0" y1="-196" x2="0" y2="-240" />')
    g.append(star(0,-252,26,sw=SW))
    # head
    g.append(f'<rect x="-100" y="-200" width="200" height="164" rx="44" fill="{INK}"/>')
    g.append(f'<rect x="-76" y="-176" width="152" height="114" rx="30" fill="{MINT}"/>')
    g.append(f'<circle cx="-30" cy="-128" r="11" fill="{INK}" stroke="none"/><circle cx="30" cy="-128" r="11" fill="{INK}" stroke="none"/>')
    g.append(f'<path d="M-18,-98 Q0,-84 18,-98" fill="none"/>')
    g.append(f'<circle cx="-54" cy="-100" r="9" fill="{CORAL}" stroke="none"/><circle cx="54" cy="-100" r="9" fill="{CORAL}" stroke="none"/>')
    if pose=="hold":
        g.append(f'<rect x="-70" y="10" width="140" height="96" rx="10" fill="{CORAL}"/><line x1="0" y1="10" x2="0" y2="106"/>')
        g.append(f'<line x1="-52" y1="40" x2="-18" y2="40" stroke="{CREAM}"/><line x1="18" y1="40" x2="52" y2="40" stroke="{CREAM}"/>')
    g.append('</g>')
    return "".join(g)

def card(x,y,w,h,fill=CREAM,rx=24):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{SW}"/>'

def scene(x,y,w,h,noise=0.0,seed=1):
    """迷你插圖：山+太陽；noise 0~1 加上雜訊點（給擴散模型圖卡用）"""
    random.seed(seed)
    o=[f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 100 100">',
       f'<rect width="100" height="100" rx="12" fill="{MINT}"/>',
       f'<circle cx="70" cy="32" r="14" fill="{MUSTARD}"/>',
       f'<path d="M0,100 L0,72 L30,42 L52,66 L66,54 L100,84 L100,100 Z" fill="{INK}"/>']
    cols=[CREAM,INK,CORAL,MUSTARD,MINT]
    if noise>0:
        cell=5
        for i in range(0,100,cell):
            for j in range(0,100,cell):
                if random.random()<noise:
                    o.append(f'<rect x="{i}" y="{j}" width="{cell}" height="{cell}" fill="{random.choice(cols)}"/>')
    o.append(f'<rect x="1.5" y="1.5" width="97" height="97" rx="11" fill="none" stroke="{INK}" stroke-width="3"/></svg>')
    return "".join(o)

def doc(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{defs()}{bg(w,h)}{body}</svg>'

# ===== 作品 1：活動海報 1200x1600 =====
W,H=1200,1600; m=72
b=[]
b.append(f'<circle cx="950" cy="1170" r="230" fill="{MUSTARD}" stroke="{INK}" stroke-width="{SW}"/>')
b.append(f'<circle cx="950" cy="1170" r="230" fill="url(#dots)"/>')
b.append(tag(m,m,"WORKSHOP",30))
b.append(text(m,m+190,"AI 繪圖",140,INK,900))
b.append(text(m,m+350,"工作坊",140,INK,900))
b.append(f'<rect x="{m}" y="{m+390}" width="560" height="64" fill="{CORAL}"/>')
b.append(text(m+18,m+436,"用一句話，畫出你的世界",40,CREAM,700))
b.append(star(1030,170,46)); b.append(star(1110,290,26)); b.append(wave(880,380,240,CORAL))
# 提示詞→圖片
b.append(card(m,620,560,120,CREAM))
b.append(text(m+30,672,"提示詞 Prompt",26,CORAL,700))
b.append(text(m+30,716,"「夕陽下的山，扁平插畫風」",34,INK,700))
b.append(f'<path d="M{m+280},752 L{m+280},800 M{m+262},784 L{m+280},804 L{m+298},784" fill="none" stroke="{INK}" stroke-width="{SW+1}" stroke-linecap="round" stroke-linejoin="round"/>')
b.append(scene(m+120,818,320,320))
# 資訊區
rows=[("時間","12/20（六）14:00–16:00"),("地點","線上 Google Meet"),("對象","對生成式 AI 有興趣的你")]
y0=1200
for i,(k,v) in enumerate(rows):
    yy=y0+i*84
    b.append(f'<rect x="{m}" y="{yy}" width="110" height="56" rx="28" fill="{INK}"/>')
    b.append(text(m+55,yy+38,k,28,CREAM,700,"middle"))
    b.append(text(m+136,yy+40,v,34,INK,700))
b.append(mo(950,1150,1.25,"wave"))
b.append(footer(W,H,m))
open("01_poster.svg","w").write(doc(W,H,"".join(b)))

# ===== 作品 2：學習圖卡 1080x1080 =====
W,H=1080,1080; m=64
b=[]
b.append(f'<circle cx="905" cy="760" r="160" fill="{MINT}" stroke="{INK}" stroke-width="{SW}"/>')
b.append(f'<circle cx="905" cy="760" r="160" fill="url(#dots)"/>')
b.append(tag(m,m,"學習圖卡 No.12",26))
b.append(text(m,m+130,"擴散模型怎麼生圖？",76,INK,900))
b.append(text(m,m+186,"Diffusion Model 的三個步驟",34,INK,400))
b.append(star(985,110,34)); b.append(wave(830,200,170,CORAL,6,3))
steps=[("1","加雜訊","把訓練圖片一步步加雜訊，",  "直到變成一片雜訊。",[0,0.35,0.9]),
       ("2","學去雜訊","模型學會「預測雜訊」，",     "再把它從圖中減掉。",[0.9,0.55,0.35]),
       ("3","反向生成","從純雜訊出發，依提示詞",     "一步步還原出新的圖。",[1.0,0.45,0])]
y0=300
for i,(n,t,l1,l2,nz) in enumerate(steps):
    yy=y0+i*228
    b.append(card(m,yy,640,200,CREAM))
    b.append(f'<circle cx="{m+56}" cy="{yy+56}" r="32" fill="{MUSTARD}" stroke="{INK}" stroke-width="{SW}"/>')
    b.append(text(m+56,yy+68,n,34,INK,900,"middle"))
    b.append(text(m+104,yy+70,t,38,INK,900))
    b.append(text(m+30,yy+130,l1,26,INK,400)); b.append(text(m+30,yy+168,l2,26,INK,400))
    for k,z in enumerate(nz):
        b.append(scene(m+372+k*90,yy+110,70,70,z,seed=i*10+k))
        if k<2: b.append(text(m+372+k*90+81,yy+152,"›",30,CORAL,900,"middle"))
b.append(f'<rect x="{m+300}" y="{300+228*2+82}" width="80" height="0"/>')
b.append(mo(910,760,0.88,"point"))
b.append(footer(W,H,m))
open("02_card.svg","w").write(doc(W,H,"".join(b)))

# ===== 作品 3：筆記封面 1600x900 =====
W,H=1600,900; m=72
b=[]
b.append(f'<circle cx="1240" cy="430" r="290" fill="{CORAL}" stroke="{INK}" stroke-width="{SW}"/>')
b.append(f'<circle cx="1240" cy="430" r="290" fill="url(#dots)"/>')
b.append(tag(m,m,"WEEK 12",30,INK,CREAM))
b.append(text(m,m+200,"生成式 AI",130,INK,900))
b.append(text(m,m+350,"學習筆記",130,INK,900))
b.append(f'<rect x="{m}" y="{m+392}" width="640" height="64" fill="{MUSTARD}" stroke="{INK}" stroke-width="{SW}"/>')
b.append(text(m+20,m+438,"文字與圖像生成的原理與實務",40,INK,700))
b.append(text(m,m+540,"本週主題：打造統一風格的圖像 Agent",34,INK,400))
b.append(wave(m,m+600,300,CORAL))
# 書堆
for i,(c,wd) in enumerate([(MINT,300),(MUSTARD,270),(CREAM,320)]):
    yy=700-i*52
    b.append(f'<rect x="{1240-wd/2}" y="{yy}" width="{wd}" height="48" rx="10" fill="{c}" stroke="{INK}" stroke-width="{SW}"/>')
    b.append(f'<line x1="{1240-wd/2+24}" y1="{yy+24}" x2="{1240-wd/2+90}" y2="{yy+24}" stroke="{INK}" stroke-width="3"/>')
b.append(mo(1240,454,1.0,"hold"))
b.append(star(1510,170,40)); b.append(star(940,150,24)); b.append(star(1530,620,22))
b.append(footer(W,H,m))
open("03_cover.svg","w").write(doc(W,H,"".join(b)))
