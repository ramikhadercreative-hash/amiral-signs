# -*- coding: utf-8 -*-
"""Generate SVG recreations of old French signs not on Wikimedia Commons, matching book pictograms."""
import os
os.makedirs("assets_book", exist_ok=True)
BLUE="#003399"; NAVY="#1B2E6B"; RED="#E2001A"; BLACK="#111111"; WHITE="#FFFFFF"; GREY="#9DB4CC"
def svg(body,w=600,h=600):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="white"/>{body}</svg>'
def save(code,body,w=600,h=600):
    open(f"assets_book/{code}.svg","w",encoding="utf-8").write(svg(body,w,h)); print("drew",code)
def txt(x,y,s,size=44,color=BLACK,anchor="middle",weight="700",family="Arial, sans-serif"):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>'
def arrow_poly(cx,cy,length,width,angle,color):
    # arrow pointing in direction angle degrees (0=right, -90=up)
    import math
    a=math.radians(angle); dx,dy=math.cos(a),math.sin(a); px,py=-dy,dx
    shaft=length*0.62; head=length*0.38
    pts=[]
    pts.append((cx-dx*length/2+px*width/2, cy-dy*length/2+py*width/2))
    pts.append((cx+dx*shaft/2-dx*length/2+px*width/2, cy-dy*shaft/2-dy*length/2+py*width/2))
    pts.append((cx+dx*shaft/2-dx*length/2+px*width*1.15, cy-dy*shaft/2-dy*length/2+py*width*1.15))
    pts.append((cx+dx*length/2, cy+dy*length/2))
    pts.append((cx+dx*shaft/2-dx*length/2-px*width*1.15, cy-dy*shaft/2-dy*length/2-py*width*1.15))
    pts.append((cx+dx*shaft/2-dx*length/2-px*width/2, cy-dy*shaft/2-dy*length/2-py*width/2))
    pts.append((cx-dx*length/2-px*width/2, cy-dy*length/2-py*width/2))
    return f'<polygon points="{' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)}" fill="{color}"/>'
def person(x,y,s,c=BLACK):
    return (f'<circle cx="{x}" cy="{y-52}" r="13" fill="{c}"/>'
      f'<path d="M{x} {y-38} L{x-6} {y+6} L{x-26} {y+48} M{x-6} {y+6} L{x+20} {y+28} L{x+14} {y+52} M{x-2} {y-22} L{x-26} {y+2} M{x-2} {y-22} L{x+24} {y-6}" stroke="{c}" stroke-width="11" fill="none" stroke-linecap="round"/>')
def cyclist(x,y,s=1,c=BLACK):
    g=f'<g transform="translate({x},{y}) scale({s},1)" stroke="{c}" fill="none" stroke-width="9" stroke-linecap="round">'
    g+='<circle cx="-52" cy="42" r="30"/><circle cx="52" cy="42" r="30"/>'
    g+='<path d="M-52 42 L-8 42 L10 -18 L-34 -18 Z M-8 42 L6 -4 M52 42 L10 -18"/>'
    g+='<path d="M10 -18 L34 -24 M34 -24 L40 -8" />'  # handlebar
    g+='<circle cx="2" cy="-66" r="13" fill="'+c+'" stroke="none"/>'
    g+=f'<path d="M2 -52 L-16 -6 L-30 16 M-16 -6 L16 8 L28 24 M0 -40 L26 -20" stroke="{c}" fill="none"/>'
    g+='</g>'; return g
def bus(x,y,w,h,c=WHITE,win=BLUE):
    return (f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="18" fill="{c}"/>'
      +''.join(f'<rect x="{x-w/2+14+i*(w-28)/5}" y="{y-h/2+14}" width="{(w-28)/5-10}" height="{h*0.34}" fill="{win}"/>' for i in range(5))
      +f'<circle cx="{x-w*0.28}" cy="{y+h/2}" r="{h*0.15}" fill="{c}" stroke="{win}" stroke-width="5"/><circle cx="{x+w*0.28}" cy="{y+h/2}" r="{h*0.15}" fill="{c}" stroke="{win}" stroke-width="5"/>')
