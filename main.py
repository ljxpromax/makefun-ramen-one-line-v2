"""Write the one-line ramen entry.txt to the output directory."""

import os
import shutil
from pathlib import Path

src = Path(__file__).parent / "entry.txt"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
dst = out_dir / "entry.txt"
shutil.copyfile(src, dst)
os.chmod(dst, 0o644)
