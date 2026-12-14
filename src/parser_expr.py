# Parser expr - split small
# or/and/eq/cmp/add/mul/unary/primary
def parse_expr(p): return parse_or(p)
def parse_or(p):
    l=parse_and(p)
    while p.peek().val=="||":
        p.next(); r=parse_and(p); l={"kind":"bin","op":"||","l":l,"r":r}
    return l
def parse_and(p):
    l=parse_eq(p)
    while p.peek().val=="&&":
        p.next(); r=parse_eq(p); l={"kind":"bin","op":"&&","l":l,"r":r}
    return l
def parse_eq(p):
    l=parse_cmp(p)
    while p.peek().val in ("==","!="):
        op=p.next().val; r=parse_cmp(p); l={"kind":"bin","op":op,"l":l,"r":r}
    return l
def parse_cmp(p):
    l=parse_add(p)
    while p.peek().val in ("<",">","<=",">="):
        op=p.next().val; r=parse_add(p); l={"kind":"bin","op":op,"l":l,"r":r}
    return l
def parse_add(p):
    l=parse_mul(p)
    while p.peek().val in ("+","-"):
        op=p.next().val; r=parse_mul(p); l={"kind":"bin","op":op,"l":l,"r":r}
    return l
def parse_mul(p):
    l=parse_unary(p)
    while p.peek().val in ("*","/","%"):
        op=p.next().val; r=parse_unary(p); l={"kind":"bin","op":op,"l":l,"r":r}
    return l
def parse_unary(p):
    if p.peek().val in ("-","!"):
        op=p.next().val; e=parse_unary(p); return {"kind":"un","op":op,"e":e}
    return parse_primary(p)
def parse_primary(p):
    t=p.next()
    if t.kind=="INT": return {"kind":"int","val":t.val}
    if t.kind=="STR": return {"kind":"str","val":t.val}
    if t.kind=="KW" and t.val in ("true","false"): return {"kind":"bool","val":t.val=="true"}
    if t.kind=="IDENT":
        if p.peek().val=="(":
            p.next(); args=[]
            if not (p.peek().val==")"):
                while True:
                    args.append(parse_expr(p))
                    if p.match("OP",","): continue
                    break
            p.expect("OP",")"); return {"kind":"call","name":t.val,"args":args}
        if p.peek().val=="[":
            p.next(); idx=parse_expr(p); p.expect("OP","]")
            return {"kind":"index","base":t.val,"idx":idx}
        return {"kind":"var","name":t.val}
    if t.val=="(":
        e=parse_expr(p); p.expect("OP",")"); return e
    raise Exception(f"parse primary: {t}")
