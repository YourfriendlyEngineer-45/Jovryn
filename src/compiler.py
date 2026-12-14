# Compiler driver - split small, bash does the rest
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from src.lexer import lex
from src.parser_core import Parser
from src.irgen import IRGen
from src.codegen.x86_codegen import compile_ir_to_x86
from src.codegen.x86_elf import build_elf_x86
from src.codegen.aarch64_codegen import compile_ir_to_aarch64
from src.codegen.aarch64_elf import build_elf_aarch64
def compile_file(src_path, out_path, target="aarch64"):
    src=open(src_path).read(); prog=Parser(lex(src)).parse_program(); ir=IRGen().gen_program(prog)
    if target=="x86_64":
        em=compile_ir_to_x86(ir); elf=build_elf_x86(em, ir["str_literals"])
    else:
        em=compile_ir_to_aarch64(ir); elf=build_elf_aarch64(em, ir["str_literals"])
    open(out_path,"wb").write(elf); os.chmod(out_path, 0o755); return elf
if __name__=="__main__":
    import argparse; p=argparse.ArgumentParser(); p.add_argument("src"); p.add_argument("-o", required=True); p.add_argument("--target", default="aarch64"); a=p.parse_args()
    compile_file(a.src, a.o, a.target); print(f"built {a.o} target={a.target}")
