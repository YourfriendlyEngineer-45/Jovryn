# IRGen expr - split small
def gen_expr(g, e):
    k=e["kind"]
    if k=="int": t=g.new_temp(); g.emit("const",t,e["val"]); return t
    if k=="bool": t=g.new_temp(); g.emit("const",t,1 if e["val"] else 0); return t
    if k=="str": idx=g.parent.intern_str(e["val"]); t=g.new_temp(); g.emit("alloc_str",t,idx); return t
    if k=="var": return g.new_var(e["name"])
    if k=="index":
        base=g.new_var(e["base"]); idx=gen_expr(g, e["idx"]); t=g.new_temp(); g.emit("str_get",t,base,idx); return t
    if k=="un":
        v=gen_expr(g, e["e"]); t=g.new_temp()
        g.emit("neg" if e["op"]=="-" else "not", t, v); return t
    if k=="bin":
        if e["op"] in ("&&","||"):
            l=gen_expr(g, e["l"]); r=gen_expr(g, e["r"]); t=g.new_temp(); g.emit("and" if e["op"]=="&&" else "or", t, l, r); return t
        l=gen_expr(g, e["l"]); r=gen_expr(g, e["r"]); t=g.new_temp()
        mp={"+":"add","-":"sub","*":"mul","/":"div","%":"mod","==":"eq","!=":"ne","<":"lt",">":"gt","<=":"le",">=":"ge"}
        g.emit(mp[e["op"]],t,l,r); return t
    if k=="call":
        args=[gen_expr(g, a) for a in e["args"]]; t=g.new_temp(); g.emit("call",t,e["name"],args); return t
    raise Exception(f"IR gen: {e}")
