# GC v0.3 - moving, split small
# Mark + compact + forwarding. No fragmentation.
# Header: [mark:u64, size:u64, fwd:u64] + payload
# After mark, live objects compacted to start, roots updated via fwd.
HEAP_SIZE = 16*1024*1024
class MovingGC:
    def __init__(self):
        self.heap=bytearray(HEAP_SIZE); self.top=0; self.pinned=set()
    def alloc(self, size):
        if self.top+size+24 > HEAP_SIZE:
            self.collect([])
        off=self.top; self.top+=size+24
        import struct; struct.pack_into("<QQQ", self.heap, off, 0, size, 0)
        return off+24
    def pin(self, ptr):
        off=ptr-24; import struct; mark,sz,_=struct.unpack_from("<QQQ", self.heap, off); struct.pack_into("<QQQ", self.heap, off, 2, sz, 0)
    def unpin(self, ptr):
        off=ptr-24; import struct; _,sz,_=struct.unpack_from("<QQQ", self.heap, off); struct.pack_into("<QQQ", self.heap, off, 0, sz, 0)
    def collect(self, roots):
        import struct
        # mark: 1=live, 2=pinned
        marked=set(); stack=list(roots)
        while stack:
            ptr=stack.pop()
            if not ptr: continue
            off=ptr-24
            if off in marked or off in self.pinned: continue
            if off<0 or off>=self.top: continue
            mark,sz,_=struct.unpack_from("<QQQ", self.heap, off)
            if mark==2: continue
            struct.pack_into("<QQQ", self.heap, off, 1, sz, 0); marked.add(off)
        # compact: move live to new_top, record fwd
        new_top=0; fwd={}
        off=0
        while off < self.top:
            mark,sz,_=struct.unpack_from("<QQQ", self.heap, off)
            if mark==1 or mark==2:
                fwd[off]=new_top
                if new_top!=off:
                    self.heap[new_top:new_top+sz+24]=self.heap[off:off+sz+24]
                # clear mark for next cycle, keep pinned
                nm=2 if mark==2 else 0
                struct.pack_into("<QQQ", self.heap, new_top, nm, sz, off)
                new_top+=sz+24
            off+=sz+24
        self.top=new_top
        # update roots via fwd
        new_roots=[]
        for r in roots:
            if not r: new_roots.append(0); continue
            off=r-24
            if off in fwd: new_roots.append(fwd[off]+24)
            else: new_roots.append(r)
        return new_roots
    def free_bytes(self): return HEAP_SIZE - self.top
