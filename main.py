#!/usr/bin/env python3
"""Copy the pre-rendered sandpaper front page to the output directory."""
import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
dst_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(dst_dir, exist_ok=True)
shutil.copyfile(src, os.path.join(dst_dir, "entry.png"))
print("wrote entry.png to", dst_dir)
