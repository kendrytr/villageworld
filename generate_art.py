from pathlib import Path
import random, math
P=Path(__file__).parent
r=random.Random(53)
def svg(w,h,body):
 return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#a4b4b3"/><stop offset="1" stop-color="#e1d7b5"/></linearGradient><linearGradient id="grass" x2="0" y2="1"><stop stop-color="#8a9561"/><stop offset="1" stop-color="#455b38"/></linearGradient><linearGradient id="wall" x2="1" y2=".5"><stop stop-color="#e5dfc7"/><stop offset="1" stop-color="#a9a68d"/></linearGradient><linearGradient id="roof" x2="0" y2="1"><stop stop-color="#706c5d"/><stop offset="1" stop-color="#393e35"/></linearGradient><linearGradient id="wood" x2="0" y2="1"><stop stop-color="#a18b69"/><stop offset="1" stop-color="#514432"/></linearGradient><radialGradient id="leaf"><stop stop-color="#a0a36b"/><stop offset=".55" stop-color="#657749"/><stop offset="1" stop-color="#384b32"/></radialGradient><radialGradient id="apple" cx=".35" cy=".27" r=".8"><stop stop-color="#e0a067"/><stop offset=".4" stop-color="#b54e36"/><stop offset="1" stop-color="#68312b"/></radialGradient><filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter></defs>{body}</svg>'''
