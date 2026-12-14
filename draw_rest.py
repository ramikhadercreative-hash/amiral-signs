# -*- coding: utf-8 -*-
"""Draw remaining French book signs (Wikimedia throttled) as clean SVGs matching the book."""
import math, os
BLUE="#003399"; NAVY="#1B2E6B"; RED="#E2001A"; BLACK="#111111"; WHITE="#FFFFFF"; ORANGE="#E89B0C"; GREY="#C7CEDA"
os.makedirs("assets_book",exist_ok=True)
def save(code,body):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="600" height="600"><rect width="600" height="600" fill="white"/>{body}</svg>'
    open(f"assets_book/{code}.svg","w",encoding="utf-8").write(s); print("drew",code)
def txt(x,y,s,size=44,color=BLACK,anchor="middle",weight="700",family="Arial, sans-serif"):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{s}</text>'
def arrow(cx,cy,L,W,ang,color):
    a=math.radians(ang); dx,dy=math.cos(a),math.sin(a); px,py=-dy,dx
    sh=L*0.6
    pts=[(cx-dx*L/2+px*W/2,cy-dy*L/2+py*W/2),(cx-dx*L/2+dx*sh+px*W/2,cy-dy*L/2+dy*sh+py*W/2),
    (cx-dx*L/2+dx*sh+px*W*1.2,cy-dy*L/2+dy*sh+py*W*1.2),(cx+dx*L/2,cy+dy*L/2),
    (cx-dx*L/2+dx*sh-px*W*1.2,cy-dy*L/2+dy*sh-py*W*1.2),(cx-dx*L/2+dx*sh-px*W/2,cy-dy*L/2+dy*sh-py*W/2),
    (cx-dx*L/2-px*W/2,cy-dy*L/2-py*W/2)]
    return f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x,y in pts)}" fill="{color}"/>'
def curved_arrow(cx,cy,scale,flip,color):
    # shaft from bottom curving to horizontal; flip=1 turns right, -1 left
    return (f'<g transform="translate({cx},{cy}) scale({flip*scale},{scale})">'
      f'<path d="M0 120 L0 10 A70 70 0 0 1 70 -60 L120 -60" fill="none" stroke="{color}" stroke-width="34" stroke-linecap="square"/>'
      f'<polygon points="108,-102 172,-60 108,-18" fill="{color}"/></g>')
def fork_arrow(cx,cy,scale,branches,color):
    # branches: subset of ('up','left','right')
    s=f'<g transform="translate({cx},{cy}) scale({scale})">'
    s+=f'<path d="M0 130 L0 0" stroke="{color}" stroke-width="30"/>'
    if 'up' in branches: s+=f'<path d="M0 0 L0 -70" stroke="{color}" stroke-width="30"/><polygon points="-38,-58 38,-58 0,-125" fill="{color}"/>'
    if 'right' in branches: s+=f'<path d="M0 30 Q0 -30 62 -30 L95 -30" fill="none" stroke="{color}" stroke-width="28"/><polygon points="82,-68 152,-30 82,8" fill="{color}"/>'
    if 'left' in branches: s+=f'<path d="M0 30 Q0 -30 -62 -30 L-95 -30" fill="none" stroke="{color}" stroke-width="28"/><polygon points="-82,-68 -152,-30 -82,8" fill="{color}"/>'
    return s+'</g>'
def person(x,y,s,c):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-78" r="16" fill="{c}"/>'
      f'<path d="M0 -60 L-4 -6 L-30 58 M-4 -6 L26 22 L20 64 M-2 -34 L-30 -2 M-2 -34 L28 -14" stroke="{c}" stroke-width="14" fill="none" stroke-linecap="round"/></g>')
def bike(x,y,s,c):
    return (f'<g transform="translate({x},{y}) scale({s})" stroke="{c}" fill="none" stroke-width="10" stroke-linecap="round">'
      f'<circle cx="-58" cy="38" r="34"/><circle cx="58" cy="38" r="34"/>'
      f'<path d="M-58 38 L-6 38 L14 -22 L-38 -22 Z M-6 38 L8 -4 M58 38 L14 -22 M14 -22 L40 -28 L46 -10"/></g>')
