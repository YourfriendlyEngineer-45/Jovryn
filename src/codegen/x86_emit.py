# x86 emit - split small (<3KB)
import struct
BASE=0x400000
class Emitter:
    def __init__(self):
        self.buf=bytearray(); self.labels={}; self.fixups=[]; self.rodata_fixups=[]
    def pos(self): return len(self.buf)
    def emit(self, bs):
        if isinstance(bs, int): bs=bytes([bs])
        self.buf.extend(bs)
    def emit_u8(self, v): self.buf.append(v & 0xFF)
    def emit_u32(self, v): self.buf.extend(struct.pack("<I", v & 0xFFFFFFFF))
    def emit_u64(self, v): self.buf.extend(struct.pack("<Q", v & 0xFFFFFFFFFFFFFFFF))
    def label(self, n): self.labels[n]=len(self.buf)
    def jmp_rel32(self, label):
        self.emit(0xE9); pos=len(self.buf); self.emit_u32(0); self.fixups.append((pos,label,"rel32"))
    def jcc_rel32(self, cc, label):
        self.emit(0x0F); self.emit(cc); pos=len(self.buf); self.emit_u32(0); self.fixups.append((pos,label,"rel32"))
    def call_rel32(self, label):
        self.emit(0xE8); pos=len(self.buf); self.emit_u32(0); self.fixups.append((pos,label,"rel32"))
    def mov_rax_imm64(self, val): self.emit(bytes([0x48,0xB8])); self.emit_u64(val)
    def mov_rax_mem_rbp(self, disp):
        self.emit(bytes([0x48,0x8B,0x85])); self.emit_u32(disp & 0xFFFFFFFF)
    def mov_mem_rbp_rax(self, disp):
        self.emit(bytes([0x48,0x89,0x85])); self.emit_u32(disp & 0xFFFFFFFF)
    def mov_rdi_rax(self): self.emit(bytes([0x48,0x89,0xC7]))
    def mov_rsi_rax(self): self.emit(bytes([0x48,0x89,0xC6]))
    def mov_rdx_rax(self): self.emit(bytes([0x48,0x89,0xC2]))
    def mov_rcx_rdi(self): self.emit(bytes([0x48,0x89,0xF9]))
    def mov_rax_rdi(self): self.emit(bytes([0x48,0x89,0xF8]))
    def add_rax_rcx(self): self.emit(bytes([0x48,0x01,0xC8]))
    def sub_rax_rcx(self): self.emit(bytes([0x48,0x29,0xC8]))
    def imul_rax_rcx(self): self.emit(bytes([0x48,0x0F,0xAF,0xC1]))
    def and_rax_rcx(self): self.emit(bytes([0x48,0x21,0xC8]))
    def or_rax_rcx(self): self.emit(bytes([0x48,0x09,0xC8]))
    def cmp_rax_rcx(self): self.emit(bytes([0x48,0x39,0xC8]))
    def cmp_rax_0(self): self.emit(bytes([0x48,0x83,0xF8,0x00]))
    def test_rax_rax(self): self.emit(bytes([0x48,0x85,0xC0]))
    def sete_al(self): self.emit(bytes([0x0F,0x94,0xC0,0x48,0x0F,0xB6,0xC0]))
    def setne_al(self): self.emit(bytes([0x0F,0x95,0xC0,0x48,0x0F,0xB6,0xC0]))
    def setl_al(self): self.emit(bytes([0x0F,0x9C,0xC0,0x48,0x0F,0xB6,0xC0]))
    def setg_al(self): self.emit(bytes([0x0F,0x9F,0xC0,0x48,0x0F,0xB6,0xC0]))
    def setle_al(self): self.emit(bytes([0x0F,0x9E,0xC0,0x48,0x0F,0xB6,0xC0]))
    def setge_al(self): self.emit(bytes([0x0F,0x9D,0xC0,0x48,0x0F,0xB6,0xC0]))
    def neg_rax(self): self.emit(bytes([0x48,0xF7,0xD8]))
    def not1_rax(self): self.emit(bytes([0x48,0x83,0xF0,0x01]))
    def ret(self): self.emit(0xC3)
    def syscall(self): self.emit(bytes([0x0F,0x05]))
