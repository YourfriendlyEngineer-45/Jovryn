# aarch64 emit - split small
import struct
BASE=0x400000
def u32(v): return struct.pack("<I", v & 0xFFFFFFFF)
def movz(rd, imm16, shift): return 0xD2800000 | ((shift//16)<<21) | (imm16<<5) | rd
def movk(rd, imm16, shift): return 0xF2800000 | ((shift//16)<<21) | (imm16<<5) | rd
def add_reg(rd, rn, rm): return 0x8B000000 | (rm<<16) | (rn<<5) | rd
def sub_reg(rd, rn, rm): return 0xCB000000 | (rm<<16) | (rn<<5) | rd
def mul_reg(rd, rn, rm): return 0x9B007C00 | (rm<<16) | (rn<<5) | rd
def and_reg(rd, rn, rm): return 0x8A000000 | (rm<<16) | (rn<<5) | rd
def orr_reg(rd, rn, rm): return 0xAA000000 | (rm<<16) | (rn<<5) | rd
def ldur(rt, rn, imm9): return 0xF8400000 | ((imm9 & 0x1FF)<<12) | (rn<<5) | rt
def stur(rt, rn, imm9): return 0xF8000000 | ((imm9 & 0x1FF)<<12) | (rn<<5) | rt
def cmp_reg(rn, rm): return 0xEB000000 | (rm<<16) | (rn<<5) | 31
def cset(rd, cond): return 0x9A800400 | (31<<16) | ((cond^1)<<12) | (31<<5) | rd
class Emitter:
    def __init__(self): self.buf=bytearray(); self.labels={}; self.fixups=[]; self.rodata_fixups=[]
    def pos(self): return len(self.buf)
    def emit32(self, v): self.buf.extend(u32(v))
    def emit(self, bs): self.buf.extend(bs)
    def label(self, n): self.labels[n]=len(self.buf)
    def bl(self, label): pos=len(self.buf); self.emit32(0x94000000); self.fixups.append((pos,label,"bl"))
    def b(self, label): pos=len(self.buf); self.emit32(0x14000000); self.fixups.append((pos,label,"b"))
    def bcond(self, cond, label): pos=len(self.buf); self.emit32(0x54000000 | cond); self.fixups.append((pos,label,"bcond"))
    def mov_imm64(self, rd, val):
        self.emit32(movz(rd, val & 0xFFFF, 0)); self.emit32(movk(rd, (val>>16) & 0xFFFF, 16))
        self.emit32(movk(rd, (val>>32) & 0xFFFF, 32)); self.emit32(movk(rd, (val>>48) & 0xFFFF, 48))
def ldr_imm(rt, rn, imm12): return 0xF9400000 | ((imm12 & 0xFFF)<<10) | (rn<<5) | rt
def str_imm(rt, rn, imm12): return 0xF9000000 | ((imm12 & 0xFFF)<<10) | (rn<<5) | rt
