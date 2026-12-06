# 第二階段「版面稿」：只有內容與區塊位置、沒有插圖與配色（對應講義的 html 階段）
from gen import *
W,H=1080,1080; m=64
GREY="#1F3A5F"
def box(x,y,w,h,label=None,dash=True):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="none" stroke="{INK}" stroke-width="3" {"stroke-dasharray=\"12 10\"" if dash else ""}/>'
    if label: s+=text(x+w/2,y+h/2+10,label,26,INK,400,"middle")
    return s
b=[f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>']
b.append(box(m,m,300,48,None,False)); b.append(text(m+150,m+33,"學習圖卡 No.12",26,INK,700,"middle"))
b.append(text(m,m+130,"擴散模型怎麼生圖？",76,INK,900))
b.append(text(m,m+186,"Diffusion Model 的三個步驟",34,INK,400))
steps=[("1","加雜訊","把訓練圖片一步步加雜訊，","直到變成一片雜訊。"),
       ("2","學去雜訊","模型學會「預測雜訊」，","再把它從圖中減掉。"),
       ("3","反向生成","從純雜訊出發，依提示詞","一步步還原出新的圖。")]
for i,(n,t,l1,l2) in enumerate(steps):
    yy=300+i*228
    b.append(box(m,yy,640,200,None,False))
    b.append(text(m+40,yy+70,f"{n}. {t}",38,INK,900))
    b.append(text(m+30,yy+130,l1,26)); b.append(text(m+30,yy+168,l2,26))
    b.append(box(m+372,yy+110,250,70,"縮圖 ×3"))
b.append(box(745,520,300,420,"角色區：小墨（指向）"))
b.append(box(800,60,200,160,"裝飾"))
b.append(f'<line x1="{m}" y1="{H-m*0.9}" x2="{W-m}" y2="{H-m*0.9}" stroke="{INK}" stroke-width="3"/>')
b.append(text(m,H-m*0.9+44,"頁尾：小墨學院 Mo Academy",26,INK,700)); b.append(text(W-m,H-m*0.9+44,"生成式 AI 系列",26,INK,400,"end"))
open("02_card_layout.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(b)}</svg>')
