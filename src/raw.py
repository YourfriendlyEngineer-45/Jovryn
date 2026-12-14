# Raw v0.2 - pin + volatile, split small
# pin(obj): GC will not free/move it. Must unpin.
# volatile_read(ptr): load that compiler cannot optimize away + barrier.
# volatile_write(ptr, val): store + barrier. For hardware regs.
# Checks: pin of null -> error. volatile addr 0 -> error. Double pin -> error.
_pinned = set()
def pin(ptr):
    if ptr==0: raise Exception("raw: pin null")
    if ptr in _pinned: raise Exception("raw: double pin")
    _pinned.add(ptr); return ptr
def unpin(ptr):
    if ptr not in _pinned: raise Exception("raw: unpin not pinned")
    _pinned.remove(ptr)
def volatile_read(ptr):
    if ptr==0: raise Exception("raw: volatile read null")
    # in real backend: ldur + dmb (aarch64) / mov + mfence (x86)
    return 0  # placeholder, hardware value in real run
def volatile_write(ptr, val):
    if ptr==0: raise Exception("raw: volatile write null")
    # in real backend: stur + dmb / mov + mfence
    return val
def is_pinned(ptr): return ptr in _pinned
