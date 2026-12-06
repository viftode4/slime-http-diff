import sys,h11
def run(b):
    c=h11.Connection(h11.SERVER)
    c.receive_data(b)
    meth=tgt=None; body=0
    try:
        while True:
            ev=c.next_event()
            if ev is h11.NEED_DATA or ev is h11.PAUSED: return ("INCOMPLETE" if ev is h11.NEED_DATA else "OK", meth,tgt,body,len(c.trailing_data[0]))
            if isinstance(ev,h11.Request): meth=ev.method.decode("latin1"); tgt=ev.target.decode("latin1")
            elif isinstance(ev,h11.Data): body+=len(ev.data)
            elif isinstance(ev,h11.EndOfMessage): return ("OK",meth,tgt,body,len(c.trailing_data[0]))
    except h11.ProtocolError as e: return ("ERR",str(e)[:50])
