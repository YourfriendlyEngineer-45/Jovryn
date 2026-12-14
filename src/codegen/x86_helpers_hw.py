# x86 HW helpers - split small, v0.3
def emit_hw_helpers(em):
    em.label("__jov_gc_moving_collect")
    em.mov_rax_imm64(0); em.ret()  # moving GC in Python ref, runtime stub v0.3, full in v0.4
    em.label("__jov_reg_read")
    # volatile read: mov rax,[rdi]; mfence
    em.emit(bytes([0x48,0x8B,0x07])); em.emit(bytes([0x0F,0xAE,0xF0])); em.ret()
    em.label("__jov_reg_write")
    # volatile write: mov [rdi],rsi; mfence; ret 0
    em.emit(bytes([0x48,0x89,0x37])); em.emit(bytes([0x0F,0xAE,0xF0])); em.mov_rax_imm64(0); em.ret()
