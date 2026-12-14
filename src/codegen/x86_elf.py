# x86 ELF v0.5 - keeps build_elf_x86, NUL fix
import struct
BASE=0x400000
def build_elf_x86(em, str_literals):
    text=bytes(em.buf); text_vaddr=BASE+120
    pad=(8 - (len(text) % 8)) % 8
    text=text + b"\x00"*pad
    rodata=bytearray(); offs=[]
    for s in str_literals:
        offs.append(len(rodata)); b=s.encode("utf-8")
        rodata.extend(struct.pack("<Q", len(b))); rodata.extend(b); rodata.append(0)
        while len(rodata)%8!=0: rodata.append(0)
    rodata_vaddr=text_vaddr+len(text)
    data_vaddr=rodata_vaddr+len(rodata); heap_vaddr=data_vaddr+8
    buf=bytearray(text)
    for (pos,label,kind) in em.fixups:
        target=text_vaddr+em.labels[label]; patch=text_vaddr+pos
        struct.pack_into("<i", buf, pos, target-(patch+4))
    for (pos,idx) in em.rodata_fixups:
        struct.pack_into("<Q", buf, pos, rodata_vaddr+offs[idx])
    filesz=120+len(text)+len(rodata)+8; memsz=filesz+16*1024*1024
    entry=text_vaddr+em.labels["_start"]
    eh=bytearray(); eh.extend(b"\x7fELF"); eh.extend(bytes([2,1,1,0])); eh.extend(bytes(8))
    eh.extend(struct.pack("<HHIQQQIHHHHHH", 2, 62, 1, entry, 64, 0, 0, 64, 56, 1, 0, 0, 0))
    ph=struct.pack("<IIQQQQQQ", 1, 7, 0, BASE, BASE, filesz, memsz, 0x1000)
    out=bytearray(); out.extend(eh); out.extend(ph); out.extend(buf); out.extend(rodata); out.extend(struct.pack("<Q", heap_vaddr))
    return bytes(out)
