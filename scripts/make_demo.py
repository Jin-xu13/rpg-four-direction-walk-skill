#!/usr/bin/env python3
"""Original, intentionally schematic four-way walk smoke test."""
import argparse,json,pathlib
from PIL import Image,ImageDraw

def run(out):
    out.mkdir(parents=True,exist_ok=True); size=(96,96); anchor=[48,78]
    m=dict(canvas=list(size),anchor=anchor,period_ms=800,tolerance_px=0.5,
           reference=dict(source="Original geometric motion study",rights="Original / MIT",fps=10,
             keyframes=[dict(time_s=i*.2,event=e) for i,e in enumerate(("left support","passing","right support","passing","cycle return"))]),directions={})
    vectors=dict(front=(0,1),left=(-1,0),right=(1,0),back=(0,-1))
    preview=[]
    for direction,(vx,vy) in vectors.items():
        seq=[]
        # Phase positions move linearly relative to projected world displacement.
        for i in range(8):
            phase=i%4; support="left" if i<4 else "right"
            stance=4-2*phase
            swing=-4+2*phase
            displacement={"left":stance if support=="left" else swing,"right":stance if support=="right" else swing}
            feet={}
            for name,side in (("left",-1),("right",1)):
                dx=side*5 if vx==0 else 0
                dy=side*2 if vx else 0
                v=displacement[name]
                feet[name]=[48+dx+vx*v,78+dy+vy*v]
            legs=Image.new("RGBA",size); ld=ImageDraw.Draw(legs)
            for name,side in (("right",1),("left",-1)):
                x,y=feet[name]; hip=(48+side*3,56); knee=((x+hip[0])//2,(y+hip[1])//2)
                ld.line([hip,knee,(x,y-2)],fill=(44,62,94,255),width=5)
                ld.ellipse([x-3,y-4,x+3,y],fill=(36,37,47,255))
            body=Image.new("RGBA",size); d=ImageDraw.Draw(body)
            d.rounded_rectangle([38,34,58,58],5,fill=(55,151,156,255),outline=(25,52,57,255),width=2)
            d.ellipse([36,13,60,37],fill=(245,202,158,255),outline=(42,50,66,255),width=2)
            if direction=="back": d.arc([36,12,60,35],180,360,fill=(73,57,55,255),width=4)
            elif vx: d.ellipse([48+vx*6,25,49+vx*6,27],fill=(24,35,48,255))
            else:
                d.ellipse([41,24,43,26],fill=(24,35,48,255)); d.ellipse([53,24,55,26],fill=(24,35,48,255))
            for j,side in enumerate((-1,1)):
                sway=(stance if (j==0)==(support=="right") else -stance)
                d.line([(48+side*10,39),(48+side*14+vx*sway,54+vy*sway)],fill=(42,108,113,255),width=4)
            comp=Image.alpha_composite(legs,body)
            paths=[f"{direction}_{i}_{part}.png" for part in ("legs","body","composite")]
            for im,p in zip((legs,body,comp),paths): im.save(out/p)
            seq.append(dict(time_ms=i*100,image=paths[2],layers=paths[:2],world=[vx*i*2,vy*i*2],feet=feet,support=support))
        end=seq[0].copy(); end.update(time_ms=800,world=[vx*16,vy*16])
        m["directions"][direction]=dict(frames=seq,terminal=end)
    for i in range(8):
        page=Image.new("RGB",(420,150),(242,246,248)); d=ImageDraw.Draw(page)
        for j,direction in enumerate(vectors):
            f=m["directions"][direction]["frames"][i]
            im=Image.open(out/f["image"]); page.paste(im,(7+j*104,14),im)
            d.text((13+j*104,113),direction,fill=(25,45,60))
        d.text((10,133),"Original schematic | phase "+str(i+1)+"/8 | not runtime footage",fill=(25,45,60))
        preview.append(page)
    preview[0].save(out/"preview.gif",save_all=True,append_images=preview[1:],duration=100,loop=0)
    (out/"manifest.json").write_text(json.dumps(m,indent=2)+"\n",encoding="utf-8")
    print("Generated demo:",out)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=pathlib.Path,required=True);a=p.parse_args();run(a.out)
