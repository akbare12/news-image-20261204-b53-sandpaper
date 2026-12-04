#!/usr/bin/env python3
"""Sandpaper front page: Friday 4 December 2026, 41 stories, 1024x1024."""
import random, textwrap
from PIL import Image, ImageDraw, ImageFont
W=H=1024
CREAM=(243,226,196); SAND=(232,205,164); PAPER=(250,240,218)
INK=(52,32,18); UMBER=(58,36,23); BROWN=(122,79,43); RUST=(176,74,38)
TEAL=(31,105,102); GOLD=(196,138,44); RED=(168,44,34); BLUE=(52,84,128)
F="/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"
def font(sz,bold=False,serif=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if serif else F%("-Bold" if bold else "")
    return ImageFont.truetype(p,sz)
img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img)
rng=random.Random(53)
for _ in range(26000):
    x,y=rng.randrange(W),rng.randrange(H); c=rng.choice([(222,192,148),(252,242,220),(206,170,120),(236,214,176)])
    d.point((x,y),fill=c)
def wrap(t,f,wid):
    words=t.split(); lines=[]; cur=""
    for wd in words:
        s=(cur+" "+wd).strip()
        if d.textlength(s,font=f)<=wid: cur=s
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    return lines
def text(x,y,t,f,fill=INK,lh=None,wid=None,maxl=9):
    ls=wrap(t,f,wid) if wid else [t]
    for i,l in enumerate(ls[:maxl]): d.text((x,y+i*(lh or f.size+3)),l,font=f,fill=fill)
    return y+min(len(ls),maxl)*(lh or f.size+3)
def chip(x,y,t,fill):
    f=font(10,True); w=d.textlength(t,font=f)+12
    d.rounded_rectangle([x,y,x+w,y+17],4,fill=fill); d.text((x+6,y+3),t,font=f,fill=(255,248,232)); return x+w
# masthead
d.rectangle([0,0,W,80],fill=UMBER)
for x in range(0,W,7): d.line([x,80,x+4,86],fill=BROWN,width=2)
text(248,10,"THE WORLD IN ONE DAY",font(30,True,True),(250,236,205))
text(250,50,"FRIDAY 4 DECEMBER 2026",font(19,True),(240,196,120))
text(812,14,"41 STORIES",font(20,True),(250,236,205))
text(812,44,"13 leads + 28 briefs",font(11), (232,205,164))
text(14,10,"ALSO",font(26,True,True),(250,236,205))
text(14,44,"28 more, Friday",font(12),(240,196,120))
# left ALSO rail
d.rectangle([0,86,238,H],fill=(74,47,29))
for _ in range(5000):
    x,y=rng.randrange(238),rng.randrange(86,H); d.point((x,y),fill=rng.choice([(92,60,36),(60,38,22),(112,76,44)]))