def cyclist(x,y,s,c,flip=1):
    return (f'<g transform="translate({x},{y}) scale({flip*s},{s})">'
      f'<circle cx="-56" cy="44" r="32" fill="none" stroke="{c}" stroke-width="9"/><circle cx="56" cy="44" r="32" fill="none" stroke="{c}" stroke-width="9"/>'
      f'<path d="M-56 44 L-6 44 L12 -16 L-36 -16 Z M-6 44 L8 -2 M56 44 L12 -16" fill="none" stroke="{c}" stroke-width="9"/>'
      f'<circle cx="4" cy="-70" r="14" fill="{c}"/><path d="M4 -56 L-14 -8 L-30 18 M-14 -8 L18 10 L30 26 M2 -42 L28 -20" stroke="{c}" stroke-width="11" fill="none" stroke-linecap="round"/></g>')
def car_front(x,y,w,c,bg=WHITE):
    return (f'<path d="M{x-w*0.32} {y-w*0.28} L{x-w*0.22} {y-w*0.42} L{x+w*0.22} {y-w*0.42} L{x+w*0.32} {y-w*0.28} Z" fill="{c}"/>'
      f'<rect x="{x-w/2}" y="{y-w*0.28}" width="{w}" height="{w*0.52}" rx="{w*0.08}" fill="{c}"/>'
      f'<circle cx="{x-w*0.32}" cy="{y+w*0.02}" r="{w*0.09}" fill="{bg}"/><circle cx="{x+w*0.32}" cy="{y+w*0.02}" r="{w*0.09}" fill="{bg}"/>'
      f'<rect x="{x-w*0.14}" y="{y-w*0.38}" width="{w*0.28}" height="{w*0.12}" fill="{bg}"/>')
def car_side(x,y,w,c,rot=0):
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x-w/2} {y+16} L{x-w/2} {y-4} L{x-w*0.3} {y-6} L{x-w*0.12} {y-32} L{x+w*0.12} {y-32} L{x+w*0.3} {y-6} L{x+w/2} {y} L{x+w/2} {y+16} Z" fill="{c}"/>'
      f'<circle cx="{x-w*0.27}" cy="{y+18}" r="13" fill="{c}"/><circle cx="{x+w*0.27}" cy="{y+18}" r="13" fill="{c}"/></g>')
def truck(x,y,w,c,bg=WHITE):
    return (f'<rect x="{x-w*0.42}" y="{y-w*0.30}" width="{w*0.52}" height="{w*0.44}" fill="{c}"/>'
      f'<path d="M{x+w*0.10} {y+w*0.14} L{x+w*0.10} {y-w*0.10} L{x+w*0.26} {y-w*0.10} L{x+w*0.42} {y+w*0.04} L{x+w*0.42} {y+w*0.14} Z" fill="{c}"/>'
      f'<rect x="{x+w*0.16}" y="{y-w*0.04}" width="{w*0.14}" height="{w*0.12}" fill="{bg}"/>'
      f'<circle cx="{x-w*0.24}" cy="{y+w*0.18}" r="{w*0.11}" fill="{c}"/><circle cx="{x+w*0.24}" cy="{y+w*0.18}" r="{w*0.11}" fill="{c}"/>')
def bus(x,y,w,h,c,bg):
    s=f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="18" fill="{c}"/>'
    for i in range(5): s+=f'<rect x="{x-w/2+14+i*(w-28)/5:.0f}" y="{y-h/2+13}" width="{(w-28)/5-10:.0f}" height="{h*0.34}" fill="{bg}"/>'
    s+=f'<circle cx="{x-w*0.28}" cy="{y+h/2}" r="{h*0.16}" fill="{c}" stroke="{bg}" stroke-width="5"/><circle cx="{x+w*0.28}" cy="{y+h/2}" r="{h*0.16}" fill="{c}" stroke="{bg}" stroke-width="5"/>'
    return s
