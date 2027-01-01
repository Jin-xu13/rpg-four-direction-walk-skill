#!/usr/bin/env python3
"""Check annotated timing, foot plant, layered sprite integrity, and cycle endpoints."""
import argparse, json, math, pathlib, sys
from PIL import Image, ImageChops

def check(path):
    root=path.parent
    m=json.loads(path.read_text(encoding="utf-8"))
    issues=[]; stats={}
    def require(ok,msg):
        if not ok: issues.append(msg)
    size=tuple(m["canvas"]); anchor=m["anchor"]; period=m["period_ms"]; tol=m["tolerance_px"]
    require(len(size)==2 and min(size)>0, "invalid canvas")
    require(0<=anchor[0]<size[0] and 0<=anchor[1]<size[1], "invalid anchor")
    require(period>0 and tol>=0, "invalid period/tolerance")
    ref=m["reference"]
    require(all(ref.get(k) for k in ("source","rights","fps","keyframes")), "missing reference provenance")
    times=[k["time_s"] for k in ref["keyframes"]]
    require(len(times)>=5 and all(a<b for a,b in zip(times,times[1:])), "reference keyframes not ordered or incomplete")
    required={"front","left","right","back"}
    require(set(m["directions"])==required,"four directions required")
    def open_image(name):
        p=root/name
        with Image.open(p) as im:
            if im.mode!="RGBA" or im.size!=size: raise ValueError(f"{name}: requires RGBA {size}")
            return im.copy()
    def differences(a,b):
        return sum(x!=y for x,y in zip(a.getdata(),b.getdata()))
    for direction,data in m["directions"].items():
        frames=data["frames"]; end=data["terminal"]; seq=frames+[end]
        require(len(frames)>=4 and frames[0]["time_ms"]==0,f"{direction}: missing loop start")
        times=[f["time_ms"] for f in seq]
        require(times[-1]==period and all(a<b for a,b in zip(times,times[1:])),f"{direction}: invalid timeline")
        errors=[]; maxdiff=0
        for f in seq:
            im=open_image(f["image"])
            require(im.getchannel("A").getextrema()==(0,255),f"{direction}: requires opaque art and transparent background")
            require(bool(f["layers"]),f"{direction}: missing layers")
            composite=Image.new("RGBA",size)
            for name in f["layers"]: composite=Image.alpha_composite(composite,open_image(name))
            diff=differences(im,composite); maxdiff=max(maxdiff,diff)
            require(diff==0,f"{direction} {f['time_ms']}ms strict RGBA mismatch {diff}px")
            require(f["support"] in ("left","right") and set(f["feet"])=={"left","right"},f"{direction}: support annotations")
        require(differences(open_image(frames[0]["image"]),open_image(end["image"]))==0,f"{direction}: terminal image differs from start")
        require(frames[0]["feet"]==end["feet"] and frames[0]["support"]==end["support"],f"{direction}: terminal annotation differs")
        require(set(f["support"] for f in frames)=={"left","right"},f"{direction}: both feet must support")
        for a,b in zip(seq,seq[1:]):
            if a["support"]!=b["support"]: continue
            k=a["support"]
            p=[a["world"][i]+a["feet"][k][i]-anchor[i] for i in range(2)]
            q=[b["world"][i]+b["feet"][k][i]-anchor[i] for i in range(2)]
            d=math.dist(p,q); errors.append(d)
            require(d<=tol,f"{direction} {a['time_ms']}-{b['time_ms']}ms foot moved {d:.3f}px")
        require(len(errors)>=2,f"{direction}: insufficient same-support samples")
        stats[direction]={"frames":len(frames),"support_intervals_checked":len(errors),"max_planted_error_px":max(errors,default=None),"max_strict_rgba_difference_pixels":maxdiff}
    return {"technical_status":"FAIL" if issues else "PASS","issues":issues,"directions":stats,"visual_approval":"NOT_ASSESSED","actual_runtime":"NOT_ASSESSED","cross_app_rgba":"NOT_ASSESSED"}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("manifest",type=pathlib.Path); p.add_argument("--report",type=pathlib.Path)
    args=p.parse_args()
    try: result=check(args.manifest)
    except (ValueError,KeyError,IndexError,TypeError, OSError) as e: result={"technical_status":"FAIL","issues":[str(e)],"visual_approval":"NOT_ASSESSED","actual_runtime":"NOT_ASSESSED"}
    s=json.dumps(result,indent=2,ensure_ascii=False)
    if args.report: args.report.write_text(s+"\n",encoding="utf-8")
    print(s); return int(result["technical_status"]!="PASS")
if __name__=="__main__": sys.exit(main())
