# Jovryn v0.5
Real mmap HW regs + self-hosting step. Split small, bash for everything.

## New in v0.5
- hw_mmap(): real mmap syscall, 4KB anonymous, returns HW-like ptr. reg_read/write on that ptr.
- Self-host: Python compiles jov/*.jov -> Jovryn binary -> runs without Python.
- v0.2 GC + v0.3 moving GC + raw still work.

## Build
```bash
bash scripts/build.sh aarch64
bash scripts/test.sh aarch64
bash scripts/selfhost.sh aarch64
```
No as/ld. Direct ELF.