def tractor(x,y,s,c):
    return (f'<g transform="translate({x},{y}) scale({s})">'
      f'<circle cx="52" cy="42" r="46" fill="{c}"/><circle cx="52" cy="42" r="18" fill="white"/>'
      f'<circle cx="-58" cy="62" r="26" fill="{c}"/><circle cx="-58" cy="62" r="9" fill="white"/>'
      f'<path d="M-70 30 L8 30 L30 -6 L-6 -6 Z" fill="{c}"/><rect x="22" y="-44" width="42" height="40" fill="{c}"/>'
      f'<circle cx="40" cy="-66" r="14" fill="{c}"/></g>')
def horse(x,y,s,c,rider=False):
    g=(f'<g transform="translate({x},{y}) scale({s})">'
      f'<path d="M-70 -18 L-78 52 M-38 -14 L-30 54 M44 -14 L52 54 M72 -12 L86 50" stroke="{c}" stroke-width="13" stroke-linecap="round"/>'
      f'<path d="M-84 -34 C-50 -58 30 -58 62 -40 L96 -72 L118 -58 L86 -18 C60 6 -30 8 -66 -6 Z" fill="{c}"/>'
      f'<path d="M-84 -34 q-26 4 -30 34 q16 2 26 -12" fill="{c}"/></g>')
    if rider: g+=person(x-6,y-118*s,0.8*s,c)
    return g
def moto(x,y,s,c):
    return (f'<g transform="translate({x},{y}) scale({s})">'
      f'<circle cx="-52" cy="40" r="30" fill="none" stroke="{c}" stroke-width="10"/><circle cx="54" cy="40" r="30" fill="none" stroke="{c}" stroke-width="10"/>'
      f'<path d="M-52 40 L-6 6 L30 40 L54 40 M-6 6 L-26 -16 L8 -22 L24 4 M30 40 L44 -2 L62 -8" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/></g>')
def horn(x,y,s,c):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 -42 L38 -78 L38 78 L-70 42 Z" fill="{c}"/><rect x="38" y="-16" width="44" height="32" fill="{c}"/><path d="M-70 -42 q-18 42 0 84" stroke="{c}" stroke-width="12" fill="none"/></g>')
def phone(x,y,s,c):
    return (f'<g transform="translate({x},{y}) rotate(38) scale({s})">'
      f'<path d="M-95 -52 A115 115 0 0 0 95 -52" fill="none" stroke="{c}" stroke-width="38" stroke-linecap="round"/>'
      f'<rect x="-128" y="-78" width="58" height="52" rx="16" fill="{c}"/><rect x="70" y="-78" width="58" height="52" rx="16" fill="{c}"/></g>')
def tent(x,y,s,c):
    return (f'<g transform="translate({x},{y}) scale({s})"><polygon points="0,-78 -92,58 92,58" fill="{c}"/>'
      f'<polygon points="0,-6 -34,58 34,58" fill="white"/><path d="M-18 -94 L18 -94 M-14 -94 L0 -66 L14 -94" stroke="{c}" stroke-width="8" fill="none"/></g>')
def caravan(x,y,s,c,bg=WHITE):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-88" y="-52" width="176" height="96" rx="42" fill="{c}"/>'
      f'<rect x="-58" y="-30" width="42" height="36" rx="8" fill="{bg}"/><circle cx="0" cy="48" r="17" fill="{c}"/><circle cx="0" cy="48" r="7" fill="{bg}"/></g>')
def plane(x,y,s,c,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-110 0 L60 -16 L118 0 L60 16 Z" fill="{c}"/>'
      f'<path d="M-20 -8 L28 -72 L62 -72 L34 -10 Z" fill="{c}"/><path d="M-6 10 L22 66 L54 66 L26 8 Z" fill="{c}"/>'
      f'<path d="M-104 -4 L-128 -34 L-104 -36 L-84 -6 Z" fill="{c}"/></g>')
def tree(x,y,s,c):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-8" y="18" width="16" height="52" fill="{c}"/>'
      f'<path d="M0 -88 L44 -28 L24 -28 L58 22 L-58 22 L-24 -28 L-44 -28 Z" fill="{c}"/></g>')
