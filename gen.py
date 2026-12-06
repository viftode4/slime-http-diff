import random
def build(seed):
    r=random.Random(seed)
    meth=r.choice([b"GET",b"POST",b"PUT",b"get",b"G ET"] if r.random()<.1 else [b"GET",b"POST",b"PUT"])
    tgt=r.choice([b"/",b"/a?b=c",b"*",b"http://x/y",b"/a b",b"/\x00",b"/%zz",b"//"])
    ver=r.choice([b"HTTP/1.1"]*8+[b"HTTP/1.0",b"HTTP/1.2",b"HTTP/1.11",b"http/1.1",b"HTTP/1."])
    eol=r.choice([b"\r\n"]*8+[b"\n",b"\r"])
    line=meth+r.choice([b" "]*8+[b"  ",b"\t"])+tgt+b" "+ver+eol
    hs=[b"Host: x"]
    body=bytes(r.randint(0,12))
    n=len(body)
    def cl():
        return r.choice([str(n),str(n),"+%d"%n,"0%d"%n,"%d "%n," %d"%n,"0x%x"%n,"%d,%d"%(n,n),"%d, %d"%(n,n+1),str(n+3),"-1","1_0","%d\t"%n]).encode()
    t=r.random()
    if t<.5: hs.append(r.choice([b"Content-Length",b"Content-Length ",b"content-length",b"Content-Length\t",b"Content_Length",b" Content-Length"])+r.choice([b": ",b":",b" : ",b":\t"])+cl())
    if t<.15: hs.append(b"Content-Length: "+cl())
    if r.random()<.3: hs.append(r.choice([b"Transfer-Encoding: chunked",b"Transfer-Encoding: chunked ",b"Transfer-Encoding : chunked",b"Transfer-Encoding: Chunked",b"Transfer-Encoding: xchunked",b"Transfer-Encoding: chunked, identity",b"Transfer-Encoding: identity, chunked",b"Transfer-Encoding: gzip, chunked",b"Transfer-Encoding:\tchunked",b"Transfer-Encoding: chunked\r\n Transfer-Encoding: x",b"Transfer-Encoding: \x0bchunked",b"X: y\r\n Transfer-Encoding: chunked"]))
    if r.random()<.1: hs.append(r.choice([b"Connection: close",b"Expect: 100-continue",b"Host: y",b"A\r\n continued: v",b"Bad Header: v",b"A: v\x00w",b"A: v\x80",b"\x01: v"]))
    if r.random()<.1: hs=[h for h in hs if not h.startswith(b"Host")]
    head=line+eol.join(hs)+eol+eol
    if r.random()<.5:
        # chunked body
        ch=r.choice([b"%x\r\n"%n+body+b"\r\n0\r\n\r\n",b"%X;ext=1\r\n"%n+body+b"\r\n0\r\n\r\n",b"%x\n"%n+body+b"\n0\n\n",b"0x%x\r\n"%n+body+b"\r\n0\r\n\r\n",b"%x\r\n"%n+body+b"0\r\n\r\n",b"+%x\r\n"%n+body+b"\r\n0\r\n\r\n",b"%x \r\n"%n+body+b"\r\n0\r\n\r\n",b"0\r\n\r\nGET /smug HTTP/1.1\r\nHost: x\r\n\r\n",b"0\r\nX: y\r\n\r\n"])
        body=ch
    return head+body+r.choice([b"",b"",b"GET /next HTTP/1.1\r\nHost: x\r\n\r\n"])
