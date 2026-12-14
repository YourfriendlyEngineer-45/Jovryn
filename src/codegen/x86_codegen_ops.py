# x86 ops - split small
import struct
def emit_ops(em, fn, slot, instr):
    op=instr[0]
    if op=="label": em.label(f"{fn['name']}_{instr[1]}"); return True
    if op=="const":
        _,dst,val=instr; em.mov_rax_imm64(val); em.mov_mem_rbp_rax(slot[dst]); return True
    if op=="copy":
        _,dst,src=instr; em.mov_rax_mem_rbp(slot[src]); em.mov_mem_rbp_rax(slot[dst]); return True
    if op in ("add","sub","mul","div","mod","eq","ne","lt","gt","le","ge","and","or"):
        _,dst,a,b=instr; em.mov_rax_mem_rbp(slot[a])
        em.emit(bytes([0x48,0x8B,0x8D])); em.emit_u32(slot[b] & 0xFFFFFFFF)
        if op=="add": em.add_rax_rcx()
        elif op=="sub": em.sub_rax_rcx()
        elif op=="mul": em.imul_rax_rcx()
        elif op=="div": em.emit(bytes([0x48,0x99,0x48,0xF7,0xF9]))
        elif op=="mod": em.emit(bytes([0x48,0x99,0x48,0xF7,0xF9,0x48,0x89,0xD0]))
        elif op=="and": em.and_rax_rcx()
        elif op=="or": em.or_rax_rcx()
        elif op=="eq": em.cmp_rax_rcx(); em.sete_al()
        elif op=="ne": em.cmp_rax_rcx(); em.setne_al()
        elif op=="lt": em.cmp_rax_rcx(); em.setl_al()
        elif op=="gt": em.cmp_rax_rcx(); em.setg_al()
        elif op=="le": em.cmp_rax_rcx(); em.setle_al()
        elif op=="ge": em.cmp_rax_rcx(); em.setge_al()
        em.mov_mem_rbp_rax(slot[dst]); return True
    if op in ("neg","not"):
        _,dst,a=instr; em.mov_rax_mem_rbp(slot[a])
        em.neg_rax() if op=="neg" else em.not1_rax()
        em.mov_mem_rbp_rax(slot[dst]); return True
    if op=="alloc_str":
        _,dst,idx=instr; pos=em.pos(); em.mov_rax_imm64(0); em.rodata_fixups.append((pos+2, idx)); em.mov_mem_rbp_rax(slot[dst]); return True
    if op=="str_get":
        _,dst,base,idx=instr; em.mov_rax_mem_rbp(slot[base]); em.mov_rdi_rax(); em.mov_rax_mem_rbp(slot[idx]); em.mov_rsi_rax(); em.call_rel32("__jov_str_get"); em.mov_mem_rbp_rax(slot[dst]); return True
    return False