def car_side(x,y,w,c=BLACK):
    return (f'<path d="M{x-w/2} {y+22} L{x-w/2} {y-2} L{x-w*0.32} {y-4} L{x-w*0.14} {y-30} L{x+w*0.1} {y-30} L{x+w*0.3} {y-4} L{x+w/2} {y+2} L{x+w/2} {y+22} Z" fill="{c}"/>'
      f'<circle cx="{x-w*0.26}" cy="{y+24}" r="12" fill="{c}"/><circle cx="{x+w*0.26}" cy="{y+24}" r="12" fill="{c}"/>')
def tree(x,y,s,c=BLACK):
    return (f'<path d="M{x-8} {y} L{x} {y-46} L{x+8} {y} Z" fill="{c}"/>'
      f'<path d="M{x+3} {y-30} L{x-42} {y+6} L{x-12} {y+6} L{x-52} {y+34} L{x+52} {y+34} L{x+12} {y+6} L{x+42} {y+6} Z" fill="{c}" transform="translate(0,{y-70})"/>')
def house(x,y,s,c=BLACK):
    return (f'<rect x="{x-38*s}" y="{y-10*s}" width="{76*s}" height="{52*s}" fill="{c}"/>'
      f'<polygon points="{x-52*s},{y-10*s} {x},{y-52*s} {x+52*s},{y-10*s}" fill="{c}"/>')
def danger(pict):
    return (f'<polygon points="300,42 560,512 40,512" fill="white" stroke="{BLACK}" stroke-width="7" stroke-linejoin="round"/>'
      f'<polygon points="300,96 512,478 88,478" fill="white" stroke="{RED}" stroke-width="48" stroke-linejoin="round"/>{pict}')
def prohibit_circle(pict,diag=True,ring=RED):
    s=f'<circle cx="300" cy="300" r="245" fill="white" stroke="{BLACK}" stroke-width="5"/>'
    s+=f'<circle cx="300" cy="300" r="205" fill="white" stroke="{ring}" stroke-width="80"/>{pict}'
    return s
def blue_circle(pict):
    return f'<circle cx="300" cy="300" r="245" fill="{BLUE}" stroke="{BLACK}" stroke-width="5"/>{pict}'
def blue_square(pict,rx=26):
    return f'<rect x="62" y="62" width="476" height="476" rx="{rx}" fill="{BLUE}" stroke="{BLACK}" stroke-width="5"/>{pict}'
def white_square(pict,border=NAVY):
    return (f'<rect x="62" y="62" width="476" height="476" rx="26" fill="white" stroke="{BLACK}" stroke-width="5"/>'
      f'<rect x="92" y="92" width="416" height="416" rx="14" fill="none" stroke="{border}" stroke-width="26"/>{pict}')
def service(icon_top,band_text,band2=None):
    s=f'<rect x="105" y="55" width="390" height="340" rx="18" fill="white" stroke="{BLUE}" stroke-width="14"/>{icon_top}'
    s+=f'<rect x="105" y="405" width="390" height="95" fill="{BLUE}"/>{txt(300,470,band_text,58,WHITE)}'
    if band2:
        s+=f'<rect x="105" y="508" width="390" height="62" fill="{BLUE}"/>{txt(300,552,band2,38,WHITE)}'
    return s

# ---- A2 cassis / dos d'âne
save("A2", danger(f'<path d="M165 385 C215 325 258 322 300 360 C342 322 385 325 435 385 L435 402 L165 402 Z" fill="{BLACK}"/>'))
# ---- A21a cyclistes (cyclist to right)
save("A21a", danger(cyclist(300,330,1.15)))
# ---- B6a stationnement interdit
def nopark(extra=""):
    s=blue_circle("")
    s+=f'<circle cx="300" cy="300" r="205" fill="none" stroke="{RED}" stroke-width="80"/>'
    import math
    s+=f'<line x1="168" y1="168" x2="432" y2="432" stroke="{RED}" stroke-width="42"/>{extra}'
    return s
