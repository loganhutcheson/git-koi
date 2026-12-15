"""Deterministic pixel dragon inspired by Logan's rainbow terminal dragon."""
import argparse
import colorsys
import json
import math
from pathlib import Path
from PIL import Image, ImageDraw


def render(snapshot, output):
    days = snapshot['contribution_history']['days']
    total = sum(d['contribution_count'] for d in days)
    recent = sum(d['contribution_count'] for d in days[-7:])
    scale = .72 + .28 * min(1, math.log1p(total) / math.log1p(12750))
    # Rotate the palette as the seven-day contribution pattern shifts.
    hue = (.53 + sum((i+1)*d['contribution_count'] for i,d in enumerate(days[-7:]))*.037) % 1
    frames = []
    for frame in range(48):
        phase = math.tau * frame / 48
        bob = 3 * math.sin(phase)
        im = Image.new('RGBA', (256, 256))
        d = ImageDraw.Draw(im)
        # A circular night sky leaves the corners transparent on either GitHub theme.
        sky = '#101333'
        d.ellipse((15,15,241,241), fill=sky, outline='#8175ed', width=2)
        for y in range(135, 238):
            radius = int(math.sqrt(109**2 - (y-128)**2))
            d.line((128-radius,y,128+radius,y),(22+(y-135)//2,23,62+(y-135)//2))
        d.ellipse((51,48,112,109),fill='#fff3bf')
        d.ellipse((66,42,117,94),fill=sky)
        for i in range(63):
            x,y = (i*73+17)%222+17,(i*i*29+41)%162+20
            if (x-128)**2+(y-128)**2>105**2 or (x-82)**2+(y-78)**2<34**2:
                continue
            size = 2 if math.sin(phase*2+i*7)>.9 else 0
            d.line((x-size,y,x+size,y), '#b2eafe')
            d.line((x,y-size,x,y+size),'#fffaff')
        for i in range(3):
            t=(frame/48+i*.34)%1
            x,y=round(191-94*t),round(27+59*t)
            if .14<t<.93:
                d.line((x,y,x+14,y-9),'#867df7',2)
                d.rectangle((x,y,x+2,y+2),'#ffffff')
        # Jagged mountain silhouettes clipped to the inner rim.
        for x in range(24,233):
            bottom=128+int(math.sqrt(109**2-(x-128)**2))
            for base,offset,color in [(188,0,'#433481'),(206,19,'#211e50'),(219,9,sky)]:
                top=base+abs((x+offset)%49-24)-abs(x-128)//4
                if top<bottom:
                    d.line((x,top,x,bottom),color)
        def glow(shift):
            return tuple(round(255*v) for v in colorsys.hsv_to_rgb(
                (hue+shift)%1,.72,1))
        ink = '#20243d'
        def pt(p):
            return (round(128 + (p[0]-128)*scale), round(128+(p[1]-128+bob)*scale))
        def poly(points, fill, outline=ink):
            d.polygon([pt(p) for p in points], fill=fill, outline=outline, width=2)
        def line(points, fill, width=2):
            d.line([pt(p) for p in points], fill=fill, width=width)
        def ellipse(box, fill):
            d.ellipse([pt(box[:2]), pt(box[2:])], fill=fill)
        flap = math.sin(phase)
        # Far wing, with distinct joint and scalloped membrane.
        poly([(137,132),(158,99),(190,62+flap*29),(181,106),(199,120+flap*21),(172,119),(165,139)], '#554b91')
        # Long curling tail and arrow-shaped tip.
        tail=[]
        for j in range(33):
            t=j/32
            tail.append((150+69*math.sin(t*1.57)+5*t*math.sin(phase),
                         145+14*math.sin(t*4.4)-30*t**4+9*t*math.cos(phase-3*t)))
        for extra,color in [(4,ink),(0,glow(0))]:
            for j in range(32):
                line(tail[j:j+2],color,round((16-j*.4)*scale)+extra)
        x,y=tail[-1]
        poly([(x,y+5),(x-10,y-6),(x-4,y-4),(x+3,y-23),(x+11,y-3)],glow(.12))
        poly([(x,y),(x-3,y-7),(x+3,y-15),(x+4,y-5)],'#fff4ce',None)
        # Tucked rear legs and talons.
        poly([(146,147),(157,163),(150,177),(134,179),(134,173),(143,168),(132,153)], '#6e63b9')
        for x in (134,140,146): line([(x,175),(x-2,181)], '#fff1c9')
        # Body and raised neck.
        poly([(77,118),(87,107),(100,121),(118,123),(139,125),(159,136),(158,150),(145,161),(116,161),(98,150),(86,138)], '#8780e8')
        poly([(82,127),(96,135),(107,148),(126,153),(148,149),(141,160),(116,160),(98,149)], '#e5cfad')
        for x in range(106,146,8): line([(x,151),(x-2,157)], '#a88f9b',1)
        # Rainbow scales across the back, echoing the shell greeting.
        for i in range(9):
            c=tuple(round(v*255) for v in colorsys.hsv_to_rgb(hue+i/10,.75,.98))
            x=95+i*6
            poly([(x,126),(x+2,117),(x+8,128)],c)
        # Near wing: shoulder, wrist, three long fingers, scalloped trailing edge.
        tip_y=68+flap*31
        wrist=(146,tip_y-12)
        outer=(165,tip_y+40)
        inner=(146,121+flap*22)
        poly([(119,138),(124,104),wrist,(184,tip_y),(171,tip_y+19),
              outer,(155,tip_y+35),inner,(135,116+flap*12)], glow(0))
        poly([(124,106),(146,tip_y-12),(184,tip_y),(153,tip_y+7)], glow(.1))
        line([(119,138),(124,104),(146,tip_y-12),(184,tip_y)], '#eee0ff',3)
        line([wrist,outer], ink)
        line([wrist,inner], '#65539c')
        # Small front arm with ivory claws.
        poly([(98,138),(104,150),(96,160),(84,157),(85,152),(94,152),(92,141)], '#8a79d6')
        for x in (85,90,95): line([(x,156),(x-2,161)], '#fff1c9')
        # Horned head faces left, with a friendly bright eye and tooth.
        poly([(88,109),(90,91),(79,100),(69,98),(57,87),(59,106),(49,115),(48,128),(61,135),(82,129),(95,119)], '#a690ef')
        poly([(59,105),(53,87),(65,98)], '#fff1c9')
        poly([(81,101),(94,86),(89,109)], '#fff1c9')
        poly([(49,119),(68,119),(73,127),(61,134),(47,128)], '#b9a4fa')
        ellipse((63,106,74,117),'#f8f4ff')
        ellipse((64,108,68,115),ink)
        ellipse((51,120,54,123),ink)
        line([(48,128),(63,129),(69,125)],ink,1)
        poly([(60,129),(64,129),(62,133)], '#fff1c9',None)
        # A brief blue flame breath; the loop rests between breaths.
        fire=max(0, math.cos(phase)) ** 2
        if fire>.08:
            for j in range(8):
                t=(frame/24+j/8)%1
                x=46-42*t*fire
                y=128+math.sin(j*13+phase*3)*18*t
                ellipse((x-1,y-1,x+1,y+1),'#7bfaff')
            for radius,color in [(17,'#3656ff'),(12,'#00caff'),(6,'#ebffff')]:
                edges=[]
                for sign in (-1,1):
                    edge=[]
                    for j in range(22):
                        t=j/21
                        width=radius*fire*math.sin(t*math.pi)**.7*(.5+t)
                        ripple=math.sin(t*13-phase*5+sign)*width*.28
                        edge.append((49-t*(20+radius)*fire+4*math.sin(t*7+phase*4)*t,128+sign*(1+width)+ripple))
                    edges.extend(edge if sign<0 else edge[::-1])
                poly(edges,color,None)
        frames.append(im.resize((512,512),Image.Resampling.NEAREST))
    output.mkdir(parents=True,exist_ok=True)
    duration=round(1000/(12+min(12,recent/10))/10)*10
    frames[0].save(output/'dragon.png')
    # Explicit transparent palette index prevents trails in GitHub's GIF renderer.
    indexed=[]
    for im in frames:
        p=im.convert('RGB').quantize(colors=255)
        p.paste(255,mask=im.getchannel('A').point(lambda a:255 if a==0 else 0))
        p.info['transparency']=255
        indexed.append(p)
    indexed[0].save(output/'dragon.gif',save_all=True,append_images=indexed[1:],duration=duration,loop=0,disposal=2,transparency=255,optimize=False)
    print(f'Dragon: {total} lifetime contributions, {recent} this week; {duration} ms/frame')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('snapshot',type=Path)
    parser.add_argument('--output-dir',type=Path,default=Path('dragon'))
    args=parser.parse_args()
    render(json.loads(args.snapshot.read_text()),args.output_dir)
