#!/usr/bin/env python3
"""生成随机 UUID（版本 4）。

用法:
    python3 uuidgen.py        # 生成 1 个
    python3 uuidgen.py 5      # 生成 5 个
"""
import sys
import uuid


if __name__ == "__main__":
    count = 1
    if len(sys.argv) == 2 and sys.argv[1].isdigit():
        count = int(sys.argv[1])
    elif len(sys.argv) > 2:
        print("用法: uuidgen.py [数量]")
        sys.exit(1)
    for _ in range(count):
        print(uuid.uuid4())
