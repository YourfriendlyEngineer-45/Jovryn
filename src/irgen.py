# IRGen core - split small
# IR: 20 ops, no LLVM
class IRGen:
    def __init__(self):
        self.funcs=[]; self.str_literals=[]; self.str_map={}
    def intern_str(self, s):
        if s not in self.str_map:
            self.str_map[s]=len(self.str_literals); self.str_literals.append(s)
        return self.str_map[s]
    def gen_program(self, prog):
        from src.irgen_fn import FnGen
        for fn in prog["fns"]:
            g=FnGen(self, fn); g.run(); self.funcs.append(g.out())
        return {"funcs":self.funcs,"str_literals":self.str_literals}
