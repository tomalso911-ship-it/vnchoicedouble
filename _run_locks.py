# -*- coding: utf-8 -*-
"""跑仓库里所有 check_*.py 硬锁脚本，汇总结果。"""
import glob, io, os, subprocess, sys

BASE = r"c:\vnchoicedouble"
out = []
files = sorted(glob.glob(os.path.join(BASE, "check_*.py")))
fail = []
for p in files:
    name = os.path.basename(p)
    try:
        r = subprocess.run([sys.executable, p], cwd=BASE, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=180)
        rc = r.returncode
        tail = (r.stdout or "").strip().splitlines()
        tail = tail[-1][:120] if tail else ((r.stderr or "").strip().splitlines() or [""])[-1][:120]
    except Exception as e:
        rc = -1
        tail = type(e).__name__
    out.append("%-42s rc=%-3s %s" % (name, rc, tail))
    if rc != 0:
        fail.append(name)
out.append("---- total=%d fail=%d" % (len(files), len(fail)))
if fail:
    out.append("FAILED: " + ", ".join(fail))
io.open(os.path.join(BASE, "_locks_out.txt"), "w", encoding="utf-8").write("\n".join(out))
print("fail=%d" % len(fail))
