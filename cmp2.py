import subprocess,re,h11run
def go(b):
    open("cur.bin","wb").write(b)
    return subprocess.run(["./hd","cur.bin"],capture_output=True,text=True).stdout.strip()
nxt=b"GET /next HTTP/1.1\r\nHost: x\r\n\r\n"
V=[]
def add(name,hdrs,body=b"hello",pre=b"POST / HTTP/1.1\r\nHost: x\r\n",eol=b"\r\n"):
    V.append((name,pre+hdrs+eol+eol if False else pre+hdrs+b"\r\n"+body+nxt))
ch=b"5\r\nhello\r\n0\r\n\r\n"
for h in [b"Content-Length : 5",b"Content-Length\t: 5",b" Content-Length: 5",b"Content-Length: +5",b"Content-Length: 05",b"Content-Length: 5 ",b"Content-Length: 0x5",b"Content-Length: 5,5",b"Content-Length: 5, 6",b"Content-Length: -1",b"Content-Length: 5\r\nContent-Length: 5",b"Content-Length: 5\r\nContent-Length: 6",b"Content-Length: 1_0",b"Content-Length: 5\r\n continued"]:
    add("CL:"+h.decode().replace("\r\n","|"),h)
for h in [b"Transfer-Encoding : chunked",b"Transfer-Encoding\t: chunked",b"Transfer-Encoding: chunked ",b"Transfer-Encoding: Chunked",b"Transfer-Encoding: xchunked",b"Transfer-Encoding: chunked, identity",b"Transfer-Encoding: identity, chunked",b"Transfer-Encoding: gzip, chunked",b"Transfer-Encoding:\tchunked",b"Transfer-Encoding: \x0bchunked",b"Transfer-Encoding: chunked\r\nContent-Length: 5",b"Transfer-Encoding: chunked\r\nTransfer-Encoding: chunked",b"Transfer-Encoding: chunked\r\nTransfer-Encoding: identity",b"Transfer-Encoding: identity",b"Transfer-Encoding: chunked\r\n x"]:
    V.append(("TE:"+h.decode().replace("\r\n","|"),b"POST / HTTP/1.1\r\nHost: x\r\n"+h+b"\r\n\r\n"+ch+nxt))
for n,b in [("bareLF-lines",b"POST / HTTP/1.1\nHost: x\nContent-Length: 5\n\nhello"+nxt),("bareCR-in-hdr",b"POST / HTTP/1.1\r\nHost: x\rContent-Length: 5\r\n\r\nhello"+nxt),("NUL-in-val",b"GET / HTTP/1.1\r\nHost: x\r\nA: b\x00c\r\n\r\n"+nxt),("CTL-in-name",b"GET / HTTP/1.1\r\nHost: x\r\nA\x01: b\r\n\r\n"+nxt),("HTTP1.0+TE",b"POST / HTTP/1.0\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n"+ch+nxt),("chunk-ext-bareLF",b"POST / HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n5\nhello\r\n0\r\n\r\n"+nxt),("chunk-size-0x",b"POST / HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n0x5\r\nhello\r\n0\r\n\r\n"+nxt),("chunk-size-+",b"POST / HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n+5\r\nhello\r\n0\r\n\r\n"+nxt),("chunk-size-ws",b"POST / HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n5 \r\nhello\r\n0\r\n\r\n"+nxt),("chunk-no-crlf-after",b"POST / HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n5\r\nhelloXX0\r\n\r\n"+nxt),("chunk-huge",b"POST / HTTP/1.1\r\nHost: x\r\nTransfer-Encoding: chunked\r\n\r\n10000000000000005\r\nhello\r\n0\r\n\r\n"+nxt),("no-host-1.1",b"GET / HTTP/1.1\r\n\r\n"+nxt),("dup-host",b"GET / HTTP/1.1\r\nHost: a\r\nHost: b\r\n\r\n"+nxt),("target-space",b"GET /a b HTTP/1.1\r\nHost: x\r\n\r\n"+nxt),("lowercase-method",b"get / HTTP/1.1\r\nHost: x\r\n\r\n"+nxt),("GET+CL5",b"GET / HTTP/1.1\r\nHost: x\r\nContent-Length: 5\r\n\r\nhello"+nxt),("obsfold-hdr",b"GET / HTTP/1.1\r\nHost: x\r\nA: b\r\n c\r\n\r\n"+nxt),("obsfold-first",b"GET / HTTP/1.1\r\n Host: x\r\nA: b\r\n\r\n"+nxt),("2sp-reqline",b"GET  / HTTP/1.1\r\nHost: x\r\n\r\n"+nxt),("trail-sp-reqline",b"GET / HTTP/1.1 \r\nHost: x\r\n\r\n"+nxt),("leading-crlf",b"\r\nGET / HTTP/1.1\r\nHost: x\r\n\r\n"+nxt)]:
    V.append((n,b))
for n,b in V:
    print("%-48s go: %-60s h11: %s"%(n,go(b)[:60],h11run.run(b)))
