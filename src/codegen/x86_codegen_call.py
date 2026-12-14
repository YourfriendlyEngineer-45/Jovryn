# x86 call/control v0.5 FIXED - matches v0.4 tuple IR + binary Emitter
def emit_call_control(em, fn, slot, instr):
    op=instr[0]
    if op=="call":
        _,dst,fname,args=instr
        if fname=="print_int":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.call_rel32("__jov_print_int"); em.mov_rax_imm64(0); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="print_str":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.call_rel32("__jov_print_str"); em.mov_rax_imm64(0); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="str_len":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.call_rel32("__jov_str_len"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="str_get":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.mov_rax_mem_rbp(slot[args[1]]); em.mov_rsi_rax(); em.call_rel32("__jov_str_get"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="gc_collect":
            em.call_rel32("__jov_gc_collect"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="gc_moving_collect":
            em.call_rel32("__jov_gc_moving_collect"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="pin":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.call_rel32("__jov_pin"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="unpin":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.call_rel32("__jov_unpin"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="volatile_read":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.call_rel32("__jov_volatile_read"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="volatile_write":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.mov_rax_mem_rbp(slot[args[1]]); em.mov_rsi_rax(); em.call_rel32("__jov_volatile_write"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="hw_mmap":
            em.call_rel32("__jov_hw_mmap"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="reg_read":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.call_rel32("__jov_reg_read_real"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="reg_write":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.mov_rax_mem_rbp(slot[args[1]]); em.mov_rsi_rax(); em.call_rel32("__jov_reg_write_real"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="file_open":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.call_rel32("__jov_file_open"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname in ("file_write_byte","file_write","file_chmod"):
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.mov_rax_mem_rbp(slot[args[1]]); em.mov_rsi_rax(); em.call_rel32(f"__jov_{fname}"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="file_close":
            em.mov_rax_mem_rbp(slot[args[0]]); em.mov_rdi_rax(); em.call_rel32("__jov_file_close"); em.mov_mem_rbp_rax(slot[dst]); return True
        if fname=="target_arch":
            em.call_rel32("__jov_target_arch"); em.mov_mem_rbp_rax(slot[dst]); return True
        for i,a in enumerate(args[:4]):
            em.mov_rax_mem_rbp(slot[a])
            if i==0: em.mov_rdi_rax()
            elif i==1: em.mov_rsi_rax()
            elif i==2: em.mov_rdx_rax()
            elif i==3: em.emit(bytes([0x48,0x89,0xC1]))
        em.call_rel32(f"func_{fname}"); em.mov_mem_rbp_rax(slot[dst]); return True
    if op=="cjump":
        _,cond,lt,lf=instr; em.mov_rax_mem_rbp(slot[cond]); em.cmp_rax_0(); em.jcc_rel32(0x85, f"{fn['name']}_{lt}"); em.jmp_rel32(f"{fn['name']}_{lf}"); return True
    if op=="jmp":
        _,lbl=instr; em.jmp_rel32(f"{fn['name']}_{lbl}"); return True
    if op=="ret":
        _,src=instr
        if src is not None: em.mov_rax_mem_rbp(slot[src])
        else: em.mov_rax_imm64(0)
        em.emit(bytes([0x48,0x89,0xEC,0x5D])); em.ret(); return True
    return False
