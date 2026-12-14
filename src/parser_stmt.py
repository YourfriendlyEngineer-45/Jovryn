# Parser stmt - split small
from src.parser_expr import parse_expr
def parse_fn(p):
    p.expect("KW","fn"); name=p.expect("IDENT").val; p.expect("OP","(")
    params=[]
    if not (p.peek().kind=="OP" and p.peek().val==")"):
        while True:
            pn=p.expect("IDENT").val; p.expect("OP",":"); pt=p.expect("KW").val
            params.append((pn,pt))
            if p.match("OP",","): continue
            break
    p.expect("OP",")"); ret="void"
    if p.match("OP","->"): ret=p.expect("KW").val
    body=parse_block(p); return {"name":name,"params":params,"ret":ret,"body":body}
def parse_block(p):
    p.expect("OP","{"); stmts=[]
    while not (p.peek().kind=="OP" and p.peek().val=="}"):
        stmts.append(parse_stmt(p))
    p.expect("OP","}"); return stmts
def parse_stmt(p):
    t=p.peek()
    if t.kind=="KW" and t.val=="let":
        p.next(); name=p.expect("IDENT").val; typ=None
        if p.match("OP",":"): typ=p.expect("KW").val
        p.expect("OP","="); e=parse_expr(p); p.expect("OP",";")
        return {"kind":"let","name":name,"typ":typ,"expr":e}
    if t.kind=="KW" and t.val=="if":
        p.next(); p.expect("OP","("); cond=parse_expr(p); p.expect("OP",")")
        then=parse_block(p); els=None
        if p.match("KW","else"): els=parse_block(p)
        return {"kind":"if","cond":cond,"then":then,"else":els}
    if t.kind=="KW" and t.val=="while":
        p.next(); p.expect("OP","("); cond=parse_expr(p); p.expect("OP",")")
        body=parse_block(p); return {"kind":"while","cond":cond,"body":body}
    if t.kind=="KW" and t.val=="return":
        p.next(); e=None
        if not (p.peek().kind=="OP" and p.peek().val==";"): e=parse_expr(p)
        p.expect("OP",";"); return {"kind":"return","expr":e}
    if t.kind=="IDENT" and p.pos+1<len(p.toks) and p.toks[p.pos+1].val=="=":
        name=p.next().val; p.expect("OP","="); e=parse_expr(p); p.expect("OP",";")
        return {"kind":"assign","name":name,"expr":e}
    e=parse_expr(p); p.expect("OP",";"); return {"kind":"expr","expr":e}
