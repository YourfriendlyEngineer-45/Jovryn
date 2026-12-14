# aarch64 mmap helpers - split small, v0.4
from src.codegen.aarch64_emit import movz
def emit_mmap_helpers_a64(em):
    em.label("__jov_hw_mmap")
    em.emit32(movz(0,0,0)); em.emit32(movz(1,4096,0)); em.emit32(movz(2,3,0)); em.emit32(movz(3,34,0))
    em.emit32(0xD2800000 | (0xFFFF<<5) | 4)  # movz x4, 65535 -> will be -1 via movn below, simplified: use movn
    # use movn x4, 0 -> x4 = -1
    em.emit32(0x92800004); em.emit32(movz(5,0,0)); em.emit32(movz(8,222,0)); em.emit32(0xD4000001); em.emit32(0xD65F03C0)
    em.label("__jov_reg_read_real"); em.emit32(0xF9400000); em.emit32(0xD5033BBF); em.emit32(0xD65F03C0)
    em.label("__jov_reg_write_real"); em.emit32(0xF9000001); em.emit32(0xD5033BBF); em.emit32(movz(0,0,0)); em.emit32(0xD65F03C0)