ALSO=[
"OECD lifts world growth to 3.2% in 2026 — OECD·Reuters",
"EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5% — Reuters",
"Mercosur leaders meet in Montevideo amid Milei-Lula tension — Reuters",
"Abby Choi ex-husband, 2 ex-in-laws jailed for life, HK — AP·BBC",
"Ethiopia: amended constitution effective 8 Dec — Fana·EBC",
"Paris: ~40 states on Russia 'shadow fleet' sanctions — Reuters",
"Estonia warns it could close Baltic Sea to Russia — RND·DW",
"Kyiv mourning day; power at times 700 of 1,600 MW — Reuters",
"Bodies of 4 Syrian officers reach Damascus from Saudi — SANA·MEE",
"Trump: Putin unlikely at G20 Florida 14-15 Dec — AP",
"Bolton sentencing hearing Fri 09:30 EST; 5 yrs sought — Reuters·AP",
"Japan weighs ¥70tn / $439bn 5-yr defence budget — Reuters",
"France to back Tesla assisted-driving approval in EU — Reuters",
"6 EU public banks plan €500m+ defence infra funds — Reuters",
"Tesla sends assisted-driving upgrade to some China cars — Reuters",
"Kioxia files for US listing; buyback up to ¥2.2tn — Reuters",
"AirAsia carbon surcharge RM2-RM15 from 15 Jan — Reuters·AFP",
"Sensex +429.57 (0.52%) to 83,796.94; Nifty 25,698.90 — HBL",
"STOXX 600 -0.25% to 654.91 at 08:00 GMT — Reuters",
"Brent ~$93; gold ~$3,735/oz, Friday snapshot — Moneycontrol",
"Verstappen fastest Abu Dhabi FP1, 1:26.381 — BBC·F1i",
"Real Madrid extend captain Valverde to 30 Jun 2031 — RM·Reuters",
"Andhra chase 204/5, beat Punjab, reach SMAT final — IANS",
"KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters",
"Amarinder Singh quits BJP, returns to Congress — HBL",
"Kenyan mother Wanja Muthoni home with baby from Saudi — People Daily",
"M5.3 quake 12:47 UTC, 113 km NW of Lata, Solomons — USGS",
"Baroda 167/3 beat Vidarbha; final v Andhra Sunday — Hollywoodbets",
]
y=94
for i,t in enumerate(ALSO):
    d.text((8,y),str(i+14),font=font(10,True),fill=(240,196,120))
    text(32,y,t,font(9.5) if False else font(10),(250,240,218),lh=12,wid=198,maxl=2)
    y+=30
    d.line([8,y-3,230,y-3],fill=(112,76,44),width=1)
