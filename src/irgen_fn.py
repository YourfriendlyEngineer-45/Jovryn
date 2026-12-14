# IRGen fn - split small
class FnGen:
    def __init__(self, parent, fn):
        self.parent=parent; self.fn=fn; self.instrs=[]; self.tmp=0; self.lbl=0
        self.vars={}; self.var_order=[]
    def new_temp(self):
        self.tmp+=1; n=f"t{self.tmp}"
        if n not in self.vars: self.vars[n]=n; self.var_order.append(n)
        return n
    def new_var(self, name):
        if name not in self.vars: self.vars[name]=name; self.var_order.append(name)
        return name
    def new_label(self):
        self.lbl+=1; return f"L{self.lbl}"
    def emit(self, *a): self.instrs.append(a)
    def out(self):
        return {"name":self.fn["name"],"params":self.fn["params"],"ret":self.fn["ret"],"instrs":self.instrs,"vars":self.var_order}
    def run(self):
        for (pn,pt) in self.fn["params"]: self.new_var(pn)
        for s in self.fn["body"]: self.gen_stmt(s)
        if not self.instrs or self.instrs[-1][0]!="ret":
            if self.fn["ret"]=="int":
                t=self.new_temp(); self.emit("const",t,0); self.emit("ret",t)
            else: self.emit("ret",None)
    def gen_stmt(self, s):
        from src.irgen_expr import gen_expr
        k=s["kind"]
        if k=="let":
            v=gen_expr(self, s["expr"]); dst=self.new_var(s["name"]); self.emit("copy",dst,v)
        elif k=="assign":
            v=gen_expr(self, s["expr"]); dst=self.new_var(s["name"]); self.emit("copy",dst,v)
        elif k=="if":
            c=gen_expr(self, s["cond"]); lt=self.new_label(); lf=self.new_label(); le=self.new_label()
            self.emit("cjump",c,lt,lf); self.emit("label",lt)
            for st in s["then"]: self.gen_stmt(st)
            self.emit("jmp",le); self.emit("label",lf)
            if s["else"]:
                for st in s["else"]: self.gen_stmt(st)
            self.emit("label",le)
        elif k=="while":
            ls=self.new_label(); lb=self.new_label(); le=self.new_label()
            self.emit("label",ls); c=gen_expr(self, s["cond"]); self.emit("cjump",c,lb,le)
            self.emit("label",lb)
            for st in s["body"]: self.gen_stmt(st)
            self.emit("jmp",ls); self.emit("label",le)
        elif k=="return":
            if s["expr"] is None: self.emit("ret",None)
            else: v=gen_expr(self, s["expr"]); self.emit("ret",v)
        elif k=="expr": gen_expr(self, s["expr"])