save("B6a", nopark())
save("B6a2", nopark(txt(255,415,"1.15",52,WHITE)))
save("B6a3", nopark(txt(255,415,"16.31",46,WHITE)))
# ---- B21f sens giratoire
arcs=''
for rot in (0,180):
    arcs+=f'<g transform="rotate({rot} 300 300)"><path d="M300 150 A150 150 0 0 1 450 300" fill="none" stroke="white" stroke-width="34"/><polygon points="450,252 492,322 408,322" fill="white" transform="rotate(28 450 300)"/></g>'
save("B21f", blue_circle(arcs))
# ---- B27 arrêt d'autobus (bus + flèche bas)
save("B27", blue_circle(bus(300,280,280,120))+f'<rect x="238" y="478" width="124" height="86" rx="14" fill="{BLUE}" stroke="white" stroke-width="5"/>{arrow_poly(300,521,66,26,-90,WHITE)}'.replace('viewBox','viewBox'),600,600)
# B27 final: smaller bus disc upper + arrow plaque square below, all inside canvas
save("B27", f'<circle cx="300" cy="248" r="192" fill="{BLUE}" stroke="{BLACK}" stroke-width="5"/>{bus(300,245,260,110,WHITE,BLUE)}<rect x="228" y="452" width="144" height="100" rx="14" fill="{BLUE}"/><polygon points="284,470 316,470 316,502 338,502 300,540 262,502 284,502" fill="white"/>')
# ---- B33 fin limitation 60
save("B33", f'<circle cx="300" cy="300" r="245" fill="white" stroke="{BLACK}" stroke-width="6"/>{txt(300,335,"60",150,NAVY)}<line x1="175" y1="425" x2="425" y2="175" stroke="{BLACK}" stroke-width="52"/>')
# ---- B45 fin interdiction autobus
save("B45", f'<circle cx="300" cy="300" r="245" fill="white" stroke="{BLACK}" stroke-width="6"/>{bus(300,300,300,120,NAVY,WHITE)}<line x1="160" y1="440" x2="440" y2="160" stroke="{BLACK}" stroke-width="46"/>')
# ---- C2 hôpital
save("C2", blue_square(txt(300,385,"H",250,WHITE)))
# ---- C4a zone 30
save("C4a", blue_square(txt(300,365,"30",180,WHITE)))
# ---- C7 arrêt tramway
tram=(f'<rect x="150" y="235" width="300" height="135" rx="16" fill="white"/><path d="M270 235 L300 185 L330 235" stroke="white" stroke-width="10" fill="none"/><path d="M245 185 L355 185" stroke="white" stroke-width="9"/>'
 +''.join(f'<rect x="{168+i*52}" y="258" width="40" height="48" fill="{BLUE}"/>' for i in range(5))
 +'<circle cx="205" cy="385" r="17" fill="white"/><circle cx="395" cy="385" r="17" fill="white"/><line x1="135" y1="412" x2="465" y2="412" stroke="white" stroke-width="10"/>')
save("C7", blue_square(tram))
# ---- C20 passage piétons
c20=(f'<polygon points="300,105 500,455 100,455" fill="white"/>{person(300,360,1,BLACK)}'
     '<line x1="170" y1="430" x2="430" y2="430" stroke="black" stroke-width="8" stroke-dasharray="26 18"/>')
save("C20", blue_square(c20))
# ---- C21a / C21b / C22
def lanes(arrows):
    s=""
    for (x,a) in arrows: s+=arrow_poly(x,305,215,54,a,WHITE)
    return s
