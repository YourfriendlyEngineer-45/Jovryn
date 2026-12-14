# aarch64 HW helpers - split small, v0.3
from src.codegen.aarch64_emit import movz
def emit_hw_helpers_a64(em):
    em.label("__jov_gc_moving_collect"); em.emit32(movz(0,0,0)); em.emit32(0xD65F03C0)
    em.label("__jov_reg_read"); em.emit32(0xF9400000); em.emit32(0xD5033BBF); em.emit32(0xD65F03C0)
    em.label("__jov_reg_write"); em.emit32(0xF9000001); em.emit32(0xD5033BBF); em.emit32(movz(0,0,0)); em.emit32(0xD65F03C0)