def rect(x,y,w,h,c,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def path(d,c,extra=''):return f'<path d="{d}" fill="{c}" {extra}/>'
def ell(x,y,rx,ry,c,extra=''):return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'
def line(x,y,X,Y,c,w=1):return f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def tree(x,y,s):
 b=ell(x+14*s,y+7*s,75*s,14*s,'#303d28','opacity=".25"')+path(f'M{x-9*s} {y} Q{x+1*s} {y-100*s} {x-6*s} {y-165*s} L{x+9*s} {y-170*s} Q{x+10*s} {y-62*s} {x+14*s} {y}Z','#665341')
 for i in range(11):
  dx=r.uniform(-73,73)*s; dy=r.uniform(-220,-120)*s
  b+=line(x,y-80*s,x+dx,y+dy,'#67543d',3*s)
  b+=ell(x+dx,y+dy,r.uniform(33,60)*s,r.uniform(25,47)*s,'url(#leaf)')
 for i in range(130):
  a=r.uniform(0,math.tau); rad=math.sqrt(r.random()); X=x+math.cos(a)*rad*104*s;Y=y-170*s+math.sin(a)*rad*76*s
  b+=ell(round(X,1),round(Y,1),r.uniform(2,8)*s,r.uniform(1,4)*s,r.choice(['#b5b27b','#85955b','#46583b','#647649']),f'opacity="{r.uniform(.22,.67):.2f}"')
 return b
def house(x,y,w,h,brick=False):
 b=ell(x+w*.54,y+6,w*.72,13,'#394433','opacity=".2"'); top=y-h; roof=top-h*.42
 b+=rect(x,top,w,h,'#9f6b53' if brick else 'url(#wall)')
 if brick:
  for j in range(int(h/9)):
   for i in range(int(w/22)):
    X=x+i*22+(j%2)*10;Y=top+j*9
    if X+18<x+w:b+=rect(X,Y,18,7,r.choice(['#a76e54','#986049','#b77c60','#88543e']))
 else:
  for j in range(int(h/10)):b+=line(x,top+j*10,x+w,top+j*10,'#aaa48d',.8)
 b+=path(f'M{x-14} {top+3} L{x+w*.18} {roof} L{x+w*.83} {roof} L{x+w+14} {top+3}Z','url(#roof)')
 for j in range(10):
  f=j/10;Y=roof+(top-roof)*f; X=x+w*.18-(w*.18+10)*f; b+=line(X,Y,x+w*.83+(w*.17+10)*f,Y,'#969080',.8)
 b+=rect(x+w*.72,roof-35,23,48,'#9a6651')+rect(x+w*.72-3,roof-38,29,5,'#715444')
 for X in [x+w*.16,x+w*.68]:
  Y=top+20; b+=rect(X-9,Y-3,8,43,'#57624d')+rect(X+29,Y-3,8,43,'#57624d')+rect(X,Y,27,38,'#e4d8b9')+rect(X+3,Y+3,21,32,'#4d615d')+line(X+13,Y+2,X+13,Y+36,'#e0d6bd',2)+line(X+2,Y+17,X+25,Y+17,'#e0d6bd',2)
 X=x+w*.45; b+=rect(X-4,y-67,41,67,'#e1d5b9')+rect(X,y-64,33,64,'#435746')+rect(X+5,y-58,23,22,'#54654f')+ell(X+26,y-29,2,2,'#c9aa6b')+rect(X-9,y,50,6,'#80786a')
 return b
def landscape():
 b=rect(0,0,1800,900,'url(#sky)')
 for i in range(16):b+=ell(r.randrange(1800),r.randrange(20,250),r.randrange(70,230),r.randrange(10,28),'#f1e9d1','opacity=".16"')
 b+=path('M0 370 Q230 180 450 330T900 300T1350 310T1800 290V900H0Z','#82928a')+path('M0 390Q220 280 460 370T920 350T1380 330T1800 380V900H0Z','#74876c')+rect(0,390,1800,510,'url(#grass)')
 for i in range(55):b+=tree(i*35+r.randrange(-15,15),430+r.randrange(-20,25),r.uniform(.35,.66))
 b+=path('M0 650 Q400 520 810 545T1800 535 L1800 780Q1380 650 900 710T0 860Z','#b5a486')+path('M0 670Q420 550 810 566T1800 553','none','stroke="#d0bfa0" stroke-width="5" opacity=".6"')
 for x,y,w,h,brick in [(90,492,210,151,False),(335,480,180,120,True),(650,500,235,160,True),(930,486,180,132,False),(1240,490,245,158,False),(1530,477,190,128,True)]:b+=house(x,y,w,h,brick)
 # fence and kitchen gardens
 for x in range(1010,1790,30):b+=rect(x,500,5,50,'#b4ae94')+path(f'M{x} 500l2.5 -6 2.5 6Z','#d0c4a7')
 b+=rect(1010,513,780,4,'#a39d83')+rect(1010,537,780,4,'#b0a68a')
 for i in range(1100):
  x=r.randrange(1800);y=r.randrange(420,900)
  if 550+(x-900)**2/18000<y<710+(x-900)**2/18000:continue
  b+=line(x,y,x+r.randrange(-4,5),y-r.randrange(2,12),r.choice(['#8e9a63','#526a40','#bec08a','#76844d']),r.uniform(.5,1.6))
  if i%12==0:b+=ell(x,y-5,2,2,r.choice(['#e5d9b6','#c8b878','#b68c82']))
 for x,y,s in [(30,735,1.65),(570,530,.95),(1140,522,.94),(1780,745,1.7)]:b+=tree(x,y,s)
 b+=rect(0,0,1800,900,'#777','filter="url(#grain)" opacity=".10" style="mix-blend-mode:multiply"')
 return b
(P/'village.svg').write_text(svg(1800,900,landscape()))
def room(kind):
 b=rect(0,0,900,650,'#b6ac91')+rect(0,0,900,410,'url(#wall)')
 for i in range(0,900,80):b+=line(i,0,i,410,'#a79d84',1)
 b+=rect(40,35,240,260,'#6b5b45')+rect(53,48,214,230,'#9eaaa0')
 for i in range(12):b+=tree(60+i*20,278,.44)
 for x in [53,124,195,266]:b+=rect(x,48,5,230,'#dfd6bb')
 for y in [48,120,194,273]:b+=rect(53,y,214,5,'#dfd6bb')
 b+=rect(0,405,900,245,'url(#wood)')
 for i in range(20):b+=line(i*48,405,450+(i*48-450)*2,650,'#534839',1)
 if kind=='orchard':
  b=rect(0,0,900,650,'url(#sky)')+path('M0 260Q200 160 450 275T900 210V650H0Z','#849277')+rect(0,270,900,380,'url(#grass)')+house(620,315,220,155)
  for x in [95,380,795]:b+=tree(x,400,1.45)
 if kind=='garden':
  b=rect(0,0,900,650,'url(#sky)')+rect(0,240,900,410,'url(#grass)')+house(595,290,235,180,True)
  for x in range(0,900,35):b+=rect(x,270,5,70,'#b8b197')
  b+=rect(0,285,900,5,'#c0b79c')+rect(0,319,900,5,'#c0b79c')+tree(60,370,1.5)+tree(880,390,1.3)
 if kind=='letters':
  b+=rect(630,70,210,200,'#685842')
  for y in [125,190,260]:b+=rect(630,y,210,6,'#4f4737')
  for i in range(16):b+=rect(643+(i%8)*23,80+(i//8)*65,16,43,r.choice(['#8e7050','#67775e','#a39571','#7d5142']))
 if kind=='story':
  b+=rect(620,64,230,280,'#645640')
  for y in [130,198,270,338]:b+=rect(620,y,230,6,'#4c4231')
  for j in range(4):
   for i in range(10):b+=rect(630+i*20,77+j*69,15,46,r.choice(['#8e7050','#67775e','#a39571','#7d5142','#9b8779']))
 b+=ell(450,600,390,37,'#3e382a','opacity=".3"')+path('M70 403L830 403 900 535 0 535Z','url(#wood)')
 for i in range(14):b+=line(26,410+i*9,875,410+i*9,'#b39a72',.7)
 b+=rect(0,535,900,30,'#6e573d')+rect(50,565,30,85,'#554636')+rect(820,565,30,85,'#554636')+rect(0,0,900,650,'#777','filter="url(#grain)" opacity=".10" style="mix-blend-mode:multiply"')
 return b
for k in ['orchard','letters','garden','story']:(P/f'{k}.svg').write_text(svg(900,650,room(k)))
# standalone objects
(P/'apple.svg').write_text(svg(100,100,ell(50,88,35,7,'#463a28','opacity=".22"')+path('M50 25C14 8 5 40 15 64S39 93 50 83C68 95 87 69 88 43S66 15 50 25Z','url(#apple)')+path('M50 27Q46 12 55 6','none','stroke="#614831" stroke-width="5" stroke-linecap="round"')+path('M51 18Q66 1 82 13Q69 28 51 18Z','#627647')+ell(31,36,8,5,'#f0c18c','opacity=".45"')))
(P/'basket.svg').write_text(svg(160,110,path('M35 46Q35 -5 80 8Q125 -5 125 46','none','stroke="#987044" stroke-width="8"')+path('M9 43H151L135 100Q80 112 25 100Z','#a98655')+''.join(line(15+j*10,47,28+j*8,101,'#705437',2) for j in range(14))+''.join(line(13+i*2,52+i*8,147-i*2,52+i*8,'#d1ad73',3) for i in range(6))+ell(80,43,73,8,'#bd985f')))
(P/'icon.svg').write_text(svg(192,192,rect(0,0,192,192,'#344e3b','rx="32"')+house(36,145,120,76)+path('M23 151Q90 143 169 151','none','stroke="#d8c59a" stroke-width="4"')))