save("C21a", blue_square(f'<rect x="128" y="118" width="86" height="42" fill="{RED}"/>{lanes([(172,-90),(330,-90),(460,-90)])}'))
save("C21b1", blue_square(arrow_poly(300,185,330,52,180,WHITE)+arrow_poly(300,300,330,52,0,WHITE)+arrow_poly(300,415,330,52,0,WHITE)))
save("C21b2", blue_square(arrow_poly(300,185,330,52,180,WHITE)+arrow_poly(300,300,330,52,180,WHITE)+arrow_poly(300,415,330,52,0,WHITE)))
save("C22", blue_square(f'<rect x="128" y="118" width="86" height="42" fill="{RED}"/>{lanes([(172,-90),(330,-90),(460,-90)])}<line x1="110" y1="490" x2="490" y2="110" stroke="{BLACK}" stroke-width="46"/>'))
# ---- CE3 informations
save("CE3", white_square(txt(300,435,"i",330,NAVY,family="Georgia, serif")))
# ---- CE5 maison forestière / abri
save("CE5", white_square(house(255,345,1.35,NAVY)+f'<rect x="392" y="330" width="16" height="60" fill="{NAVY}"/><polygon points="400,205 452,300 425,300 462,368 338,368 375,300 348,300" fill="{NAVY}"/>'))
# ---- CE6 randonnée
save("CE6", white_square(f'<g transform="translate(300,300) scale(1.85) translate(-300,-300)">{person(258,318,1,NAVY)}{person(362,340,1,NAVY)}</g><line x1="322" y1="218" x2="372" y2="392" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>'))
# ---- autoroute services C201 C209-C213
save("C201", service(txt(300,300,"P",240,BLUE),"200 m","8 km"))
fuel=(f'<rect x="240" y="150" width="120" height="170" rx="12" fill="{BLUE}"/><rect x="258" y="172" width="62" height="52" fill="white"/>'
      f'<rect x="326" y="165" width="22" height="80" fill="{BLUE}"/><path d="M348 245 q34 10 22 52 l-14 34" stroke="{BLUE}" stroke-width="13" fill="none"/>')
save("C209", service(fuel,"23 km"))
fork=( '<g transform="rotate(45 300 230)"><ellipse cx="300" cy="150" rx="26" ry="44" fill="'+BLUE+'"/><rect x="290" y="185" width="20" height="150" fill="'+BLUE+'"/></g>'
       '<g transform="rotate(-45 300 230)"><path d="M278 120 h44 M286 120 v52 M314 120 v52 M300 120 v52 M292 168 h16 l-3 150 h-10 Z" fill="'+BLUE+'"/></g>' )
save("C210", service(fork,"1000 m"))
bedc=(f'<path d="M205 260 v-95 h22 v62 h168 v34 h-38 a20 20 0 0 0 -40 0 h-74 a20 20 0 0 0 -40 0 Z" fill="{BLUE}"/><rect x="238" y="205" width="62" height="26" rx="10" fill="white" stroke="{BLUE}" stroke-width="6"/>')
save("C211", service(bedc,"200 m","95 km"))
cup=(f'<path d="M225 190 h150 l-14 96 a22 22 0 0 1 -22 18 h-78 a22 22 0 0 1 -22 -18 Z" fill="{BLUE}"/><path d="M375 205 q52 8 34 52 q-12 30 -52 26" stroke="{BLUE}" stroke-width="15" fill="none"/><rect x="205" y="322" width="190" height="13" rx="6" fill="{BLUE}"/>')
save("C212", service(cup,"1000 m"))
# C213 aire autoroute
c213=(f'<rect x="40" y="58" width="520" height="66" fill="{BLUE}"/>{txt(300,108,"Aire de COUDOUX",44,WHITE)}'
  f'<rect x="40" y="132" width="168" height="168" fill="white" stroke="{BLUE}" stroke-width="10"/><path d="M124 170 h0" fill="none"/>'
  + txt(124,242,"REX",52,BLUE,family="Georgia, serif")
  + f'<rect x="216" y="132" width="168" height="168" fill="white" stroke="{BLUE}" stroke-width="10"/>'
  + '<g transform="translate(300,216) scale(0.62)"><g transform="rotate(45 0 0)"><ellipse cx="0" cy="-72" rx="24" ry="40" fill="'+BLUE+'"/><rect x="-9" y="-38" width="18" height="120" fill="'+BLUE+'"/></g><g transform="rotate(-45 0 0)"><path d="M-20 -88 h40 M-12 -88 v44 M12 -88 v44 M0 -88 v44 M-8 -48 h16 l-3 116 h-10 Z" fill="'+BLUE+'"/></g></g>'
  + f'<rect x="392" y="132" width="168" height="168" fill="white" stroke="{BLUE}" stroke-width="10"/><g transform="translate(476,216) scale(0.72)">{bedc.replace(chr(34),chr(34))}</g>'
  + f'<rect x="40" y="308" width="520" height="82" fill="{BLUE}"/>{txt(300,366,"2 0 0 m",54,WHITE,weight="400")}'
  + f'<rect x="40" y="398" width="205" height="70" fill="{BLUE}" stroke="white" stroke-width="4"/>{txt(142,446,"30 km",36,WHITE,weight="400")}'
  + f'<rect x="253" y="398" width="307" height="70" fill="{BLUE}" stroke="white" stroke-width="4"/>{txt(406,446,"95 km",36,WHITE,weight="400")}')
