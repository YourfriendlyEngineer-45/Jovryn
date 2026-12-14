# Raw HW v0.3 - hardware regs, split small
# reg_read(addr) / reg_write(addr, val)
# Validated: addr must be in HW window, not null, not RAM.
# In real backend: volatile + dmb/mfence + pin check.
HW_WINDOWS = [(0x40000000, 0x50000000), (0xFE000000, 0xFF000000)]
_pinned=set()
def _is_hw(addr):
    return any(lo <= addr < hi for lo,hi in HW_WINDOWS)
def reg_read(addr):
    if addr==0: raise Exception("raw_hw: reg_read null")
    if not _is_hw(addr): raise Exception("raw_hw: reg_read not HW addr")
    return 0  # real HW value in real run, volatile + dmb
def reg_write(addr, val):
    if addr==0: raise Exception("raw_hw: reg_write null")
    if not _is_hw(addr): raise Exception("raw_hw: reg_write not HW addr")
    return val
def pin(ptr):
    if ptr==0: raise Exception("raw_hw: pin null")
    _pinned.add(ptr); return ptr
def unpin(ptr):
    _pinned.discard(ptr); return 0
