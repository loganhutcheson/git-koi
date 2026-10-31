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
    frames = []
    for frame in range(48):
        phase = math.tau * frame / 48
        bob = 3 * math.sin(phase)
        im = Image.new('RGBA', (256, 256))
        d = ImageDraw.Draw(im)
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
        poly([(151,139),(177,145),(198,140),(212,128),(214,115),(220,127),(216,145),(201,157),(177,160),(151,153)], '#4bbbbb')
        poly([(213,124),(207,111),(222,99),(227,120),(218,116)], '#8c79ef')
        # Tucked rear legs and talons.
        poly([(146,147),(157,163),(150,177),(134,179),(134,173),(143,168),(132,153)], '#6e63b9')
        for x in (134,140,146): line([(x,175),(x-2,181)], '#fff1c9')
        # Body and raised neck.
        poly([(77,118),(87,107),(100,121),(118,123),(139,125),(159,136),(158,150),(145,161),(116,161),(98,150),(86,138)], '#8780e8')
        poly([(82,127),(96,135),(107,148),(126,153),(148,149),(141,160),(116,160),(98,149)], '#e5cfad')
        for x in range(106,146,8): line([(x,151),(x-2,157)], '#a88f9b',1)
        # Rainbow scales across the back, echoing the shell greeting.
        for i in range(9):
            c=tuple(round(v*255) for v in colorsys.hsv_to_rgb(i/10,.55,.98))
            x=95+i*6
            poly([(x,126),(x+2,117),(x+8,128)],c)
        # Near wing: shoulder, wrist, three long fingers, scalloped trailing edge.
        tip_y=65+flap*40
        poly([(119,138),(124,104),(146,tip_y-12),(184,tip_y),(169,tip_y+23),(162,tip_y+43),(148,tip_y+34),(144,tip_y+58),(132,tip_y+48)], '#9983ea')
        poly([(124,106),(146,tip_y-12),(184,tip_y),(153,tip_y+7)], '#c2a6ff')
        line([(119,138),(124,104),(146,tip_y-12),(184,tip_y)], '#eee0ff',3)
        line([(146,tip_y-12),(148,tip_y+34)], '#65539c')
        line([(146,tip_y-12),(144,tip_y+58)], '#65539c')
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
        fire=max(0, math.sin(phase)) ** 3
        if fire>.08:
            reach=8+28*fire
            poly([(47,126),(38,120),(47-reach,117),(33,126),(44-reach,130),(39,134),(48,129)],'#7986ee',None)
            poly([(47,127),(36,124),(48-reach,125),(38,130),(47,129)],'#58cfff',None)
            line([(46,127),(35,127)],'#e8faff',2)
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