# bed inside small box: bedc drawn at absolute coords ~300; translate wrapper above double-transforms; fix by drawing scaled group manually:
bed_small=f'<g transform="translate(476,222) scale(0.55) translate(-300,-230)">{bedc}</g>'
c213=c213.replace(f'<g transform="translate(476,216) scale(0.72)">{bedc}</g>', bed_small)
save("C213", c213)
# ---- Direction signs D/E (navy on white)
def dir_arrow(texts, cartouche=None, cart_text="", arrow_dir=1, w=520, x0=40):
    cx=300; y0=170; hh=210
    if arrow_dir==1: pts=f"{x0},{y0} {x0+w-110},{y0} {x0+w-110},{y0-52} {x0+w},{y0+hh//2} {x0+w-110},{y0+hh+52} {x0+w-110},{y0+hh} {x0},{y0+hh}"
    else: pts=f"{x0+w},{y0} {x0+110},{y0} {x0+110},{y0-52} {x0},{y0+hh//2} {x0+110},{y0+hh+52} {x0+110},{y0+hh} {x0+w},{y0+hh}"
    s=f'<polygon points="{pts}" fill="white" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>'
    if cartouche:
        col = RED if cartouche!="C1" else WHITE
        tcol = WHITE if cartouche!="C1" else NAVY
        s+=f'<rect x="258" y="{y0-26}" width="84" height="52" fill="{col}" stroke="{NAVY}" stroke-width="4"/>{txt(300,y0+14,cart_text,34,tcol)}'
    yy=y0+88
    for name,num in texts:
        if arrow_dir==1:
            s+=txt(x0+38,yy,name,46,NAVY,anchor="start",family="Georgia, serif")+ (txt(x0+w-150,yy,num,46,NAVY,anchor="end",family="Georgia, serif") if num else "")
        else:
            s+= (txt(x0+150,yy,num,46,NAVY,anchor="start",family="Georgia, serif") if num else "")+txt(x0+w-38,yy,name,46,NAVY,anchor="end",family="Georgia, serif")
        yy+=78
    return s
def dir_rect(lines, cartouche=None, cart_text="", w=500):
    x0=50; y0=185; hh=190
    s=f'<rect x="{x0}" y="{y0}" width="{w}" height="{hh}" rx="16" fill="white" stroke="{NAVY}" stroke-width="9"/>'
    if cartouche:
        col = RED if cartouche not in ("C1","D97") else (WHITE if cartouche=="C1" else "#F2C200")
        tcol = WHITE if cartouche=="N16" or cartouche=="N7" else NAVY
        s+=f'<rect x="258" y="{y0-28}" width="84" height="54" fill="{col}" stroke="{NAVY}" stroke-width="4"/>{txt(300,y0+14,cart_text,32,tcol)}'
    yy=y0+82
    for name,num in lines:
        s+=txt(x0+36,yy,name,44,NAVY,anchor="start",family="Georgia, serif")+(txt(x0+w-36,yy,num,44,NAVY,anchor="end",family="Georgia, serif") if num else "")
        yy+=72
    return s
