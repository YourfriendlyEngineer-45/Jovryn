# x86 codegen v0.5 FIXED - adds hw/mmap/file helpers
import struct
from src.codegen.x86_emit import Emitter
from src.codegen.x86_helpers_str import emit_str_helpers
from src.codegen.x86_helpers_int import emit_int_helpers, emit_gc_raw_helpers
from src.codegen.x86_helpers_hw import emit_hw_helpers
from src.codegen.x86_helpers_mmap import emit_mmap_helpers
from src.codegen.x86_helpers_file import emit_file_helpers_x86
from src.codegen.x86_codegen_ops import emit_ops
from src.codegen.x86_codegen_call import emit_call_control
def compile_ir_to_x86(ir):
    em=Emitter(); emit_str_helpers(em); emit_int_helpers(em); emit_gc_raw_helpers(em); emit_hw_helpers(em); emit_mmap_helpers(em); emit_file_helpers_x86(em)
    em.label("_start"); em.call_rel32("func_main"); em.emit(bytes([0x48,0x89,0xC7,0x48,0xC7,0xC0,0x3C,0x00,0x00,0x00])); em.syscall()
    for fn in ir["funcs"]:
        em.label(f"func_{fn['name']}"); slot={v:-(i+1)*8 for i,v in enumerate(fn["vars"])}
        em.emit(bytes([0x55,0x48,0x89,0xE5]))
        frame=((len(fn["vars"])*8+15)//16)*16
        if frame>0: em.emit(bytes([0x48,0x81,0xEC])+struct.pack("<I", frame))
        for idx,(pn,pt) in enumerate(fn["params"][:4]):
            if idx==0: em.emit(bytes([0x48,0x89,0xF8]))
            elif idx==1: em.emit(bytes([0x48,0x89,0xF0]))
            elif idx==2: em.emit(bytes([0x48,0x89,0xD0]))
            elif idx==3: em.emit(bytes([0x48,0x89,0xC8]))
            em.mov_mem_rbp_rax(slot[pn])
        for instr in fn["instrs"]:
            if emit_ops(em, fn, slot, instr): continue
            if emit_call_control(em, fn, slot, instr): continue
            raise Exception(f"x86: {instr}")
        em.mov_rax_imm64(0); em.emit(bytes([0x48,0x89,0xEC,0x5D])); em.ret()
    return em