# date check box bottom-left
d.rounded_rectangle([8,940,230,1016],6,fill=(250,240,218),outline=GOLD,width=2)
text(16,946,"DATE CHECK",font(13,True),RED)
text(16,964,"Friday 4 Dec 2026 only. Thu/Wed items keep their own dates; nothing older is sold as Friday news.",font(10),INK,lh=12,wid=206,maxl=4)
# --- mini scenes (drawn, no photos) ---
def scene(x,y,w,h,kind,accent):
    d.rounded_rectangle([x,y,x+w,y+h],5,fill=(238,220,188),outline=BROWN,width=1)
    d.rectangle([x+2,y+h-16,x+w-2,y+h-2],fill=(214,188,146))
    cx,cy=x+w//2,y+h//2
    if kind=="mount":
        d.polygon([(x+8,y+h-14),(cx-14,y+14),(cx+22,y+h-14)],fill=TEAL)
        d.polygon([(cx-2,y+h-14),(cx+30,y+22),(x+w-8,y+h-14)],fill=(86,128,104))
        d.polygon([(x+16,y+h-14),(x+30,y+h-34),(x+44,y+h-14)],fill=RUST)
        d.ellipse([x+w-30,y+8,x+w-14,y+24],fill=GOLD)
    elif kind=="factory":
        d.rectangle([x+14,y+30,x+w-24,y+h-14],fill=(150,104,66))
        d.rectangle([x+w-34,y+10,x+w-20,y+h-14],fill=BROWN)
        for i in range(3): d.ellipse([x+w-38+i*4,y+2-i*2,x+w-22+i*4,y+14-i*2],fill=(190,170,150))
        for i in range(3): d.rectangle([x+22+i*22,y+42,x+36+i*22,y+56],fill=GOLD)
    elif kind=="drone":
        d.line([x+12,y+h-12,x+w-14,y+16],fill=accent,width=2)
        d.ellipse([cx-10,cy-8,cx+10,cy+8],fill=INK)
        for dx,dy in [(-24,-14),(24,-14),(-24,12),(24,12)]:
            d.line([cx,cy,cx+dx,cy+dy],fill=INK,width=2); d.ellipse([cx+dx-8,cy+dy-3,cx+dx+8,cy+dy+3],outline=accent,width=2)
        d.polygon([(x+w-34,y+h-14),(x+w-18,y+h-38),(x+w-4,y+h-14)],fill=RUST)
    elif kind=="tent":
        d.rectangle([x+2,y+h-26,x+w-2,y+h-2],fill=BLUE)
        for i in range(3):
            tx=x+14+i*34; d.polygon([(tx,y+h-24),(tx+14,y+h-52),(tx+28,y+h-24)],fill=[RUST,TEAL,GOLD][i])
        for i in range(4): d.arc([x+10+i*26,y+h-24,x+34+i*26,y+h-8],0,180,fill=(220,235,245),width=2)
    elif kind=="ship":
        d.rectangle([x+2,y+h-24,x+w-2,y+h-2],fill=TEAL)
        d.polygon([(x+14,y+h-24),(x+w-14,y+h-24),(x+w-26,y+h-8),(x+26,y+h-8)],fill=INK)
        d.rectangle([cx-26,y+h-44,cx+18,y+h-24],fill=RUST); d.rectangle([cx+22,y+h-52,cx+36,y+h-24],fill=PAPER)
        d.polygon([(cx-6,y+h-44),(cx+8,y+h-72),(cx+16,y+h-44)],fill=GOLD)
    elif kind=="phone":
        d.rounded_rectangle([cx-20,y+8,cx+20,y+h-8],6,fill=INK); d.rectangle([cx-15,y+16,cx+15,y+h-18],fill=PAPER)
        for i in range(4): d.line([cx-11,y+26+i*11,cx+11,y+26+i*11],fill=accent if i==1 else BROWN,width=3)
        d.line([cx-13,y+24,cx+13,y+52],fill=RED,width=3)
    elif kind=="chart":
        for i,hh in enumerate([44,52,38,46,20]): d.rectangle([x+14+i*20,y+h-14-hh,x+28+i*20,y+h-14],fill=TEAL if i<4 else RED)
        d.line([x+12,y+22,x+w-16,y+h-34],fill=RED,width=3); d.polygon([(x+w-16,y+h-34),(x+w-28,y+h-36),(x+w-18,y+h-22)],fill=RED)
    elif kind=="bank":
        d.polygon([(x+10,y+26),(cx,y+8),(x+w-10,y+26)],fill=BROWN)
        for i in range(4): d.rectangle([x+18+i*24,y+30,x+28+i*24,y+h-22],fill=PAPER,outline=BROWN)
        d.rectangle([x+10,y+h-20,x+w-10,y+h-12],fill=BROWN); d.text((cx-8,y+34),"%",font=font(22,True),fill=RED)
    elif kind=="coin":
        d.ellipse([cx-30,y+8,cx+30,y+h-10],fill=GOLD,outline=BROWN,width=3)
        d.text((cx-11,y+18),"B",font=font(34,True),fill=UMBER); d.line([cx,y+12,cx,y+h-14],fill=BROWN,width=2)
        d.line([x+10,y+18,cx-24,y+h-20],fill=RED,width=3)
    elif kind=="chip":
        d.rounded_rectangle([cx-26,cy-24,cx+26,cy+24],5,fill=INK)
        for i in range(-2,3):
            d.line([cx+i*11,cy-24,cx+i*11,cy-36],fill=GOLD,width=3); d.line([cx+i*11,cy+24,cx+i*11,cy+36],fill=GOLD,width=3)
            d.line([cx-26,cy+i*11,cx-38,cy+i*11],fill=GOLD,width=3); d.line([cx+26,cy+i*11,cx+38,cy+i*11],fill=GOLD,width=3)
        d.text((cx-16,cy-10),"AI",font=font(20,True),fill=(240,196,120))
    elif kind=="gavel":
        d.line([cx-34,y+h-16,cx+34,y+h-16],fill=BROWN,width=5)
        d.rounded_rectangle([cx-8,y+14,cx+34,y+34],5,fill=BROWN); d.line([cx+6,y+30,cx-26,y+h-22],fill=INK,width=6)
        d.text((x+10,y+12),"30>23",font=font(15,True),fill=RED)
    elif kind=="sub":
        d.rectangle([x+2,y+h-30,x+w-2,y+h-2],fill=BLUE)
        d.ellipse([x+12,cy-2,x+w-12,cy+30],fill=(70,80,92)); d.rectangle([cx-12,cy-22,cx+16,cy+2],fill=(70,80,92))
        d.polygon([(x+w-22,cy+4),(x+w-6,cy-10),(x+w-6,cy+24)],fill=INK)
        for i in range(4): d.ellipse([x+30+i*20,cy+10,x+38+i*20,cy+18],fill=GOLD)
    elif kind=="shield":
        d.polygon([(cx,y+8),(x+w-22,y+22),(x+w-22,cy+14),(cx,y+h-8),(x+22,cy+14),(x+22,y+22)],fill=TEAL,outline=INK)
        d.line([x+14,y+16,cx+16,cy],fill=RED,width=4); d.polygon([(cx+16,cy),(cx-2,cy-2),(cx+8,cy-16)],fill=RED)
        for r in (10,20): d.arc([cx-r,cy-r,cx+r,cy+r],200,340,fill=GOLD,width=3)
