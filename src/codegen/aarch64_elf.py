# aarch64 ELF v0.5 FIXED - keeps build_elf_aarch64(em, str_literals)
# ONLY fix: rodata.append(0) after each string for C-string NUL
import struct
BASE=0x400000
def build_elf_aarch64(em, str_literals):
    text=bytes(em.buf); text_vaddr=BASE+120
    pad=(8 - (len(text) % 8)) % 8; text=text + b"\x00"*pad
    rodata=bytearray(); offs=[]
    for s in str_literals:
        offs.append(len(rodata)); b=s.encode("utf-8"); rodata.extend(struct.pack("<Q", len(b))); rodata.extend(b); rodata.append(0)
        while len(rodata)%8!=0: rodata.append(0)
    rodata_vaddr=text_vaddr+len(text); data_vaddr=rodata_vaddr+len(rodata); heap_vaddr=data_vaddr+8
    buf=bytearray(text)
    for (pos,label,kind) in em.fixups:
        target=text_vaddr+em.labels[label]; pc=text_vaddr+pos
        if kind in ("bl","b"):
            off=(target-pc)>>2; orig=struct.unpack_from("<I", buf, pos)[0]
            struct.pack_into("<I", buf, pos, (orig & 0xFC000000) | (off & 0x3FFFFFF))
        elif kind=="bcond":
            off=(target-pc)>>2; orig=struct.unpack_from("<I", buf, pos)[0]
            struct.pack_into("<I", buf, pos, (orig & 0xFF00001F) | ((off & 0x7FFFF)<<5))
    for (pos,idx) in em.rodata_fixups:
        target=rodata_vaddr+offs[idx]
        for k in range(4):
            imm=(target>>(k*16)) & 0xFFFF; orig=struct.unpack_from("<I", buf, pos+k*4)[0]
            struct.pack_into("<I", buf, pos+k*4, (orig & 0xFFE0001F) | (imm<<5))
    filesz=120+len(text)+len(rodata)+8; memsz=filesz+16*1024*1024
    entry=text_vaddr+em.labels["_start"]
    eh=bytearray(); eh.extend(b"\x7fELF"); eh.extend(bytes([2,1,1,0])); eh.extend(bytes(8))
    eh.extend(struct.pack("<HHIQQQIHHHHHH", 2, 183, 1, entry, 64, 0, 0, 64, 56, 1, 0, 0, 0))
    ph=struct.pack("<IIQQQQQQ", 1, 7, 0, BASE, BASE, filesz, memsz, 0x1000)
    out=bytearray(); out.extend(eh); out.extend(ph); out.extend(buf); out.extend(rodata); out.extend(struct.pack("<Q", heap_vaddr))
    return bytes(out)
