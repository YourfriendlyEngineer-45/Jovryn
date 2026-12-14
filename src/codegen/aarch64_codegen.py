# aarch64 codegen v0.5 FIXED - SP-based LDR/STR, no LDUR 9-bit overflow
from src.codegen.aarch64_emit import Emitter, movz, movk, add_reg, sub_reg, mul_reg, and_reg, orr_reg, cmp_reg, cset, ldr_imm, str_imm
from src.codegen.aarch64_helpers import emit_helpers
from src.codegen.aarch64_helpers_hw import emit_hw_helpers_a64
from src.codegen.aarch64_helpers_mmap import emit_mmap_helpers_a64
from src.codegen.aarch64_helpers_file import emit_file_helpers_a64
def compile_ir_to_aarch64(ir):
    em=Emitter(); emit_helpers(em); emit_hw_helpers_a64(em); emit_mmap_helpers_a64(em); emit_file_helpers_a64(em)
    em.label("_start"); em.bl("func_main"); em.emit32(movz(8,93,0)); em.emit32(0xD4000001)
    for fn in ir["funcs"]:
        em.label(f"func_{fn['name']}")
        frame=((len(fn["vars"])*8+15)//16)*16
        slot={v:frame-(i+1)*8 for i,v in enumerate(fn["vars"])}
        em.emit32(0xA9BF7BFD); em.emit32(0x910003FD)
        if frame>0: em.emit32(0xD1000000 | (frame<<10) | (31<<5) | 31)
        for idx,(pn,pt) in enumerate(fn["params"][:4]): em.emit32(str_imm(idx,31,slot[pn]//8))
        for instr in fn["instrs"]:
            op=instr[0]
            if op=="label": em.label(f"{fn['name']}_{instr[1]}")
            elif op=="const": _,dst,val=instr; em.mov_imm64(0,val); em.emit32(str_imm(0,31,slot[dst]//8))
            elif op=="copy": _,dst,src=instr; em.emit32(ldr_imm(0,31,slot[src]//8)); em.emit32(str_imm(0,31,slot[dst]//8))
            elif op in ("add","sub","mul","and","or"):
                _,dst,a,b=instr; em.emit32(ldr_imm(0,31,slot[a]//8)); em.emit32(ldr_imm(1,31,slot[b]//8))
                em.emit32(add_reg(0,0,1) if op=="add" else sub_reg(0,0,1) if op=="sub" else mul_reg(0,0,1) if op=="mul" else and_reg(0,0,1) if op=="and" else orr_reg(0,0,1))
                em.emit32(str_imm(0,31,slot[dst]//8))
            elif op in ("div","mod"):
                _,dst,a,b=instr; em.emit32(ldr_imm(0,31,slot[a]//8)); em.emit32(ldr_imm(1,31,slot[b]//8)); em.emit32(0x9AC00C00 | (1<<16) | (0<<5) | 0)
                if op=="mod":
                    em.emit32(ldr_imm(1,31,slot[a]//8)); em.emit32(ldr_imm(2,31,slot[b]//8)); em.emit32(mul_reg(2,0,2)); em.emit32(sub_reg(0,1,2))
                em.emit32(str_imm(0,31,slot[dst]//8))
            elif op in ("eq","ne","lt","gt","le","ge"):
                _,dst,a,b=instr; em.emit32(ldr_imm(0,31,slot[a]//8)); em.emit32(ldr_imm(1,31,slot[b]//8)); em.emit32(cmp_reg(0,1))
                em.emit32(cset(0, {"eq":0,"ne":1,"ge":10,"lt":11,"gt":12,"le":13}[op])); em.emit32(str_imm(0,31,slot[dst]//8))
            elif op in ("neg","not"):
                _,dst,a=instr; em.emit32(ldr_imm(0,31,slot[a]//8))
                em.emit32(0xCB000000 | (0<<16) | (31<<5) | 0) if op=="neg" else em.emit32(0xD2000400)
                em.emit32(str_imm(0,31,slot[dst]//8))
            elif op=="alloc_str": _,dst,idx=instr; pos=em.pos(); em.mov_imm64(0,0); em.rodata_fixups.append((pos,idx)); em.emit32(str_imm(0,31,slot[dst]//8))
            elif op=="str_get": _,dst,base,idx=instr; em.emit32(ldr_imm(0,31,slot[base]//8)); em.emit32(ldr_imm(1,31,slot[idx]//8)); em.bl("__jov_str_get"); em.emit32(str_imm(0,31,slot[dst]//8))
            elif op=="call":
                _,dst,fname,args=instr
                if fname in ("print_int","print_str","str_len","gc_collect","pin","unpin"):
                    if fname!="gc_collect": em.emit32(ldr_imm(0,31,slot[args[0]]//8))
                    em.bl(f"__jov_{fname}")
                    if fname in ("print_int","print_str"): em.mov_imm64(0,0)
                    em.emit32(str_imm(0,31,slot[dst]//8))
                elif fname=="str_get":
                    em.emit32(ldr_imm(0,31,slot[args[0]]//8)); em.emit32(ldr_imm(1,31,slot[args[1]]//8)); em.bl("__jov_str_get"); em.emit32(str_imm(0,31,slot[dst]//8))
                elif fname in ("volatile_read","reg_read"):
                    em.emit32(ldr_imm(0,31,slot[args[0]]//8)); em.bl("__jov_volatile_read" if fname=="volatile_read" else "__jov_reg_read_real"); em.emit32(str_imm(0,31,slot[dst]//8))
                elif fname in ("volatile_write","reg_write"):
                    em.emit32(ldr_imm(0,31,slot[args[0]]//8)); em.emit32(ldr_imm(1,31,slot[args[1]]//8)); em.bl("__jov_volatile_write" if fname=="volatile_write" else "__jov_reg_write_real"); em.emit32(str_imm(0,31,slot[dst]//8))
                elif fname=="hw_mmap": em.bl("__jov_hw_mmap"); em.emit32(str_imm(0,31,slot[dst]//8))
                elif fname=="gc_moving_collect": em.bl("__jov_gc_moving_collect"); em.emit32(str_imm(0,31,slot[dst]//8))
                elif fname=="file_open":
                    em.emit32(ldr_imm(0,31,slot[args[0]]//8)); em.bl("__jov_file_open"); em.emit32(str_imm(0,31,slot[dst]//8))
                elif fname in ("file_write_byte","file_write","file_chmod"):
                    em.emit32(ldr_imm(0,31,slot[args[0]]//8)); em.emit32(ldr_imm(1,31,slot[args[1]]//8)); em.bl(f"__jov_{fname}"); em.emit32(str_imm(0,31,slot[dst]//8))
                elif fname=="file_close":
                    em.emit32(ldr_imm(0,31,slot[args[0]]//8)); em.bl("__jov_file_close"); em.emit32(str_imm(0,31,slot[dst]//8))
                elif fname=="target_arch": em.bl("__jov_target_arch"); em.emit32(str_imm(0,31,slot[dst]//8))
                else:
                    for i,a in enumerate(args[:4]): em.emit32(ldr_imm(i,31,slot[a]//8))
                    em.bl(f"func_{fname}"); em.emit32(str_imm(0,31,slot[dst]//8))
            elif op=="cjump":
                _,cond,lt,lf=instr; em.emit32(ldr_imm(0,31,slot[cond]//8)); em.emit32(0xF100001F); em.bcond(1, f"{fn['name']}_{lt}"); em.b(f"{fn['name']}_{lf}")
            elif op=="jmp": em.b(f"{fn['name']}_{instr[1]}")
            elif op=="ret":
                _,src=instr
                em.emit32(ldr_imm(0,31,slot[src]//8)) if src is not None else em.mov_imm64(0,0)
                if frame>0: em.emit32(0x91000000 | (frame<<10) | (31<<5) | 31)
                em.emit32(0xA8C17BFD); em.emit32(0xD65F03C0)
            else: raise Exception(f"aarch64: {instr}")
        em.mov_imm64(0,0)
        if frame>0: em.emit32(0x91000000 | (frame<<10) | (31<<5) | 31)
        em.emit32(0xA8C17BFD); em.emit32(0xD65F03C0)
    return em
