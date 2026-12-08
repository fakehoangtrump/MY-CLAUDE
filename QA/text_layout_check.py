import json,sys,math
RULES={
"9:16":{"canvas":(1080,1920),"safe":(64,260,880,1540),"min":{"head":96,"body":44},"lines":{"head":2,"body":3},"gap":48},
"16:9":{"canvas":(1920,1080),"safe":(96,72,1824,1008),"min":{"head":72,"body":36},"lines":{"head":2,"body":2},"gap":40},
"1:1":{"canvas":(1080,1080),"safe":(72,72,1008,1008),"min":{"head":80,"body":40},"lines":{"head":2,"body":3},"gap":40},
}
def lum(h):
    h=h.lstrip("#"); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def contrast(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
def overlap(a,b): return not(a["x"]+a["w"]+0<=b["x"] or b["x"]+b["w"]<=a["x"] or a["y"]+a["h"]<=b["y"] or b["y"]+b["h"]<=a["y"])
def gap(a,b):
    dx=max(b["x"]-(a["x"]+a["w"]),a["x"]-(b["x"]+b["w"]),0); dy=max(b["y"]-(a["y"]+a["h"]),a["y"]-(b["y"]+b["h"]),0)
    return math.hypot(dx,dy)
d=json.load(open(sys.argv[1]));r=RULES[d["format"]];sx0,sy0,sx1,sy1=r["safe"];bad=0
for t in d["texts"]:
    role=t.get("role","body");errs=[]
    if t["x"]<sx0 or t["y"]<sy0 or t["x"]+t["w"]>sx1 or t["y"]+t["h"]>sy1: errs.append("ngoài vùng an toàn")
    if t["font"]<r["min"][role]: errs.append(f"cỡ chữ {t['font']} < {r['min'][role]}")
    cpl=max(1,t["w"]//int(t["font"]*0.5)); lines=math.ceil(len(t["text"])/cpl)
    if lines>r["lines"][role]: errs.append(f"{lines} dòng > {r['lines'][role]}")
    c=contrast(t["fg"],t["bg"])
    if c<4.5: errs.append(f"tương phản {c:.2f} < 4.5")
    for o in d["texts"]:
        if o is t or o["id"]<t["id"]: continue
        if t["start_ms"]<o["end_ms"] and o["start_ms"]<t["end_ms"] and overlap(t,o):
            errs.append(f"đè lên {o['id']}")
        elif t["start_ms"]<o["end_ms"] and o["start_ms"]<t["end_ms"] and gap(t,o)<r["gap"]:
            errs.append(f"cách {o['id']} dưới {r['gap']}px")
    print(("PASS " if not errs else "FAIL ")+t["id"]+(": "+"; ".join(errs) if errs else ""))
    bad+=bool(errs)
sys.exit(1 if bad else 0)