save("D1", dir_arrow([("VIENNE","30"),("LYON","58")],True,"N7",1))
save("D3", dir_arrow([("VIENNE","25")],True,"N7",-1))
save("D7", dir_rect([("VIENNE","73"),("LYON","101")],"N7","N7"))
save("D8", dir_rect([("VIENNE","40")]))
save("D6b", f'<polygon points="90,225 420,225 420,180 540,300 420,420 420,375 90,375" fill="white" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/>{txt(300,330,"✈ BRON",62,NAVY,family="Georgia, serif")}')
save("E1a", dir_rect([("HÉBÉCOURT","")],"N16","N16"))
save("E1b", dir_rect([("HÉBÉCOURT","")],"C1","C1"))
save("E1c", dir_rect([("NOUSSEVILLER",""),("LES-PUTTELANGE","")],"D97","D97"))
save("E1d", dir_rect([("HÉBÉCOURT","")],"N16","N16")+f'<line x1="118" y1="315" x2="482" y2="205" stroke="{RED}" stroke-width="14"/>')
# ---- F bornes
def borne(top_label, top_color, top_tcol, lines, split=False, sub=None):
    s=(f'<path d="M182 520 L182 252 A118 118 0 0 1 418 252 L418 520 Z" fill="white" stroke="{NAVY}" stroke-width="8"/>'
       f'<path d="M182 254 A118 118 0 0 1 418 254 L418 322 L182 322 Z" fill="{top_color}"/>{txt(300,300,top_label,54,top_tcol)}')
    if split:
        s+=f'<line x1="300" y1="322" x2="300" y2="478" stroke="{NAVY}" stroke-width="5"/>{txt(243,382,lines[0][0],25,NAVY)}{txt(357,382,lines[0][1],25,NAVY)}{txt(243,455,lines[1][0],27,NAVY)}{txt(357,455,lines[1][1],27,NAVY)}'
    else:
        yy=382
        for a,b in lines:
            s+=txt(198,yy,a,24,NAVY,anchor="start",family="Georgia, serif")+(txt(402,yy,b,25,NAVY,anchor="end",family="Georgia, serif") if b else ""); yy+=64
    s+=f'<path d="M150 520 L450 520 L472 556 L128 556 Z" fill="white" stroke="{NAVY}" stroke-width="7"/>'
    return s