LEADS=[
(1,"INDONESIA · PAPUA","64 dead in Papua-Kendari toll announced Friday","Police: 62 dead in Papua + 2 in Kendari, 69 injured, 11,111 displaced; Wamena 39 dead. Main unrest was 1-2 Dec.","mount",RED,"OFFICIAL · Reuters·AP"),
(2,"RUSSIA · SAROV","5 die at Sarov weapons research centre","Thu-night blast disclosed Fri: gunpowder self-ignited, non-nuclear unit; radiation normal.","factory",RUST,"OFFICIAL · Reuters·AP"),
(3,"UKRAINE · WAR","Kyiv says it hit Sverdlov explosives plant","Overnight: Dzerzhinsk plant + 53rd GRAU Arsenal; 2 industrial sites drone-damaged.","drone",BLUE,"REPORTED · Reuters"),
(4,"GAZA · AID","Displacement sites called 'disaster zones'","Move to higher ground urged Fri. 22,500 tents flooded/damaged = Thursday figure.","tent",TEAL,"REPORTED · Anadolu"),
(5,"IRAN · HORMUZ","IRGC claims 3 tankers hit mines, burned","Overnight claim: 2 north of Khasab, 1 near Musandam. Unverified, no names given.","ship",RED,"CLAIM · AP·Arab News"),
(6,"RUSSIA · UK/FRANCE","Burnham-Macron transcript row escalates","Envoy Nigel Casey: transcript fake. France summons senior Russian official.","phone",BROWN,"CONFIRMED · Reuters·AP"),
(7,"UNITED STATES · JOBS","Payrolls fall 6,000 in November","Vs +90,000 expected; jobless 4.1% to 4.0%. October revised to +144,000.","chart",RED,"OFFICIAL · Reuters·BLS"),
(8,"INDIA · RATES","RBI hikes repo rate 50bp to 6.00%","MPC votes 5-1 Friday; October retail inflation 6.09%, above 6% tolerance cap. Stance: calibrated tightening.","bank",RUST,"OFFICIAL · RBI·Reuters"),
(9,"MARKETS · CRYPTO","Bitcoin tests $50,000, lowest since Aug 2024","Friday snapshot near $51,100 (CoinDesk); US spot Bitcoin ETFs lost $715.6m on Thursday.","coin",GOLD,"TODAY · CoinDesk·Reuters"),
(10,"TECH · OPENAI","OpenAI revenue flat near $50bn annualised","WSJ: flat ~2 months to end-Nov, ~20% under Q4 internal target; Nvidia down ~4% in early trade.","chip",BLUE,"REPORTED · WSJ"),
(11,"SOUTH KOREA · COURTS","Yoon sentence cut 30 to 23 years on appeal","Seoul court in drone-to-North pretext case; Kim Yong-hyun also 23 years, Yeo In-hyung 10 years.","gavel",BROWN,"CONFIRMED · Reuters·Yonhap"),
(12,"NORTH KOREA · SUBMARINE","8,700-ton nuclear sub 'final stage' outside","South Korean intel assessment Friday; unclear if working reactor fitted or when it can operate.","sub",BLUE,"REPORTED · Reuters·Yonhap"),
(13,"SAUDI ARABIA · HOUTHI","Saudi intercepts Houthi missile toward Riyadh","Second straight night, Friday. Debris that hurt 4 people was Thursday's incident, not Friday's.","shield",TEAL,"REPORTED · Al Jazeera·SPA"),
]
def card(x,y,w,h,lead,big=False):
    n,tag,head,body,kind,acc,src=lead
    d.rounded_rectangle([x,y,x+w,y+h],7,fill=PAPER,outline=BROWN,width=2)
    d.rectangle([x,y,x+7,y+h],fill=acc)
    sw=118 if big else 104
    scene(x+w-sw-8,y+6,sw,min(h-36,112),kind,acc)
    text(x+w-sw-8,y+h-24,src,font(9,True),BROWN,wid=sw+4,maxl=2,lh=10)
    tx=x+14; tw=w-sw-30
    d.ellipse([tx,y+4,tx+22,y+26],fill=acc); d.text((tx+ (6 if n<10 else 3),y+7),str(n),font=font(13,True),fill=(255,248,232))
    text(tx+28,y+7,tag,font(11,True),acc)
    yy=text(tx,y+27,head,font(17 if big else 14,True),INK,lh=19 if big else 15,wid=tw,maxl=3)
    yy=text(tx,yy+1,body,font(12 if big else 11),(74,52,34),lh=14 if big else 12,wid=tw,maxl=4)
