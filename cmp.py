import sys,subprocess,collections,re,gen,h11run
def go(b):
    open("cur.bin","wb").write(b)
    p=subprocess.run(["./hd","cur.bin"],capture_output=True,text=True)
    o=p.stdout.strip()
    if o.startswith("ERR"): return ("ERR",o[4:60])
    m=re.match(r"OK (\S*) (\S*) body=(\d+) rest=(\d+)(.*)",o)
    if not m: return ("WEIRD",o,p.stderr[-200:])
    if m.group(5).strip(): return ("BODYERR",)
    return ("OK",m.group(1),m.group(2),int(m.group(3)),int(m.group(4)))
cls=collections.Counter(); ex={}
for s in range(int(sys.argv[1]),int(sys.argv[2])):
    b=gen.build(s); g=go(b); h=h11run.run(b)
    if g[0]=="WEIRD": print("WEIRD",s,g)
    if g[0]=="OK" and h[0]=="OK":
        k=("both-ok", g[3]!=h[3] and "bodylen" or "", g[4]!=h[4] and "rest" or "", g[1]!=h[1] and "meth" or "", g[2]!=h[2] and "tgt" or "")
        if k[1:]==("","","",""): continue
    else:
        k=(g[0],h[0]) if g[0]!=h[0] else None
        if k is None: continue
        if h[0]=="INCOMPLETE" and g[0]=="OK" : pass
    cls[k]+=1; ex.setdefault(k,[]).append(s)
for k,n in cls.most_common():
    s=ex[k][0]; print(n,k,ex[k][:6]); print("   ",gen.build(s)[:220])
