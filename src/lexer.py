# Jovryn v0.1 - Lexer
# No middlemen. Direct to CPU later.
KEYWORDS = {"fn","let","if","else","while","return","true","false","int","bool","string","void"}
class Tok:
    def __init__(self, kind, val, line=0):
        self.kind=kind; self.val=val; self.line=line
    def __repr__(self): return f"Tok({self.kind},{self.val!r})"
def lex(src):
    toks=[]; i=0; line=1; n=len(src)
    while i<n:
        c=src[i]
        if c in " \t\r": i+=1; continue
        if c=="\n": line+=1; i+=1; continue
        if src.startswith("//", i):
            while i<n and src[i]!="\n": i+=1
            continue
        if c.isdigit():
            j=i
            while j<n and src[j].isdigit(): j+=1
            toks.append(Tok("INT", int(src[i:j]), line)); i=j; continue
        if c=='"':
            j=i+1; out=""
            while j<n and src[j]!='"':
                if src[j]=="\\":
                    nxt=src[j+1] if j+1<n else ""
                    mp={"n":"\n","t":"\t","\\":"\\",'"':'"'}
                    out+=mp.get(nxt, nxt); j+=2
                else:
                    out+=src[j]; j+=1
            j+=1
            toks.append(Tok("STR", out, line)); i=j; continue
        if c.isalpha() or c=="_":
            j=i
            while j<n and (src[j].isalnum() or src[j]=="_"): j+=1
            w=src[i:j]
            toks.append(Tok("KW" if w in KEYWORDS else "IDENT", w, line)); i=j; continue
        two=src[i:i+2]
        if two in ["==","!=","<=",">=","&&","||","->"]:
            toks.append(Tok("OP", two, line)); i+=2; continue
        if c in "+-*/%<>=!(){}[],;:":
            toks.append(Tok("OP", c, line)); i+=1; continue
        raise Exception(f"lex: bad char {c!r} line {line}")
    toks.append(Tok("EOF","",line))
    return toks