# layout: hero, left stack, map right-middle, right pair, bottom four
card(248,92,764,118,LEADS[0],big=True)
for i in range(6): card(248,218+i*94,382,88,LEADS[1+i])
# world map panel, right-middle
mx,my,mw,mh=640,218,372,214
d.rounded_rectangle([mx,my,mx+mw,my+mh],8,fill=(46,74,86),outline=UMBER,width=3)
text(mx+14,my+8,"WHERE IT HAPPENED · pins = card numbers",font(12,True),(250,236,205))
# rough continents
land=(222,196,150)
for poly in [[(18,58),(86,44),(118,70),(96,104),(66,96),(44,124),(30,92)],
             [(78,118),(104,116),(112,150),(92,188),(76,156)],
             [(168,52),(226,40),(268,58),(300,48),(336,72),(318,104),(272,98),(240,118),(206,96),(176,84)],
             [(186,104),(226,100),(244,136),(224,182),(198,150)],
             [(286,132),(338,126),(352,156),(312,168),(292,150)]]:
    d.polygon([(mx+a,my+b) for a,b in poly],fill=land,outline=BROWN)
PINS={1:(330,150),2:(252,58),3:(232,66),4:(216,92),5:(244,96),6:(196,62),7:(62,78),
      8:(272,104),9:(88,64),10:(44,92),11:(306,82),12:(316,74),13:(232,108)}
for n,(px,py) in PINS.items():
    d.ellipse([mx+px-10,my+py-10,mx+px+10,my+py+10],fill=RED,outline=(255,248,232),width=2)
    d.text((mx+px-(3 if n<10 else 7),my+py-6),str(n),font=font(11,True),fill=(255,248,232))
text(mx+14,my+mh-24,"Papua 1 · Sarov 2 · Hormuz 5 · Seoul 11-12 · Riyadh 13",font(11,True),(240,214,170))
card(640,440,372,166,LEADS[7],big=True)
card(640,614,372,166,LEADS[8],big=True)
for i in range(4):
    card(248+(i%2)*386,792+(i//2)*114,378,108,LEADS[9+i])
img.save("entry.png",optimize=True)
print("saved entry.png",img.size)
