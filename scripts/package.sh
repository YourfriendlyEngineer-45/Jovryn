#!/bin/bash
# package.sh - make tarball, phone-copyable
set -e
cd "$(dirname "$0")/.."
tar -czf /mnt/data/jovryn-v0.4.tar.gz --exclude=out --exclude=__pycache__ --exclude='*.bak' --exclude='*.tar.gz' -C /mnt/data jovryn-v0.4
ls -lh /mnt/data/jovryn-v0.4.tar.gz
tar -tzf /mnt/data/jovryn-v0.4.tar.gz | head -n 60
