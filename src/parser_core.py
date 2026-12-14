# Parser core - split small, phone copy
# Holds Parser class shell, delegates to expr/stmt
from src.lexer import Tok
class Parser:
    def __init__(self, toks):
        self.toks=toks; self.pos=0
    def peek(self): return self.toks[self.pos]
    def next(self):
        t=self.toks[self.pos]; self.pos+=1; return t
    def expect(self, kind, val=None):
        t=self.next()
        if t.kind!=kind or (val is not None and t.val!=val):
            raise Exception(f"parse: expected {kind} {val}, got {t}")
        return t
    def match(self, kind, val=None):
        t=self.peek()
        if t.kind==kind and (val is None or t.val==val):
            self.pos+=1; return True
        return False
    def parse_program(self):
        from src.parser_stmt import parse_fn
        fns=[]
        while self.peek().kind!="EOF":
            fns.append(parse_fn(self))
        return {"fns":fns}
def parse(src):
    from src.lexer import lex
    return Parser(lex(src)).parse_program()
