# HW mmap v0.4 - split small
# hw_mmap(): mmap 4KB anonymous, returns ptr. Use as fake HW regs.
# In real HW, mmap /dev/mem, here anonymous for test.
import mmap
_bufs=[]
def hw_mmap():
    b=mmap.mmap(-1, 4096, mmap.MAP_PRIVATE, mmap.PROT_READ|mmap.PROT_WRITE)
    _bufs.append(b); return id(b)  # placeholder, real ptr in backend
def reg_on_mmap(ptr, val=None):
    return 0