def waves(x,y,w,c):
    s=""
    for r in range(2):
        s+=f'<path d="M{x} {y+r*24} q{w/8-6} -18 {w/4} 0 t{w/4} 0 t{w/4} 0 t{w/4} 0" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>'
    return s
def explosion(x,y,s):
    pts=[]
    for i in range(24):
        a=math.radians(i*15); r=s*(1.0 if i%2==0 else 0.45)
        pts.append(f"{x+r*math.cos(a):.0f},{y+r*math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="{RED}"/><polygon points="{" ".join(f"{x+(s*0.45 if i%2==0 else s*0.2)*math.cos(math.radians(i*15)):.0f},{y+(s*0.45 if i%2==0 else s*0.2)*math.sin(math.radians(i*15)):.0f}" for i in range(24))}" fill="#FFC400"/>'
# templates
def danger(pict):
    return (f'<polygon points="300,42 560,512 40,512" fill="white" stroke="{BLACK}" stroke-width="7" stroke-linejoin="round"/>'
      f'<polygon points="300,98 510,478 90,478" fill="white" stroke="{RED}" stroke-width="46" stroke-linejoin="round"/>{pict}')
def red_ring(pict):
    return f'<circle cx="300" cy="300" r="245" fill="white" stroke="{BLACK}" stroke-width="5"/><circle cx="300" cy="300" r="206" fill="white" stroke="{RED}" stroke-width="78"/>{pict}'
def red_ring_diag(pict):
    return red_ring(pict+f'<line x1="168" y1="168" x2="432" y2="432" stroke="{RED}" stroke-width="34"/>')
def blue_disc(pict):
    return f'<circle cx="300" cy="300" r="245" fill="{BLUE}" stroke="{BLACK}" stroke-width="5"/>{pict}'
def end_blue(pict):
    return blue_disc(pict+'<line x1="165" y1="435" x2="435" y2="165" stroke="'+RED+'" stroke-width="40"/>')
def end_white(pict,band=BLACK):
    return f'<circle cx="300" cy="300" r="245" fill="white" stroke="{BLACK}" stroke-width="6"/><line x1="172" y1="428" x2="428" y2="172" stroke="{band}" stroke-width="46"/>{pict}'
def blue_sq(pict):
    return f'<rect x="62" y="62" width="476" height="476" rx="26" fill="{BLUE}" stroke="{BLACK}" stroke-width="5"/>{pict}'
def white_sq(pict):
    return (f'<rect x="70" y="70" width="460" height="460" rx="24" fill="white" stroke="{BLACK}" stroke-width="5"/>'
      f'<rect x="98" y="98" width="404" height="404" rx="12" fill="none" stroke="{NAVY}" stroke-width="24"/>{pict}')

# A signs
save("A6", danger(f'<path d="M300 300 L410 420 L450 420 L340 280 Z" fill="{BLACK}"/>{car_side(265,268,160,BLACK,-36)}{waves(250,430,280,BLUE)}'))
save("A7", danger('<g fill="'+BLACK+'">'+''.join(f'<rect x="{225+i*42}" y="265" width="22" height="150"/><polygon points="{225+i*42},265 {236+i*42},232 {247+i*42},265"/>' for i in range(4))+'</g><rect x="205" y="305" width="200" height="20" fill="'+BLACK+'"/><rect x="205" y="365" width="200" height="20" fill="'+BLACK+'"/>'))
save("A18", danger(arrow(255,320,200,52,90,BLACK)+arrow(350,320,200,52,-90,BLACK)))
save("A19", danger(f'<path d="M385 210 L460 430 L300 430 L320 330 L355 270 Z" fill="{NAVY}"/><circle cx="315" cy="275" r="10" fill="{BLACK}"/><circle cx="295" cy="320" r="8" fill="{BLACK}"/><circle cx="278" cy="365" r="7" fill="{BLACK}"/><rect x="185" y="425" width="260" height="10" fill="{BLACK}"/>'))
save("A20", danger(f'<polygon points="200,340 320,340 300,435 185,435" fill="{NAVY}"/>{car_side(375,300,150,BLACK,-32)}{waves(220,455,260,BLUE)}'))
save("A21b", danger(cyclist(300,330,1.15,BLACK,-1)))
save("A23", danger(plane(300,330,1.05,BLACK,-18)))
save("A24", danger('<line x1="390" y1="450" x2="390" y2="225" stroke="'+BLACK+'" stroke-width="13"/><polygon points="390,232 195,260 390,312" fill="'+RED+'"/><path d="M345 242 L345 300 M300 250 L300 292 M255 258 L255 284" stroke="white" stroke-width="14"/>'))
# B prohibitions
save("B0", red_ring(""))
save("B1", f'<circle cx="300" cy="300" r="238" fill="{RED}" stroke="{BLACK}" stroke-width="5"/><rect x="182" y="272" width="236" height="56" fill="white"/>')
save("B2a", red_ring(curved_arrow(300,315,1.05,-1,NAVY))+'<line x1="168" y1="168" x2="432" y2="432" stroke="'+RED+'" stroke-width="30"/>')
save("B2c", red_ring('<path d="M235 415 L235 320 A62 62 0 0 1 359 320 L359 270" fill="none" stroke="'+NAVY+'" stroke-width="32"/><polygon points="318,300 400,300 359,242" fill="'+NAVY+'"/>')+'<line x1="168" y1="168" x2="432" y2="432" stroke="'+RED+'" stroke-width="30"/>')
save("B3", red_ring(car_front(245,300,120,RED)+car_front(360,300,120,NAVY)))
save("B3a", red_ring(truck(250,300,150,RED)+car_front(390,315,105,NAVY)))
def halte(top,bottom):
    return red_ring(txt(300,258,top,58,NAVY)+f'<rect x="200" y="282" width="200" height="30" fill="{NAVY}"/>{txt(300,372,bottom,44,NAVY)}')
save("B4", halte("DOUANE","ZOLL")); save("B5a", halte("HALTE","GENDARMERIE")); save("B5b", halte("HALTE","POLICE")); save("B5c", halte("HALTE","PÉAGE"))
save("B7a", red_ring_diag(car_front(360,245,120,NAVY)+moto(245,360,0.85,NAVY)))
save("B7b", red_ring_diag(car_front(375,230,105,NAVY)+bike(230,300,0.8,NAVY)+moto(250,385,0.7,NAVY)))
save("B8", red_ring(truck(300,305,260,NAVY)))
save("B9a", red_ring(person(300,325,1.35,NAVY)))
save("B9b", red_ring(bike(300,320,1.5,NAVY)))
save("B9c", red_ring(horse(250,315,1.25,NAVY)+'<rect x="365" y="305" width="105" height="20" fill="'+NAVY+'"/><circle cx="390" cy="352" r="21" fill="'+NAVY+'"/><circle cx="448" cy="352" r="21" fill="'+NAVY+'"/><path d="M340 315 L372 318" stroke="'+NAVY+'" stroke-width="9"/>'+person(415,262,0.85,NAVY)))
save("B9d", red_ring(tractor(300,315,1.35,NAVY)))
save("B9e", red_ring('<circle cx="225" cy="365" r="38" fill="none" stroke="'+NAVY+'" stroke-width="11"/><path d="M225 365 L225 330 M196 340 L254 390 M254 340 L196 390" stroke="'+NAVY+'" stroke-width="8"/>'+person(360,330,1.3,NAVY)+'<path d="M345 305 L268 352" stroke="'+NAVY+'" stroke-width="11"/>'))
save("B9f", red_ring(bus(300,300,290,130,NAVY,WHITE)))
save("B9g", red_ring(moto(300,320,1.5,NAVY)))
save("B10a", red_ring(truck(300,280,240,NAVY)+txt(300,410,"◄ 10 m ►",52,NAVY)))
save("B11", red_ring(txt(300,335,"2,5m",105,NAVY)+f'<polygon points="128,300 168,282 168,318" fill="{NAVY}"/><polygon points="472,300 432,282 432,318" fill="{NAVY}"/>'))
save("B12", red_ring(txt(300,335,"3,5m",105,NAVY)+f'<polygon points="300,178 282,218 318,218" fill="{NAVY}"/><polygon points="300,422 282,382 318,382" fill="{NAVY}"/>'))
save("B13", red_ring(txt(300,340,"12 t",120,NAVY)))
save("B13a", red_ring(txt(300,295,"6 t",110,NAVY)+f'<rect x="205" y="345" width="190" height="18" fill="{NAVY}"/><circle cx="215" cy="385" r="22" fill="{NAVY}"/><circle cx="385" cy="385" r="22" fill="{NAVY}"/>'))
save("B14", red_ring(txt(300,345,"50",165,NAVY)))
save("B16", red_ring(horn(285,300,1.35,NAVY))+'<line x1="168" y1="168" x2="432" y2="432" stroke="'+RED+'" stroke-width="30"/>')
save("B17", red_ring(car_side(205,385,155,NAVY)+car_side(400,250,155,NAVY)+txt(300,335,"70 m",62,NAVY)))
save("B18a", red_ring(explosion(300,255,64)+car_front(300,398,190,NAVY)))
save("B18c", red_ring(f'<rect x="215" y="215" width="170" height="140" fill="{ORANGE}" stroke="{NAVY}" stroke-width="8"/><rect x="200" y="355" width="200" height="20" fill="{NAVY}"/><circle cx="245" cy="395" r="24" fill="{NAVY}"/><circle cx="360" cy="395" r="24" fill="{NAVY}"/>'))
save("B19", red_ring(txt(300,255,"INTERDIT",56,NAVY)+txt(300,320,"AUX",52,NAVY)+txt(300,388,"TROUPEAUX",50,NAVY)))
# B mandatory directions
save("B21-1", blue_disc(arrow(300,300,280,64,0,WHITE)))
save("B21-2", blue_disc(arrow(300,300,280,64,180,WHITE)))
save("B21a1", blue_disc(arrow(300,300,270,62,45,WHITE)))
save("B21a2", blue_disc(arrow(300,300,270,62,135,WHITE)))
save("B21b", blue_disc(arrow(300,300,280,64,-90,WHITE)))
save("B21c1", blue_disc(curved_arrow(285,320,1.35,1,WHITE)))
save("B21c2", blue_disc(curved_arrow(315,320,1.35,-1,WHITE)))
save("B21d1", blue_disc(fork_arrow(270,300,1.25,('up','right'),WHITE)))
save("B21d2", blue_disc(fork_arrow(330,300,1.25,('up','left'),WHITE)))
save("B21e", blue_disc(fork_arrow(300,315,1.25,('left','right'),WHITE)))
save("B22a", blue_disc(bike(300,320,1.55,WHITE)))
save("B22b", blue_disc(person(265,320,1.3,WHITE)+person(360,345,0.9,WHITE)))
save("B22c", blue_disc(horse(300,330,1.35,WHITE,True)))
save("B25", blue_disc(txt(300,350,"30",170,WHITE)))
save("B29", blue_disc(txt(300,240,"ALLUMEZ",64,WHITE)+txt(300,320,"VOS",60,WHITE)+txt(300,400,"FEUX",64,WHITE)))
# ends
save("B31", end_white(""))
save("B34", end_white(car_front(240,310,140,NAVY)+car_front(365,310,140,NAVY)))
save("B34a", end_white(truck(245,305,175,NAVY)+car_front(402,322,125,NAVY)))
save("B35", end_white(horn(285,300,1.3,NAVY)))
save("B40", end_blue(bike(300,320,1.5,WHITE)))
save("B41", end_blue(person(265,320,1.3,WHITE)+person(360,345,0.9,WHITE)))
save("B42", end_blue(horse(300,330,1.35,WHITE,True)))
save("B43", end_blue(txt(285,350,"30",165,WHITE)))
save("B44", end_blue('<circle cx="300" cy="300" r="92" fill="none" stroke="white" stroke-width="52"/><circle cx="300" cy="300" r="118" fill="none" stroke="white" stroke-width="10" stroke-dasharray="4 22"/>'))
save("B49", blue_disc(txt(300,235,"FIN",56,WHITE)+txt(300,300,"D'ALLUMAGE",50,WHITE)+txt(300,360,"DES",50,WHITE)+txt(300,422,"FEUX",56,WHITE)))
save("B50a", (f'<rect x="80" y="80" width="440" height="440" rx="26" fill="white" stroke="{NAVY}" stroke-width="10"/>'
  f'<line x1="105" y1="495" x2="495" y2="105" stroke="{NAVY}" stroke-width="64"/>'
  f'<circle cx="300" cy="300" r="108" fill="{GREY}"/><circle cx="300" cy="300" r="80" fill="{NAVY}"/><line x1="243" y1="357" x2="357" y2="243" stroke="{GREY}" stroke-width="20"/>'))
# C signs
save("C1a", blue_sq(txt(300,400,"P",280,WHITE)))
save("C1b", blue_sq(txt(255,395,"P",270,WHITE)+'<g transform="translate(422,418) scale(0.82)">'+caravan(0,0,1,WHITE)+'</g>'))
save("C3", (f'<rect x="105" y="75" width="390" height="450" fill="white" stroke="{RED}" stroke-width="16"/>'
  +tree(300,270,1.25,NAVY)
  +'<path d="M215 405 q18 -52 42 -30 q-6 22 14 26 q34 -30 44 4 q26 6 10 34 l-110 0 Z" fill="'+RED+'"/>'
  +'<polygon points="300,352 325,392 278,392" fill="#FFC400"/>'
  +'<line x1="205" y1="430" x2="300" y2="392" stroke="#D9A400" stroke-width="10"/>'
  +txt(300,492,"ATTENTION AU FEU",34,NAVY)))
save("C4b", blue_sq(txt(300,360,"30",185,WHITE)+'<line x1="150" y1="450" x2="450" y2="150" stroke="'+RED+'" stroke-width="42"/>'))
save("C5", blue_sq(txt(300,345,"TAXIS",105,WHITE)))
save("C6", blue_sq(bus(300,300,330,150,WHITE,BLUE)))
save("C13b", blue_sq('<rect x="150" y="283" width="240" height="36" fill="white"/><rect x="354" y="283" width="36" height="110" fill="white"/>'))
save("C18", blue_sq(arrow(225,300,230,58,90,RED)+arrow(380,300,230,58,-90,WHITE)))
save("C107", blue_sq(car_front(300,310,280,WHITE,BLUE)))
save("C108", blue_sq(car_front(300,310,280,WHITE,BLUE)+'<line x1="145" y1="455" x2="455" y2="145" stroke="'+RED+'" stroke-width="38"/>'))
save("CE1", white_sq('<rect x="262" y="195" width="76" height="210" fill="'+RED+'"/><rect x="195" y="262" width="210" height="76" fill="'+RED+'"/>'))
save("CE2a", white_sq(phone(300,275,1.15,NAVY)+txt(215,440,"S.O.S.",54,NAVY,anchor="middle")))
save("CE2b", white_sq(phone(300,300,1.25,NAVY)))
save("CE4a", white_sq(tent(300,305,1.45,NAVY)))
save("CE4b", white_sq(caravan(300,305,1.45,NAVY)))
save("CE4c", white_sq(tent(300,225,1.0,NAVY)+caravan(300,395,1.25,NAVY)))
save("CE7", white_sq(tree(330,310,1.5,NAVY)+'<rect x="185" y="340" width="85" height="12" fill="'+NAVY+'"/><path d="M200 352 L200 395 M255 352 L255 395" stroke="'+NAVY+'" stroke-width="9"/>'))
autoroute=(f'<polygon points="282,445 292,240 252,240 168,445" fill="white"/><polygon points="318,445 308,240 348,240 432,445" fill="white"/>'
  f'<rect x="235" y="198" width="130" height="16" fill="white"/><rect x="292" y="175" width="16" height="40" fill="white"/>')
save("C207", blue_sq(autoroute))
save("C208", blue_sq(autoroute+'<line x1="150" y1="450" x2="450" y2="150" stroke="'+RED+'" stroke-width="40"/>'))
print("ALL REST DRAWN")
