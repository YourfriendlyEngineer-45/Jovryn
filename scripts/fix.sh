#!/bin/bash
# fix.sh - patch v0.1 binaries in place, no rebuild. For v0.2, binaries already fixed.
# Kept for phone copy: if you have old v0.1 out/*.aarch64, run this.
set -e
for f in ./out/hello_aarch64 ./out/lexer_test_aarch64; do
  [ -f "$f" ] || continue
  echo "patching $f"
  cp "$f" "$f.bak"
  python3 - "$f" << 'PYEOF'
import sys, struct
path=sys.argv[1]; data=bytearray(open(path,"rb").read()); ep=0; sub=0
for off in range(len(data)-4):
    instr=struct.unpack_from("<I", data, off)[0]
    if (instr & 0xFF000000)==0x91000000 and (instr & 0x1F)==31 and ((instr>>5)&0x1F)==29:
        imm=(instr>>10)&0xFFF
        if 0<imm<=1024 and imm%16==0:
            struct.pack_into("<I", data, off, (instr & ~(0x1F<<5)) | (31<<5)); ep+=1
    if instr==0xCB010041:
        struct.pack_into("<I", data, off, 0xCB010042); sub+=1
open(path,"wb").write(data); print(f"  epilogue {ep}, sub {sub}")
PYEOF
  chmod +x "$f"
done
echo "fixed"
