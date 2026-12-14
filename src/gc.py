# GC v0.2 - mark-sweep, split small
# Heap: 16MB. Header: [mark:u64, size:u64] + payload
# Roots: stack slots + globals. Mark reachable, sweep rest to free list.
# Pin: mark=2, never freed. Unpin: mark=0.
HEAP_SIZE = 16*1024*1024
class GC:
    def __init__(self):
        self.heap = bytearray(HEAP_SIZE)
        self.top = 0
        self.free_list = []  # (offset, size)
        self.pinned = set()
    def alloc(self, size):
        # try free list first
        for i,(off,sz) in enumerate(self.free_list):
            if sz >= size+16:
                del self.free_list[i]
                self._set_header(off, 0, size)
                return off+16
        if self.top + size+16 > HEAP_SIZE:
            self.collect([])
            if self.top + size+16 > HEAP_SIZE:
                raise Exception("OOM")
        off=self.top; self.top+=size+16
        self._set_header(off, 0, size)
        return off+16
    def _set_header(self, off, mark, size):
        import struct; struct.pack_into("<QQ", self.heap, off, mark, size)
    def _get_header(self, off):
        import struct; return struct.unpack_from("<QQ", self.heap, off)
    def pin(self, ptr):
        off=ptr-16; mark,_=self._get_header(off); self._set_header(off, 2, _)
    def unpin(self, ptr):
        off=ptr-16; _,sz=self._get_header(off); self._set_header(off, 0, sz)
    def collect(self, roots):
        # mark
        marked=set()
        stack=list(roots)
        while stack:
            ptr=stack.pop()
            if ptr is None or ptr==0: continue
            off=ptr-16
            if off in marked or off in self.pinned: continue
            if off<0 or off>=self.top: continue
            mark,sz=self._get_header(off)
            if mark==2: continue
            self._set_header(off, 1, sz); marked.add(off)
            # for v0.2, strings have no pointers, so no traversal
            # objects/arrays would push child ptrs here
        # sweep
        off=0
        while off < self.top:
            mark,sz=self._get_header(off)
            if mark==1:
                self._set_header(off, 0, sz)
            elif mark==0 and off not in self.pinned:
                # free block (not reachable, not pinned)
                # only free if not in free_list already
                self.free_list.append((off, sz+16))
                # coalesce later, v0.3
            off+=sz+16
        return len(marked)
    def free_bytes(self):
        return sum(sz for _,sz in self.free_list) + (HEAP_SIZE - self.top)