save("F1", borne("N 92", RED, WHITE, [("ISÈRE","DRÔME"),("16.5","8.5")], split=True))
save("F2", borne("D 51", "#F2C200", BLACK, [("MUREILS","2"),("St VALLIER","13")]))
save("F2N7", borne("N 7", RED, WHITE, [("TAIN L'H.","10"),("St RAMBERT","36.5")]))
save("F2a", borne("N 85", RED, WHITE, [("ALT. 851m",""),("LA MURE","8")]))
save("F3", f'<rect x="210" y="200" width="180" height="200" fill="white" stroke="{NAVY}" stroke-width="8"/>{txt(300,340,"8",110,NAVY)}')
# ---- G crossing signs
def striped_x(cx,cy,w,h,angle):
    return (f'<g transform="translate({cx},{cy}) rotate({angle})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="white" stroke="{BLACK}" stroke-width="4"/>'
      +''.join(f'<rect x="{-w/2+i*34}" y="{-h/2}" width="17" height="{h}" fill="{RED}"/>' for i in range(int(w//34)+1) if -w/2+i*34 < w/2)+'</g>')
def stop_sign(x,y,s=1.0):
    import math
    pts=[]
    for i in range(8):
        a=math.radians(22.5+i*45); pts.append(f"{x+95*s*math.cos(a):.1f},{y+95*s*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{RED}" stroke="white" stroke-width="7"/><polygon points="{" ".join(pts)}" fill="none" stroke="{BLACK}" stroke-width="3"/>{txt(x,y+26*s,"STOP",54*s,WHITE)}'
def crossing(double_x, light, stop):
    s=""
    top = 150 if light else 120
    s+=f'<rect x="95" y="{top}" width="410" height="255" rx="22" fill="{GREY}" stroke="{BLACK}" stroke-width="5"/>'
    s+=striped_x(300,top+128,360,52,-32); s+=striped_x(300,top+128,360,52,32)
    if double_x:
        s+=striped_x(300,top+185,360,52,-32); s+=striped_x(300,top+185,360,52,32)
    if light:
        s+=f'<circle cx="300" cy="82" r="52" fill="{GREY}" stroke="{BLACK}" stroke-width="5"/><circle cx="300" cy="82" r="30" fill="{RED}"/><circle cx="300" cy="{top+18}" r="24" fill="{GREY}" stroke="{BLACK}" stroke-width="4"/>'
    if stop: s+=stop_sign(300,top+345,1.05)
    return s
save("G1", crossing(False,False,True))
save("G1a", crossing(True,False,True))
save("G1bis", crossing(False,True,False))
save("G1abis", crossing(True,True,False))
# ---- H signs
def h_arrow(inner, filled=False):
    if filled:
        return f'<polygon points="70,225 510,225 510,165 560,300 510,435 510,375 70,375" fill="{NAVY}"/>{inner}'
    return f'<polygon points="70,225 510,225 510,165 560,300 510,435 510,375 70,375" fill="white" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round"/>{inner}'
save("H1", h_arrow(txt(290,338,"Centre Ville",64,NAVY,family="Georgia, serif")))
save("H1bis", f'<polygon points="150,240 430,240 430,205 500,300 430,395 430,360 150,360" fill="{NAVY}"/>{txt(290,330,"Musée",58,WHITE,family="Georgia, serif")}')
tent=f'<polygon points="300,205 375,315 225,315" fill="none" stroke="{NAVY}" stroke-width="11"/><path d="M300 205 L375 315 M225 315 L285 250 L315 265" stroke="{NAVY}" stroke-width="9" fill="none"/>'
caravan=f'<rect x="205" y="245" width="190" height="82" rx="38" fill="{NAVY}"/><rect x="228" y="262" width="44" height="32" fill="white"/><circle cx="300" cy="332" r="16" fill="white" stroke="{NAVY}" stroke-width="6"/>'
save("H2a", h_arrow(tent+txt(300,415,"500 m",52,NAVY)))
save("H2b", h_arrow(caravan+txt(300,415,"500 m",52,NAVY)))
h2c_tent=f'<polygon points="300,178 362,282 238,282" fill="none" stroke="{NAVY}" stroke-width="11"/><polygon points="300,228 330,282 270,282" fill="{NAVY}"/>'
h2c_car=f'<rect x="212" y="300" width="176" height="78" rx="36" fill="{NAVY}"/><rect x="240" y="322" width="44" height="34" rx="8" fill="white"/><circle cx="300" cy="382" r="16" fill="{NAVY}"/><circle cx="300" cy="382" r="7" fill="white"/>'
save("H2c", h_arrow(h2c_tent+h2c_car+txt(300,445,"500 m",46,NAVY)))
h2d_house=f'<rect x="218" y="292" width="78" height="58" fill="{NAVY}"/><polygon points="206,294 257,248 308,294" fill="{NAVY}"/>'
h2d_tree=f'<rect x="372" y="322" width="14" height="34" fill="{NAVY}"/><polygon points="379,222 420,292 400,292 432,348 326,348 358,292 338,292" fill="{NAVY}"/>'
save("H2d", h_arrow(h2d_house+h2d_tree+txt(300,425,"500 m",50,NAVY)))
print("ALL DRAWN")
